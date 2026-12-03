#!/usr/bin/env python3
"""Build a full-text article page from a transcript.

    python3 tools/build_paper_page.py <project> [<project> ...]
    python3 tools/build_paper_page.py --all

Reads tools/transcripts/<project>.md and the project's entry in tools/papers.json,
writes <project>/paper/index.html.

The transcript carries only what the paper says. Everything else -- the site shell, the
menu, the footer, the JSON-LD, the citation meta tags -- comes from papers.json, so fifty
pages cannot drift from each other and a fix to the shell is a fix everywhere.

TRANSCRIPT DIALECT
------------------
Block level, one construct per line unless noted:

    # anything                 ignored (the paper title, for a human reading the transcript)
    ## ABSTRACT                the abstract block; paragraphs until the next heading
    ## KEYWORDS: a, b, c       keyword line, rendered under the abstract
    ## FRONTMATTER             authors/affiliations block; paragraphs until the next heading
    ## 1 | INTRODUCTION        section heading (h2). Anchored as #sec-1
    ### 3.2 | Sub-heading      subsection (h3), anchored #sec-3-2
    #### Run-in heading        run-in heading (h4)
    ## REFERENCES              numbered reference list; entries are "1. ..." lines
    ## ENDNOTES                endnote list; entries are "i. ..." or "1. ..." lines

    $$ \\alpha_1 = ... $$ (7)  display equation, optional printed number in trailing parens
    $\\beta_1$                 inline mathematics, anywhere in a paragraph

    - item                     a list item; two extra spaces of indent nests it under the
      - nested item            item above. Blank lines between items are allowed.
    TABLE 1. Caption text      table caption; the pipe table on the following lines is the table
    TABLE 1 (continued). Cap   a second panel of the same printed table
    | a | b |                  markdown pipe table (the --- separator row is required)
    Note: ...                  the paragraph on the line directly after a table (no blank
                               line between them) is that table's note, whatever it starts
                               with. Do not add a "Note:" label the paper does not print.

    ALT 2. Description         alternative text for FIGURE 2, written ABOVE that line. A
                               caption names the finding; alt describes the picture. Optional:
                               without one the caption is used.
    FIGURE 2. Caption text     figure caption; expects figures/fig2.png beside the page
    FIGURE 2 (no artwork). C   figure whose artwork is not reproduced; caption only

Inline: **bold**, *italic*, `code`, [text](url), ^{4} for a citation marker (linked to the
reference list when the paper numbers its references), _{i} for a subscript, and --- for an
em dash. Literal text is escaped; nothing in a transcript can inject markup.
"""

import hashlib
import html
import io
import json
import os
import re
import struct
import sys

from latex2mathml.converter import convert as tex_to_mathml
import _poppler

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSCRIPTS = os.path.join(ROOT, "tools", "transcripts")

# ---------------------------------------------------------------- inline markup

_PLACEHOLDER = "\x00{}\x00"


def _mathml(tex, display=False):
    """LaTeX to MathML. A formula we cannot convert is shown as its own source, which is
    wrong-looking enough to be caught in review and still readable to a person."""
    try:
        out = tex_to_mathml(tex.strip())
    except Exception:
        return '<code class="tex-fallback">%s</code>' % html.escape(tex.strip())
    out = out.replace("\n", "")
    if display:
        out = out.replace('display="inline"', 'display="block"', 1)
    else:
        out = out.replace("<math ", '<math class="inl" ', 1)
    return out


def math_as_text(text):
    r"""A heading as the characters it reads as, for places that take text and not markup.

    The contents list escapes whatever it is handed, so the markup a heading carries would
    print as itself there. It did: /habits/ listed "2.2. Collecting estimates of $\gamma$",
    /pcc/ listed "RE_{ss}" and "UWLS_{+3}", and /pcc_survey/ listed "Fisher's *z*
    Transformations: *REz* & *UWLSz*^{2}" -- each of them one screen above the heading that
    rendered correctly. Maths goes through the same converter the heading uses and then
    loses its tags; the rest keep their content and lose their markers, which is what the
    heading does to them too.
    """
    def one(m):
        return html.unescape(re.sub(r"<[^>]+>", "", _mathml(m.group(1))))
    text = re.sub(r"\$([^$]+)\$", one, text)
    # A roman superscript in a heading is an endnote marker, not an exponent: pcc_survey's
    # 3.1 heading ends "UWLSz^{ii}", and keeping the content listed it as "UWLSzii".
    text = re.sub(r"\^\{[ivxlc]+\}", "", text)
    text = re.sub(r"[_^]\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\*\*([^*]+)\*\*", r"\1", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"\1", text)
    return text


def inline(text, refs_are_numbered=False, link_cites=True, in_table=False):
    """Escape the text, then apply the inline dialect. Math is converted first and parked
    behind placeholders so that markup characters inside a formula are never re-read."""
    parked = []

    def park(fragment):
        parked.append(fragment)
        return _PLACEHOLDER.format(len(parked) - 1)

    # A literal dollar sign in prose pairs with the next one and swallows everything
    # between: education has "$100 tuition increase ... at -0.7 per $100" and 44 words
    # of its literature review became one MathML blob with the spaces stripped out.
    # "\\$" is a literal dollar and never opens math.
    text = text.replace("\\$", "\x00USD\x00")
    text = re.sub(r"\$([^$]+)\$", lambda m: park(_mathml(m.group(1))), text)
    text = text.replace("\x00USD\x00", "$")
    # A backslash escapes a character the dialect would otherwise read as markup. The MAIVE
    # paper needs two of these: it names a method "p-uniform*" and writes "|MAIVE| > |PET-PEESE|"
    # in a table, and without an escape the asterisks pair up into emphasis and the bars split
    # the cell. Escaped here, after math and before html.escape, so the character is literal
    # text from that point on and no later rule can see it.
    for _ch in "*|_^":
        text = text.replace("\\" + _ch, park(html.escape(_ch)))
    text = html.escape(text, quote=False)

    # citation markers: ^{4} or ^{4,5} or ^{i}
    def cite(m):
        body = m.group(1)
        # In the author block a superscript is an affiliation key, never a citation: "c" and
        # "d" are also roman numerals, so linking them invents anchors that do not exist.
        if not link_cites:
            # A paper keys its affiliations EITHER by letter or by number, never both.
            # So a number mixed in among letters is not an affiliation: crisis_jfs
            # writes "^{a,b,1}" and its note 1 reads "In memoriam", which nothing
            # pointed at. Where the keys are all numeric they ARE the affiliations
            # (cbequity is "^{1,2}"), and linking them would send the reader to
            # unrelated endnotes.
            parts = [x.strip() for x in body.split(",")]
            if (any(x.isdigit() for x in parts)
                    and any(x.isalpha() for x in parts)):
                out = [('<a href="#note-%s">%s</a>' % (x, x)) if x.isdigit() else x
                       for x in parts]
                return "<sup>%s</sup>" % ",".join(out)
            return "<sup>%s</sup>" % body
        # Inside a table, a single letter is the key of a table footnote -- the "a", "b", "c"
        # that the Notes line under the table explains -- and never a citation. Left to the
        # roman-numeral rule below, "c" is 100 and links to an endnote #note-c that no paper
        # has, which check_paper_pages fails as a citation link pointing at nothing. Same
        # reasoning as the author block above, applied where the other keys live. A numbered
        # citation in a table cell is real and still links; only the bare letter is exempt.
        if in_table and re.fullmatch(r"[A-Za-z]", body):
            return "<sup>%s</sup>" % body
        # And in a paper whose references are author-year, a BARE NUMBER inside a table is
        # not an endnote marker either. It is the exponent of R^2, the 2 of J/cm^2, or the
        # table's own footnote key -- three things that all read as "2" and none of which
        # points at an endnote. Outside a table the same superscript really is the endnote
        # marker, which is why this is scoped to tables and not to the paper. Where the
        # references ARE numbered, a number in a table cell is a citation and still links:
        # sixty-seven of them do, and they are untouched.
        if in_table and not refs_are_numbered and re.fullmatch(r"\d+", body):
            return "<sup>%s</sup>" % body
        if refs_are_numbered and re.fullmatch(r"[\d,\s\u2013\u2014-]+", body):
            # "4-6" cites three references, so it links three times: the range's own
            # endpoints and everything between, each to its entry.
            parts = []
            for tok in re.split(r"(,\s*)", body):
                t = tok.strip()
                m_range = re.fullmatch(r"(\d+)\s*[\u2013\u2014-]\s*(\d+)", t)
                if re.fullmatch(r"\d+", t):
                    parts.append('<a href="#ref-%s">%s</a>' % (t, t))
                elif m_range:
                    lo, hi = int(m_range.group(1)), int(m_range.group(2))
                    if 0 < hi - lo <= 40:
                        inner = "".join('<a href="#ref-%d">%d</a>%s'
                                        % (n, n, "" if n == hi else
                                           ("&#8211;" if n == lo else ""))
                                        for n in range(lo, hi + 1)
                                        if n in (lo, hi))
                        parts.append(inner)
                    else:
                        parts.append(html.escape(tok))
                else:
                    parts.append(html.escape(tok))
            return '<sup class="cite">%s</sup>' % "".join(parts)
        # A marker can carry BOTH a citation and a note: /correlations/ prints "3,iv",
        # a reference and an endnote in one superscript. The numbered-citation branch
        # above only accepts digits and commas, the roman branch below only accepts
        # numerals, so a mixed marker matched neither and came out as plain text --
        # losing both links at once. Five of that paper's fourteen endnotes were
        # unreachable because of it, and five citations went unlinked with them.
        if refs_are_numbered and "," in body:
            toks = [t.strip() for t in body.split(",")]
            if (all(re.fullmatch(r"\d+|[ivxlcdm]+", t) for t in toks)
                    and any(t.isdigit() for t in toks)
                    and any(not t.isdigit() for t in toks)):
                out = [('<a href="#ref-%s">%s</a>' % (t, t)) if t.isdigit()
                       else ('<a href="#note-%s">%s</a>' % (t, t)) for t in toks]
                return '<sup class="cite">%s</sup>' % ",".join(out)
        if re.fullmatch(r"[ivxlcdm]+", body):
            return '<sup class="cite"><a href="#note-%s">%s</a></sup>' % (body, body)
        # References are author-year, so a bare number is an endnote marker, not a citation.
        if re.fullmatch(r"\d+", body):
            return '<sup class="cite"><a href="#note-%s">%s</a></sup>' % (body, body)
        return "<sup>%s</sup>" % body

    # Parked like mathematics: a superscript marker is often a run of asterisks, and left in
    # the stream the emphasis rules pair them across the markers ("***, **, and *" became
    # "<sup><i><b></sup>, <sup></b></sup>, and <sup></i></sup>").
    # A raised number after a VARIABLE is a power, not a reference. Where the references are
    # numbered the two look identical to this rule, and /maive/ printed "R squared" and
    # "sigma squared" as links to reference 2. What separates them is what they follow: a
    # citation attaches to the end of a word or a bracket ("Bartos et al.^{56}",
    # "(PET-PEESE)^{7}"), an exponent to a lone symbol ("sigma^{2}", "*I*^{2}").
    _power_after = re.compile(r"(?:\*[A-Za-z][A-Za-z0-9]{0,2}\*|[Ͱ-Ͽ])\s*$")

    def sup_or_cite(m):
        return park("<sup>%s</sup>" % m.group(1)
                    if _power_after.search(m.string[:m.start()]) else cite(m))

    text = re.sub(r"\^\{([^}]*)\}", sup_or_cite, text)
    text = re.sub(r"_\{([^}]*)\}", lambda m: "<sub>%s</sub>" % m.group(1), text)
    # Both link rules park their output. Otherwise the bare-URL rule reads the href the
    # markdown rule just wrote and links it again, nesting one anchor inside another.
    # A site-relative target is a link too. The pattern took only http(s) and mailto, so
    # "[meta-analysis.cz/maive](/maive/)" printed its own markdown on the page.
    text = re.sub(r"\[([^\]]+)\]\(((?:https?://|mailto:|/|\#)[^)\s]+)\)",
                  lambda m: park('<a href="%s">%s</a>' % (m.group(2), m.group(1))), text)
    def _trim_doi(d):
        """Drop sentence punctuation from the end of a DOI, but not the DOI's own brackets.

        The old closing class simply forbade ")" so the link stopped at the opening bracket:
        13 old-style Elsevier DOIs across four pages linked to 10.1016/0304-405X(93 and the
        rest of the identifier sat outside the anchor, reading correctly and resolving to a
        "DOI Not Found" page. A bracket that CLOSES one the DOI already opened belongs to it;
        an unmatched one is the sentence's.
        """
        while d:
            c = d[-1]
            if c in ".,;:":
                d = d[:-1]; continue
            if c in ")]":
                opener = "(" if c == ")" else "["
                if d.count(opener) >= d.count(c):
                    break
                d = d[:-1]; continue
            break
        return d

    # A DOI a publisher MISPRINTED, and what it should be. Only entries whose replacement
    # was confirmed against Crossref and then confirmed to resolve belong here, and only
    # where the misprint is in the printed page itself, so the transcript is faithful and the
    # link is the only thing that can be repaired. A one-character slip is not decidable by
    # rule the way an escaped slash or a doubled prefix is, which is why these are listed
    # rather than derived. A sweep of all 2,435 DOIs linked on this site found exactly these
    # two dead, both in alphas' reference list, both printed the same way in alphas.pdf:
    #   s11408-011-0178-5  Crossref gives -0180-z for "Funds of hedge funds: performance,
    #                      risk and capital formation", Financial Markets and Portfolio
    #                      Management, the reference the entry names.
    #   978-3-030-63706-1  the Springer book "The Regulation of Hedge Funds"; its chapters
    #                      are 978-3-030-63706-4_2, _6, _7, so the book DOI ends -4.
    DOI_MISPRINTS = {
        "10.1007/s11408-011-0178-5": "10.1007/s11408-011-0180-z",
        "10.1007/978-3-030-63706-1": "10.1007/978-3-030-63706-4",
    }

    def _doi_href(doi):
        r"""The resolving form of a DOI whose printed form does not resolve.

        Three reference lists on this site print a DOI the PUBLISHER got wrong, and the
        transcripts reproduce the printed page faithfully. Rewriting the visible text would
        make the page disagree with the paper it reproduces; leaving the link broken serves
        nobody. So the printed string stays and only the href is repaired, for two defects
        that are decidable rather than guessed:

          * a slash written as the LaTeX escape \/ , or its URL-encoded form %5C%2F
            (exercise carries both: 10.1177%5C%2F25152459211031256);
          * a doubled prefix, where a whole second DOI follows the first prefix's slash
            (exercise prints 10.1016/10.1257/app.20150044 for an AEJ:Applied paper).

        Both corrected forms were confirmed to resolve. Anything else is left alone.
        """
        h = doi.replace("%5C%2F", "/").replace("%5c%2f", "/").replace("\\/", "/")
        m2 = re.match(r"10\.\d{4,9}/(10\.\d{4,9}/.+)$", h)
        h = m2.group(1) if m2 else h
        return DOI_MISPRINTS.get(h, h)

    # The bare-URL rule stays AHEAD of the DOI rule. It has to: a publisher URL contains a
    # DOI ("https://onlinelibrary.wiley.com/doi/10.1111/joes.12574"), and letting the DOI
    # rule see it first extracts the identifier out of the middle of the URL and leaves the
    # rest mangled. What it did wrong was forbid ")" in its character class, so
    # https://doi.org/10.1016/0304-405X(93)90023-5 linked only .../0304-405X(93 -- 13 such
    # links across four pages resolved to a "DOI Not Found" page while reading correctly on
    # screen. It now takes the brackets and trims only the ones the sentence owns, and it
    # repairs a doi.org href the same way the DOI rule does.
    def _url(m):
        raw = m.group(1)
        u = _trim_doi(raw)
        tail = raw[len(u):]
        mm = re.match(r"(?:https?://)(?:dx\.)?doi\.org/(10\..+)$", u, re.I)
        href = ("https://doi.org/" + _doi_href(mm.group(1))) if mm else u
        return park('<a href="%s">%s</a>' % (href, u)) + tail

    text = re.sub(r"(?<![\w/])(https?://[^\s<>\]]+[\w/)])", _url, text)
    # A DOI is a link whether or not the paper printed it as one, and the reference lists
    # carry theirs three ways: after a "doi:" label, bare, and as an https://doi.org/ URL
    # glued to the preceding word so the bare-URL rule above could not see it. All three
    # resolve identically. The closing character class keeps the link from swallowing the
    # sentence's full stop, which would send the reader to a DOI that does not exist.
    def _doi(m):
        prefix, raw = m.group(1) or "", m.group(2)
        doi = _trim_doi(raw)
        # Whatever the trim removed is the sentence's punctuation, not the DOI's, and it has
        # to go back on the PAGE after the anchor. Dropping it deleted the closing bracket of
        # "(https://doi.org/10.17605/OSF.IO/97CMV)" from three papers -- the character was
        # trimmed from the link, which was right, and from the visible text, which was not.
        tail = raw[len(doi):]
        href = _doi_href(doi)
        if prefix.lower().startswith("http"):
            return park('<a href="https://doi.org/%s">%s%s</a>' % (href, prefix, doi)) + tail
        return prefix + park('<a href="https://doi.org/%s">%s</a>' % (href, doi)) + tail

    # The separator after the prefix is usually "/", but exercise prints one DOI whose
    # slash is the URL-encoded LaTeX escape %5C%2F with no literal slash anywhere, so a
    # pattern demanding "/" did not recognise it as a DOI at all and left it to the bare-URL
    # rule. _doi_href turns the escape back into a slash for the link.
    text = re.sub(r"(doi:\s*|https?://(?:dx\.)?doi\.org/)?"
                  r"(10\.\d{4,9}(?:/|%5C%2F|\\/)[^\s<>\"]*[^\s<>\".,;:\]])",
                  _doi, text, flags=re.I)
    text = re.sub(r"`([^`]+)`", lambda m: "<code>%s</code>" % m.group(1), text)
    # Emphasis markers must hug their text: "*word*" is emphasis, "***, **, and *" is a
    # significance legend. Without the rule a table note came out as interleaved empty tags,
    # which is why transcribers started wrapping the legend in mathematics to protect it.
    # The emphasised run may not begin or end on an asterisk. Allowing it to end on one let
    # the opening "**" of "*, **, and *** denote significance" pair with the last star of
    # the "***", so /size/ printed its own legend as "*, , and *" in five table notes: the
    # note defined symbols it had just swallowed. The comment above is about the other
    # ordering, "***, **, and *", which this rule already handled.
    _emph = r"(?=[^*]*[A-Za-z0-9])([^*\s](?:[^*]*[^*\s])?)"
    text = re.sub(r"\*\*" + _emph + r"\*\*", lambda m: "<b>%s</b>" % m.group(1), text)
    text = re.sub(r"(?<!\*)\*" + _emph + r"\*(?!\*)", lambda m: "<i>%s</i>" % m.group(1), text)
    text = text.replace("---", "&#8212;")

    for i, fragment in enumerate(parked):
        text = text.replace(_PLACEHOLDER.format(i), fragment)
    return text


# ---------------------------------------------------------------- block parsing

RE_H2 = re.compile(r"^##\s+(?!#)(.*)$")
RE_H3 = re.compile(r"^###\s+(?!#)(.*)$")
RE_H4 = re.compile(r"^####\s+(.*)$")
RE_EQ = re.compile(r"^\$\$(.+?)\$\$\s*(?:\(([^)]+)\))?\s*$")
RE_TABLE_CAP = re.compile(
    r"^TABLE\s+([A-Za-z]?\.?\d+(?:\.\d+)?[A-Za-z]?)"
    r"(\s*\(\s*(?:continued|cont\.?)\s*\))?\s*\.\s*(.*)$", re.I)
# An appendix table is numbered "A.1" as often as "A1", and the dot between the letter and
# the number is not the full stop that ends the caption's number: without the optional dot
# here, "TABLE A.1. Caption" is not a caption at all and prints as a stray paragraph above
# an untitled table.
# "(continued)" is written either before or after the caption's full stop, depending on who
# transcribed it. Both mean the same thing: this is the second panel of a table too tall for
# one printed page, not a second table with the same number.
RE_CONT_LEAD = re.compile(r"^\(\s*(?:continued|cont\.?)\s*\)\s*", re.I)
# The same shape as RE_TABLE_CAP above, and for the same reason: an appendix figure is
# numbered "I.4.1" or "A.1" as often as "A1", and without the optional dot and the repeated
# dotted parts such a caption is not a caption at all -- it prints as a stray paragraph and
# the artwork beside it is never emitted. verify_transcript cannot see this, because the
# caption text IS in the paper either way.
RE_LI = re.compile(r"^(\s*)-\s+(.+)$")
# The label may be purely alphabetic. remittances prints one unnumbered figure, under
# "Appendix E", and requiring a digit meant "FIGURE E." matched nothing: the line was
# emitted as ordinary prose and the figure beside it was never shown at all.
RE_FIG_CAP = re.compile(
    r"^FIGURE\s+((?:[A-Za-z]{0,3}\.?\d+(?:\.\d+)*[A-Za-z]?|[A-Za-z]{1,2}))(\s*\(no artwork\))?\s*\.\s*(.*)$",
    re.I)
RE_FIG_NOTE = re.compile(r"^(Notes?|Source):\s")
RE_FIG_ALT = re.compile(
    r"^ALT\s+((?:[A-Za-z]{0,3}\.?\d+(?:\.\d+)*[A-Za-z]?|[A-Za-z]{1,2}))\s*\.\s*(.+)$", re.I)
RE_LIST_ITEM = re.compile(r"^([0-9]+|[ivxlcdm]+)\.\s+(.*)$")


def slug(text):
    text = text.lower().replace(".", "-")
    text = re.sub(r"[^\w\s-]", "", text)
    return re.sub(r"[\s_]+", "-", text).strip("-")


class Builder:
    def __init__(self, project, meta):
        self.project = project
        self.meta = meta
        self.out = []
        self._matched_refs = 0
        self.toc = []
        self.refs_numbered = False
        self.in_frontmatter = False
        self._ref_seq = 0
        # Every id emitted on the page, so a repeated one gets a suffix instead of a twin.
        # Papers print an endnote block per PDF page, so both the section anchor and the
        # note numbers repeat within one document.
        self._anchors = {}
        # ALT: lines collected from the transcript, keyed by figure number. A caption names
        # the finding; alt has to describe the picture, and only a person who has looked at
        # the artwork can write that. Optional -- without one the caption is used.
        self.fig_alt = {}
        # Endnote <li> collected from every "## ENDNOTES" block, emitted once at the end.
        self._endnotes = []
        self.abstract = []

    # -- emit helpers
    def w(self, s):
        self.out.append(s)

    def para(self, lines):
        if not lines:
            return
        text = " ".join(l.strip() for l in lines).strip()
        if text and getattr(self, "_collect_abstract", False):
            self.abstract.append(re.sub(r"[*`]", "", text))
        if text:
            # A superscript in the author block marks an affiliation, not a reference.
            self.w("<p>%s</p>" % inline(text, self.refs_numbered, not self.in_frontmatter))

    def build(self, src):
        # Only a "1." *inside the reference list* means the references are numbered. A paper
        # with author-year references and numbered endnotes has a "1." too, and reading it as
        # a reference number sends every endnote marker to a #ref- anchor that does not exist.
        # The list ends at the next heading: several papers print their endnotes after their
        # references, so "somewhere below the REFERENCES line" is not the same section.
        # Case-insensitive on purpose. This used to match REFERENCES only, so a transcript
        # heading its list "## References" was never examined for numbering and rendered
        # unnumbered whatever it contained. Two papers were right only because of that:
        # scc and climate numbered their transcripts while their articles print unnumbered
        # lists, and normalising the heading's case would have put 59 and 31 numbers on
        # pages that should carry none. Both transcripts have since been unnumbered, so no
        # page depends on the accident and the guard can say what it means.
        m_refs = re.search(r"^##\s+(?:REFERENCES|BIBLIOGRAPHY|LITERATURE CITED).*$",
                           src, re.M | re.I)
        self.refs_numbered = False
        if m_refs:
            rest = src[m_refs.end():]
            m_next = re.search(r"^##\s+", rest, re.M)
            section = rest[:m_next.start()] if m_next else rest
            self.refs_numbered = bool(re.search(r"^1\.\s", section, re.M))
        lines = src.split("\n")
        i = 0
        buf = []
        mode = None          # None | 'abstract' | 'frontmatter' | 'references' | 'endnotes'
        pending_table = None  # (number, caption)
        pending_fig = None    # (number, caption, has_art)
        just_closed_table = False

        def flush():
            nonlocal buf
            self.para(buf)
            buf = []

        def close_mode():
            nonlocal mode
            if mode in ("abstract", "frontmatter"):
                self.w("</div>")
                self.in_frontmatter = False
                self._collect_abstract = False
            elif mode == "references":
                self.w("</ol>")
            mode = None

        while i < len(lines):
            line = lines[i]
            stripped = line.strip()

            if not stripped:
                flush()
                just_closed_table = False
                i += 1
                continue

            if stripped.startswith("#") and not stripped.startswith("####"):
                m2, m3 = RE_H2.match(stripped), RE_H3.match(stripped)
                if stripped.startswith("# ") and not m2 and not m3:
                    i += 1
                    continue

            m = RE_H4.match(stripped)
            if m:
                flush()
                self.w('<h4 class="runin">%s</h4>' % inline(m.group(1), self.refs_numbered))
                i += 1
                continue

            m = RE_H3.match(stripped)
            if m:
                flush()
                if mode in ("references", "endnotes"):
                    close_mode()
                head = m.group(1).strip()
                anchor = "sec-" + slug(head.split("|")[0].strip() or head)
                self.w('<h3 id="%s">%s</h3>'
                       % (anchor, inline(heading_label(head), self.refs_numbered)))
                self.toc.append((3, anchor, head))
                i += 1
                continue

            m = RE_H2.match(stripped)
            if m:
                flush()
                close_mode()
                head = m.group(1).strip()
                upper = head.upper()
                if upper.startswith("KEYWORDS:"):
                    self.w('<p class="keywords"><b>Keywords:</b> %s</p>'
                           % inline(head.split(":", 1)[1].strip(), self.refs_numbered))
                    i += 1
                    continue
                if upper == "FRONTMATTER":
                    self.w('<div class="frontmatter">')
                    mode = "frontmatter"
                    self.in_frontmatter = True
                    i += 1
                    continue
                if upper == "ABSTRACT":
                    self.w('<div class="abstract">')
                    self.w("<h2>Abstract</h2>")
                    mode = "abstract"
                    self._collect_abstract = True
                    i += 1
                    continue
                anchor = "sec-" + slug(head.split("|")[0].strip() or head)
                if anchor in self._anchors:
                    self._anchors[anchor] += 1
                    anchor = "%s-%d" % (anchor, self._anchors[anchor])
                else:
                    self._anchors[anchor] = 1
                self.w('<h2 id="%s">%s</h2>'
                       % (anchor, inline(heading_label(head), self.refs_numbered)))
                self.toc.append((2, anchor, head))
                if upper.startswith("REFERENCES"):
                    # Filled in at the end of the render, once it is known whether any
                    # reference on this page actually got a matched link to explain.
                    self.w(REF_NOTE_SLOT)
                    self.w('<ol class="references%s">'
                           % ("" if self.refs_numbered else " unnumbered"))
                    mode = "references"
                elif upper.startswith("ENDNOTE"):
                    # Buffered, not emitted: see _endnotes.
                    self.out.pop()           # the <h2> just written
                    self.toc.pop()
                    self._anchors[anchor] -= 1
                    if not self._anchors[anchor]:
                        del self._anchors[anchor]
                    mode = "endnotes"
                i += 1
                continue

            if mode in ("references", "endnotes"):
                m = RE_LIST_ITEM.match(stripped)
                if m:
                    key, body = m.group(1), m.group(2)
                    j = i + 1
                    while j < len(lines) and lines[j].strip() and not RE_LIST_ITEM.match(lines[j].strip()) \
                            and not lines[j].strip().startswith("#"):
                        body += " " + lines[j].strip()
                        j += 1
                    idprefix = "ref-" if mode == "references" else "note-"
                    style = ""
                    if mode == "references" and key.isdigit():
                        # The CSS counter already produces 1, 2, 3 ... Only a list whose
                        # printed numbers skip needs to be told where it is, and writing the
                        # style on every item otherwise leaves a no-op on every line.
                        expected = self._ref_seq + 1
                        if int(key) != expected:
                            style = ' style="counter-reset:rf %d"' % (int(key) - 1)
                        self._ref_seq = int(key)
                    rendered = inline(body, self.refs_numbered)
                    if mode == "references":
                        # The matched DOI first: it is a link cites_on_site can then read,
                        # so a reference to a paper published here reaches it either way.
                        link = matched_doi_link(rendered)
                        self._matched_refs += bool(link)
                        rendered += link
                        rendered += cites_on_site(rendered, self.project)
                    lid = "%s%s" % (idprefix, key)
                    if lid in self._anchors:
                        self._anchors[lid] += 1
                        lid = "%s-%d" % (lid, self._anchors[lid])
                    else:
                        self._anchors[lid] = 1
                    item = '<li id="%s"%s>%s</li>' % (lid, style, rendered)
                    if mode == "endnotes":
                        self._endnotes.append(item)
                    else:
                        self.w(item)
                    i = j
                    continue
                if mode == "references":
                    # An author-year reference list carries no numbers to key an id off; the
                    # entries are still list items, one per paragraph, not loose <p> in an <ol>.
                    body = stripped
                    j = i + 1
                    while j < len(lines) and lines[j].strip() and not lines[j].strip().startswith("#"):
                        body += " " + lines[j].strip()
                        j += 1
                    rendered = inline(body, self.refs_numbered)
                    link = matched_doi_link(rendered)
                    self._matched_refs += bool(link)
                    rendered += link
                    self.w("<li>%s</li>" % (rendered + cites_on_site(rendered, self.project)))
                    i = j
                    continue

            m = RE_EQ.match(stripped)
            if m:
                flush()
                tex, num = m.group(1), m.group(2)
                self.w('<div class="eqn"><div class="eqbody">%s</div>%s</div>' % (
                    _mathml(tex, display=True),
                    '<div class="eqno">(%s)</div>' % html.escape(num) if num else ""))
                i += 1
                continue

            m = RE_TABLE_CAP.match(stripped)
            if m:
                flush()
                num, cont, cap = m.group(1), bool(m.group(2)), m.group(3)
                if RE_CONT_LEAD.match(cap):
                    cap = RE_CONT_LEAD.sub("", cap)
                    cont = True
                pending_table = (num, cap, cont)
                i += 1
                continue

            # "ALT 2. text" -- alternative text for FIGURE 2, written above it. It has to
            # come BEFORE the figure line, because the figure is emitted the moment that line
            # is read. Naming the number rather than relying on position keeps a transcript
            # readable and makes a misplaced ALT a no-op rather than a wrong description.
            _m = RE_FIG_ALT.match(stripped)
            if _m:
                self.fig_alt[_m.group(1)] = _m.group(2).strip()
                i += 1
                continue
            m = RE_FIG_CAP.match(stripped)
            if m:
                flush()
                pending_fig = (m.group(1), m.group(3), not m.group(2))
                self.emit_figure(*pending_fig)
                pending_fig = None
                i += 1
                # The paragraph on the line DIRECTLY under a figure caption is that
                # figure's note, exactly as for a table. It has to stay a line of its own
                # rather than ride on the caption, because verify_transcript's prose
                # extractor drops every line starting FIGURE/TABLE/ALT: a note carried on
                # the caption line is never compared against the PDF again. Kept separate
                # it is still checked, and .fig-note (already in paper.css, and until now
                # never emitted) sets it as the small print it is instead of body prose.
                if i < len(lines) and RE_FIG_NOTE.match(lines[i].strip()):
                    note = []
                    while i < len(lines) and lines[i].strip():
                        note.append(lines[i].strip())
                        i += 1
                    self.w('<p class="fig-note">%s</p>'
                           % inline(" ".join(note), self.refs_numbered))
                continue

            if stripped.startswith("|"):
                flush()
                rows = []
                # A blank line between two rows is not the end of the table. Some transcripts
                # space their rows out, and reading a blank line as a boundary turned one of
                # beauty's tables into fifty-one tables of a single row each -- which a screen
                # reader announces as fifty-one tables, and which is not what the paper prints.
                # A table ends at the first line that is neither blank nor a row; the caption
                # of the next table is such a line, so two tables still cannot merge.
                while i < len(lines):
                    if lines[i].strip().startswith("|"):
                        rows.append(lines[i].strip())
                        i += 1
                        continue
                    if lines[i].strip():
                        break
                    j = i
                    while j < len(lines) and not lines[j].strip():
                        j += 1
                    if j < len(lines) and lines[j].strip().startswith("|"):
                        i = j
                        continue
                    break
                self.emit_table(rows, pending_table)
                pending_table = None
                just_closed_table = True
                continue

            # A paragraph that follows a table with no blank line between them is that
            # table's note, whatever word it starts with. Requiring it to start with "Note"
            # made transcribers write a label the journal had not printed.
            if just_closed_table:
                j = i
                note = []
                while j < len(lines) and lines[j].strip():
                    note.append(lines[j].strip())
                    j += 1
                self.w('<p class="table-note">%s</p>'
                   % inline(" ".join(note), self.refs_numbered, in_table=True))
                i = j
                just_closed_table = False
                continue

            # A markdown list. The 2026 reporting guidelines are a checklist: half the
            # paper is bullets and many carry sub-bullets, and until this branch existed
            # the builder had no list construct at all, so they ran together into one
            # paragraph with literal "- " markers. Blank lines between items are allowed:
            # a list ends at the first non-blank line that is not an item, or at a heading.
            mli = RE_LI.match(line)
            if mli and mode not in ("references", "endnotes"):
                flush()
                items = []
                while i < len(lines):
                    ln = lines[i]
                    if not ln.strip():
                        j = i + 1
                        while j < len(lines) and not lines[j].strip():
                            j += 1
                        if j < len(lines) and RE_LI.match(lines[j]):
                            i = j
                            continue
                        break
                    m_li = RE_LI.match(ln)
                    if m_li:
                        items.append((len(m_li.group(1)), m_li.group(2).strip()))
                        i += 1
                        continue
                    # a wrapped continuation of the item above, but never a heading,
                    # a table row or a caption
                    if items and not ln.lstrip().startswith(("#", "|")) \
                            and not RE_FIG_CAP.match(ln.strip()) \
                            and not RE_TABLE_CAP.match(ln.strip()):
                        items[-1] = (items[-1][0], items[-1][1] + " " + ln.strip())
                        i += 1
                        continue
                    break
                self.emit_list(items)
                continue

            buf.append(line)
            i += 1

        flush()
        close_mode()
        if self._endnotes:
            # One section, at the end, in the order the notes were met. The transcripts carry
            # a block per PDF page; inline they cut the running text, sometimes mid-word.
            self.w('<h2 id="sec-endnotes">ENDNOTES</h2>')
            self.toc.append((2, "sec-endnotes", "ENDNOTES"))
            # A paper whose notes do not begin at 1 needs the list to say so. reforms prints
            # notes 2, 3 and 4 -- its note 1 is the title footnote, carried in the front
            # matter -- and its ids and its superscripts both say 2, 3, 4, but a bare <ol>
            # numbers its items 1, 2, 3. A reader clicking superscript 2 landed on an item
            # displayed as 1. The stylesheet's own comment says the notes are "numbered as
            # the paper numbers them", which is the intent this restores.
            _first = re.match(r'<li id="note-(\d+)"', self._endnotes[0] or "")
            _start = int(_first.group(1)) if _first else 1
            # Papers that number their notes i, ii, iii (pcc, pcc_survey, correlations) need
            # the list to say so too: their superscripts read ii while a bare <ol> printed 2.
            _roman = re.match(r'<li id="note-[ivxlc]+"', self._endnotes[0] or "")
            self.w('<ol class="endnotes"%s%s>' % ('' if _start == 1 else ' start="%d"' % _start,
                                                 ' type="i"' if _roman else ''))
            for item in self._endnotes:
                self.w(item)
            self.w("</ol>")
        if self.meta.get("transcript_end_note"):
            self.w("<p>%s</p>" % inline(self.meta["transcript_end_note"], self.refs_numbered))
        page = rejoin_hyphens("\n".join(self.out))
        if self._matched_refs:
            return page.replace(REF_NOTE_SLOT, REF_NOTE)
        # With its newline: an unfilled slot must leave no trace, not a blank line.
        return page.replace(REF_NOTE_SLOT + "\n", "").replace(REF_NOTE_SLOT, "")

    def emit_list(self, items):
        """Render a markdown list, nesting on indentation.

        Each item is (indent, text); the distinct indents are ranked, so any consistent
        indentation works and the transcript does not have to guess the builder's unit. A
        nested list is emitted inside its parent's open <li>, which is where it belongs:
        as a sibling of the <li> it would be invalid, and a screen reader would announce
        the sub-items as a separate list rather than as part of the item above them.
        """
        if not items:
            return
        rank = {d: n for n, d in enumerate(sorted({d for d, _ in items}))}
        depth, open_li = 0, []
        for d, text in items:
            n = rank[d]
            while depth > n + 1:
                if open_li[-1]:
                    self.w("</li>")
                self.w("</ul>")
                open_li.pop()
                depth -= 1
            if depth == n + 1 and open_li[n]:
                self.w("</li>")
                open_li[n] = False
            while depth < n + 1:
                self.w("<ul>")
                open_li.append(False)
                depth += 1
            self.w("<li>%s" % inline(text, self.refs_numbered, not self.in_frontmatter))
            open_li[n] = True
        while depth:
            if open_li[-1]:
                self.w("</li>")
            self.w("</ul>")
            open_li.pop()
            depth -= 1

    def emit_table(self, rows, caption):
        # A cell may CONTAIN a pipe: the MAIVE paper writes "|MAIVE| > |PET-PEESE|" for
        # absolute values. "\|" is that pipe, and the split has to step over it, or one cell
        # becomes five and the row no longer lines up with its header.
        def _tick(c):
            """A lone checkmark is a yes, and a screen reader should hear one.

            The MAIVE paper's Table 1 marks seven estimators against three properties with a
            checkmark and nothing else, so read aloud it is "Simple average, blank, blank,
            blank". The glyph stays exactly as printed; the word is added for assistive
            technology only, in the .vh class paper.css already carries.

            "checked" rather than "yes" on purpose. It describes the MARK, which is true in
            any table; "yes" describes an answer, and learning's Table A1 has columns headed
            Fully, Partial and No, where a tick under the last would be read out as "No,
            yes"."""
            return c + '<span class="vh"> checked</span>' if c.strip() in ("\u2713", "&#10003;") else c

        def _cells(r):
            return [c.strip().replace("\x00PIPE\x00", "\\|")
                    for c in r.replace("\\|", "\x00PIPE\x00").strip("|").split("|")]
        cells = [_cells(r) for r in rows]
        body = [r for r in cells if not all(re.fullmatch(r":?-{2,}:?", c or "-") for c in r)]
        if not body:
            return
        header, rest = body[0], body[1:]
        width = max(len(r) for r in body)
        # A SECOND header row: full width, first cell empty, sitting directly under a header
        # that is narrower than the table. Table 3 of the MAIVE paper prints "All effect
        # sizes / PET-PEESE significant" over "Absolute / % / Absolute / %"; without this the
        # sub-header became an ordinary data row and the group labels sat over the wrong
        # columns.
        header2 = None
        if (rest and len(header) < width and len(rest[0]) == width
                and not rest[0][0].strip()):
            header2, rest = rest[0], rest[1:]
        # A row with ONE cell in a wider table is a row-group header, not a one-cell row:
        # "(a) All meta-analyses", "(b) Meta-analyses with F > 10".
        def _span(cells, n):
            """colspan for each cell of a short header row, spread over the real width."""
            if len(cells) == n or len(cells) < 2:
                return [1] * len(cells)
            each, remainder = divmod(n - 1, len(cells) - 1)
            return [1] + [each] * (len(cells) - 2) + [each + remainder]
        self.w('<div class="table-scroll">')
        cont = bool(caption and len(caption) > 2 and caption[2])
        self.w('<table%s>' % (' class="continued"' if cont else ""))
        if caption:
            num, cap = caption[0], caption[1]
            # A paper that labels its appendix tables in words ("Appendix Table 1: ...")
            # keeps its own label; prefixing "Table A1." printed both (pcc_survey).
            _own = re.match(r"((?:Online |Supplementary )?Appendix Table [A-Z]?\.?\d+[A-Za-z]?)"
                            r"\s*[:.]\s*(.*)$", cap)
            label = _own.group(1) if _own else "Table %s" % num
            if _own:
                cap = _own.group(2)
            self.w("<caption><b>%s%s.</b> %s</caption>" % (
                html.escape(label), " (continued)" if cont else "",
                inline(cap, self.refs_numbered)))
        _sp = _span(header, width)
        _thead = "<tr>%s</tr>" % "".join(
            '<th scope="col"%s>%s</th>' % ((' colspan="%d"' % w) if w > 1 else "",
                                           inline(c, self.refs_numbered, in_table=True))
            for c, w in zip(header, _sp))
        if header2:
            _thead += "<tr>%s</tr>" % "".join(
                '<th scope="col">%s</th>' % inline(c, self.refs_numbered, in_table=True)
                for c in header2)
        self.w("<thead>%s</thead>" % _thead)
        self.w("<tbody>")
        for r in rest:
            if len(r) == 1 and width > 1:
                self.w('<tr><th scope="rowgroup" colspan="%d">%s</th></tr>'
                       % (width, inline(r[0], self.refs_numbered, in_table=True)))
                continue
            tds = []
            for k, c in enumerate(r):
                numeric = bool(re.fullmatch(r"[\s−–<>=.,%\d()+-]*", c)) and any(
                    ch.isdigit() for ch in c)
                if k == 0:
                    tds.append('<th scope="row">%s</th>'
                               % inline(c, self.refs_numbered, in_table=True))
                else:
                    tds.append('<td%s>%s</td>' % (' class="num"' if numeric else "",
                                                  _tick(inline(c, self.refs_numbered,
                                                               in_table=True))))
            self.w("<tr>%s</tr>" % "".join(tds))
        self.w("</tbody></table></div>")

    def emit_figure(self, num, caption, has_art):
        if has_art:
            src = "figures/fig%s.png" % num
            if not os.path.exists(os.path.join(page_dir(self.project, self.meta), src)):
                raise SystemExit("%s: figure %s has no artwork at %s%s"
                                 % (self.project, num, page_href(self.project, self.meta), src))
            self.w("<figure>")
            # The caption says what the figure shows; a placeholder alt says nothing to
            # anyone who cannot see it. An ALT: line in the transcript beats the caption,
            # because a caption names the finding while alt has to describe the picture.
            alt = self.fig_alt.pop(num, None)
            if not alt:
                alt = re.sub(r"[*`]|\$[^$]*\$", "", caption)
                # ^{56} is a citation marker, not something to read out. It was reaching the
                # alt text verbatim.
                alt = re.sub(r"[\^_]\{[^}]*\}", "", alt)
                # The NOTES belong to the visible caption, not to the alt: they explain the
                # figure to someone who can see it. Cutting them keeps alt to the description
                # and stops the 300-character cap landing mid-word, which it did on 96 images.
                alt = re.split(r"\s(?:Notes?|Source):\s", alt, maxsplit=1)[0]
                alt = re.sub(r"\s+([.,;:])", r"\1", re.sub(r"\s+", " ", alt)).strip()
                alt = "Figure %s. %s" % (num, alt) if alt else "Figure %s" % num
                if len(alt) > 300:                      # still long: break on a word
                    alt = alt[:300].rsplit(" ", 1)[0].rstrip(",;:") + "..."
            self.w('<img src="%s" alt="%s" />' % (src, html.escape(alt, quote=True)))
            self.w("<figcaption><b>Figure %s.</b> %s</figcaption>" % (
                html.escape(num), inline(caption, self.refs_numbered)))
            self.w("</figure>")
        else:
            # A caption with no artwork under it reads as a figure that failed to load.
            # It is not: the plot was not extracted, and it is in the PDF this page links.
            # 128 blocks across 29 pages said nothing at all about that, leaving the
            # reader to guess whether the page was broken. Say it in real text rather than
            # a CSS pseudo-element, so it reaches llms-full.txt and a screen reader too.
            here = ' <span class="fig-where">The figure is in the PDF.</span>' \
                if pdf_href(self.project, self.meta) else ""
            self.w('<div class="fig-inpdf"><p><b>Figure %s.</b> %s%s</p></div>' % (
                html.escape(num), inline(caption, self.refs_numbered), here))


# ---------------------------------------------------------------- page shell

FOOTER = None



_CANONICAL_PERSON = {
    "tomas havranek": ("https://meta-analysis.cz/#th", "https://orcid.org/0000-0002-3158-2539"),
    "t havranek": ("https://meta-analysis.cz/#th", "https://orcid.org/0000-0002-3158-2539"),
    "zuzana irsova": ("https://meta-analysis.cz/#zi", "https://orcid.org/0000-0002-0753-8124"),
    "zuzana havrankova": ("https://meta-analysis.cz/#zi", "https://orcid.org/0000-0002-0753-8124"),
    "zuzana irsova havrankova": ("https://meta-analysis.cz/#zi", "https://orcid.org/0000-0002-0753-8124"),
}


def _person_node(name):
    """Same mapping as generate_seo.person(): the two owners point at the canonical
    entities, every other co-author stays a bare named Person."""
    key = re.sub(r"[^a-z ]", "", (name or "").lower()).strip()
    hit = _CANONICAL_PERSON.get(key)
    if hit:
        return {"@type": "Person", "@id": hit[0], "name": name, "sameAs": hit[1]}
    return {"@type": "Person", "name": name}


def load_footer():
    """Take the footer from a page that already has it, so one footer exists on the site."""
    global FOOTER
    if FOOTER is None:
        # NOT maive/paper: that page is now generated by this very script, so reading the
        # footer out of it would read whatever the previous run wrote and could carry a stale
        # footer forward silently. guidelines/guide is hand-maintained and stays put.
        src = open(os.path.join(ROOT, "guidelines", "guide", "index.html"),
               encoding="utf-8").read()
        m = re.search(r"<footer class=\"site-foot\">.*?</footer>", src, re.S)
        FOOTER = m.group(0)
    return FOOTER


def esc_attr(s):
    return html.escape(s or "", quote=True)


def _home_label(meta, parent_label):
    """What to call the link back to the paper's own landing page.

    "Data and code" is right for a meta-analysis, whose landing carries exactly that.
    It is wrong for a document filed under another project's landing: the MAER-Net
    guidelines sit under /guidelines/, which is the practitioner's guide, and has
    neither data nor code for them. Such an entry names the link itself.

    And it was wrong for the applied papers, whose landings carry a PDF and nothing else.
    /tourist/, /taxrev/, /passthrough/ and /transmission/ each hold an index, a PDF and a
    social image; the label promised a reader data and code that are not there. The label
    is now read off the directory rather than assumed: a landing that serves a data or code
    file says so, and one that does not is called what it is.
    """
    if meta.get("home_label"):
        return meta["home_label"]
    if parent_label:
        return "The paper"
    return "Data and code" if _has_data_or_code(meta) else "Paper page"


DATA_CODE_EXT = (".xlsx", ".xls", ".csv", ".do", ".R", ".r", ".py", ".dta", ".zip", ".ipynb")


def _has_data_or_code(meta):
    """Whether this paper's landing directory actually serves a data or code file."""
    d = os.path.join(ROOT, (meta.get("project") or "").strip("/"))
    if not os.path.isdir(d):
        return False
    for f in os.listdir(d):
        if f.endswith(DATA_CODE_EXT):
            return True
    return False


def _short_title(parent_label, label, meta):
    base = parent_label or label
    if len(base) <= 60:
        return base
    lit = (meta.get("literature") or "").strip()
    if parent_label or not lit:
        return base.split(":")[0]
    return lit if len(lit) <= 60 else lit.split(":")[0]


def _doi_label(meta):
    """What the link actually opens, not what the page happens to serve.

    A working paper whose research was published later still links the published
    article by its DOI, and calling that link "Working paper" sent the reader to the
    version of record under the opposite name."""
    url = meta.get("doi_or_publisher_url") or ""
    if (meta.get("version") or "").lower() == "working_paper":
        return "Published version" if "doi.org/" in url else "Working paper"
    return "Version of record"


# What a social card actually needs, rather than what merely counts as an image.
# 600x315 is the large-card threshold the major platforms use; below it they fall back to
# a small square thumbnail cropped out of the middle. The aspect bounds exist because they
# crop to roughly 1.91:1: a tall portrait loses the axis labels and legend along the
# bottom, and a 6:1 strip survives only as a band across its own middle.
CARD_MIN_W, CARD_MIN_H = 600, 315
# Cropping a 3:1 image to 1.91:1 still keeps about two thirds of its width, and a wide
# two-panel chart survives that. A 6:1 strip does not. The bounds are set where the
# picture stops being readable, not at the platforms' ideal shape, because a merely wide
# chart is still far better than no picture at all.
CARD_MIN_RATIO, CARD_MAX_RATIO = 0.8, 3.0

# An alt written for a screen reader sitting mid-document can lean on the sentence around
# it. A card description stands alone in a feed, so the ones that trail off, that lost
# their maths to the converter, or that carry a publisher's boilerplate are worse than the
# paper's own title. Each pattern below is a real example from this site.
_BAD_ALT = re.compile(
    r",,|\(\)|\bof,|\[Colour figure|wileyonlinelibrary|\bshows\b.*\bdistribution$", re.I)


def _usable_alt(alt):
    """Whether this alt reads as a complete description on its own."""
    a = html.unescape(alt or "").strip()
    return bool(a) and a.endswith((".", "!", "?")) and not _BAD_ALT.search(a)


def card_image(project, meta, body):
    """The figure a link to this page should show when it is shared, or None.

    The landing pages have picked one this way for a while; the full-text pages never
    did, so every one of them shared as a bare text card -- on the pages carrying the
    actual papers, which are the ones worth sharing.

    The size and shape test is the point of this function, not a formality. A first pass
    used the 200x200 floor the landing pages mention and it selected, for /inflation/,
    a 1273x212 sliver that is not a figure at all: a mis-cropped strip showing the tail
    of a bibliography entry and the heading "A PRISMA flow diagram", under an alt that
    confidently described a flow diagram. generate_seo already records the same lesson
    from the other direction, when a fallback to the 58-pixel navigation gradient made
    every share render as a blue smear. A text card beats a misleading one, so a page
    whose figures do not clear the bar keeps the text card; thirteen embed no figure at
    all and never had the option.
    """
    d = page_dir(project, meta)
    for m in re.finditer(r'<img src="(figures/[^"]+)"[^>]*?alt="([^"]*)"', body):
        try:
            with open(os.path.join(d, m.group(1)), "rb") as fh:
                head = fh.read(24)
        except OSError:
            continue                       # emit_figure already refuses missing artwork
        if head[:8] != bytes((137, 80, 78, 71, 13, 10, 26, 10)) or head[12:16] != b"IHDR":
            continue
        w, h = struct.unpack(">II", head[16:24])
        if w < CARD_MIN_W or h < CARD_MIN_H:
            continue
        if not (CARD_MIN_RATIO <= w / h <= CARD_MAX_RATIO):
            continue
        return m.group(1), (m.group(2) if _usable_alt(m.group(2)) else ""), w, h
    return None


def build_page(project, meta, body, toc):
    ref = meta.get("reference_line") or ""
    doi = meta.get("doi_or_publisher_url") or ""
    journal = meta.get("journal") or ""
    year = meta.get("year")
    authors = meta.get("authors") or []
    label = meta.get("title") or project        # how the site files it
    title = article_title(meta)                 # how the journal printed it
    abstract = (meta.get("abstract") or "").strip()

    here = page_href(project, meta)
    home = meta.get("parent") or "/%s/" % project
    _card = card_image(project, meta, body)

    ld = {
        "@context": "https://schema.org",
        "@graph": [{
            "@type": "ScholarlyArticle",
            "@id": "https://meta-analysis.cz%s#article" % here,
            "mainEntityOfPage": "https://meta-analysis.cz%s" % here,
            "url": "https://meta-analysis.cz%s" % here,
            "headline": title,
            "name": title,
            "inLanguage": "en",
            "license": "https://creativecommons.org/licenses/by/4.0/",
            "isAccessibleForFree": True,
            "author": [_person_node(a) for a in authors],
            "isPartOf": {"@id": "https://meta-analysis.cz/#website"},
        }]
    }
    art = ld["@graph"][0]
    # The landing pages put the same figure in their ScholarlyArticle graph; these did
    # not, so the structured data described an article with no image while the head
    # advertised one two lines above.
    if _card:
        art["image"] = "https://meta-analysis.cz%s%s" % (here, _card[0])
    # Computed here rather than beside the citation tags below: the JSON-LD needs it
    # first, and it was the JSON-LD that kept marrying the working paper to the
    # article's DOI after the meta tags stopped.
    _wp = (meta.get("version") or "record").lower() == "working_paper"
    # A supplement is not the article: it carries the article's DOI so a reader can
    # reach it, but claiming that DOI as its own identifier under the supplement's own
    # title gives one DOI two titles, which is the same defect as the working paper.
    _suppl = bool(meta.get("parent_label"))
    if abstract:
        art["abstract"] = abstract
    # Only a page that SERVES a working paper is dated by it. Four pages host the published
    # article and merely reproduce a working paper's text; they carry a technical_report
    # block to record which one, and reading the year from it unconditionally dated the
    # article to the working paper's year beside the article's own DOI and pages.
    _tr_year = ((meta.get("technical_report") or {}).get("year")
                if (meta.get("version") or "record").lower() == "working_paper" else None)
    if year:
        art["datePublished"] = str(_tr_year or year)
    if journal and not (_wp or _suppl):
        art["isPartOf"] = {"@type": "Periodical", "name": journal}
    elif _suppl and meta.get("parent"):
        art["isPartOf"] = {"@id": "https://meta-analysis.cz%s#article" % meta["parent"]}
    if doi.startswith("https://doi.org/"):
        if _wp or _suppl:
            art["isBasedOn"] = doi
        else:
            art["sameAs"] = doi
            art["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI",
                                 "value": doi.replace("https://doi.org/", "")}

    # The VISIBLE title of a page that serves an earlier edition is that edition's, which is
    # what article_title() returns. The Scholar tag is a different claim: it says which
    # published work this page is, and it sits beside citation_doi, citation_journal_title,
    # citation_volume and citation_firstpage. transmission served the CNB working paper's
    # title next to the article's DOI, telling Scholar that a differently titled document is
    # that article -- the failure generate_seo.py documents and guards against for
    # crisis_ews. An explicit citation_title in papers.json settles it.
    cite_meta = ['<meta name="citation_title" content="%s" />'
                 % esc_attr(meta.get("citation_title") or title)]
    cite_meta += ['<meta name="citation_author" content="%s" />' % esc_attr(a) for a in authors]
    if year:
        cite_meta.append('<meta name="citation_publication_date" content="%s" />'
                         % (_tr_year or year))
    # Same gate as generate_seo: a page serving the working paper must not be tagged
    # as the journal article whose citation it carries, or Scholar reads two
    # differently titled documents as one record at one DOI.
    if _wp and meta.get("technical_report"):
        _tr = meta["technical_report"]
        cite_meta.append('<meta name="citation_technical_report_institution" content="%s" />'
                         % esc_attr(_tr["institution"]))
        cite_meta.append('<meta name="citation_technical_report_number" content="%s" />'
                         % esc_attr(str(_tr["number"])))
    if journal and not _wp:
        cite_meta.append('<meta name="citation_journal_title" content="%s" />' % esc_attr(journal))
        # The landing page carries volume, issue and pages; this page carried only the
        # title and the DOI. Two self-canonical pages with the same title and DOI, and
        # the one holding the actual article was the bibliographically thinner of the
        # two. Same parse as generate_seo, so the two pages cannot disagree.
        from generate_seo import parse_ref
        _vip = parse_ref(ref)
        for _k, _tag in (("vol", "citation_volume"), ("iss", "citation_issue"),
                         ("fp", "citation_firstpage"), ("lp", "citation_lastpage")):
            if _vip.get(_k):
                cite_meta.append('<meta name="%s" content="%s" />' % (_tag, _vip[_k]))
    if doi.startswith("https://doi.org/") and not (_wp or _suppl):
        cite_meta.append('<meta name="citation_doi" content="%s" />'
                         % esc_attr(doi.replace("https://doi.org/", "")))

    pdf = pdf_href(project, meta)
    if pdf:
        cite_meta.append('<meta name="citation_pdf_url" content="https://meta-analysis.cz%s" />'
                         % pdf)

    # The description a search engine and a social card show. It used to say "The full text
    # of <reference line>" on every page, and the reference line is the PUBLISHED article.
    # On a page that serves a working paper or a manuscript that is a contradiction the
    # reader can see: /transmission/paper/ served the 2010 CNB working paper under its own
    # title while the snippet announced the full text of a 2012 journal article with a
    # different one. The snippet now says which document this is, the way the visible
    # attribution and the citation tags already do.
    _dv = (meta.get("version") or "record").lower()
    _cite = ref.rstrip(". ") or title
    if _dv == "working_paper":
        desc = "Full text of the working paper behind %s" % _cite
    elif _dv == "accepted_manuscript":
        desc = "Full text of the accepted manuscript of %s" % _cite
    elif _dv == "corrected_manuscript":
        desc = "Full text of the corrected manuscript of %s" % _cite
    else:
        desc = "The full text of %s" % _cite
    # A hard slice cuts whatever is at character 300, and what sits at the end of these is
    # the DOI: marking incentives an accepted manuscript lengthened the prefix by eleven
    # characters and the description went out with "10.1086/74354", one digit short of a
    # real DOI and indistinguishable from one. Cut at a word boundary instead, and drop a
    # trailing fragment rather than publish half an identifier.
    if len(desc) > 300:
        desc = desc[:300].rsplit(" ", 1)[0].rstrip(" ,;:")
        if re.search(r"(doi\.org/|10\.\d{4,9}/)\S*$", desc):
            desc = re.sub(r"\s*\S*(doi\.org/|10\.\d{4,9}/)\S*$", "", desc).rstrip(" .,;:")
        # Dropping the identifier can leave the words that introduced it, so a description
        # ends "available at..." pointing at nothing. Take those with it.
        desc = re.sub(r"(?:\s+(?:available|accessible|online)?\s*\b(?:at|from|via|in|on|and|of|the|doi)\b)+$",
                      "", desc, flags=re.I).rstrip(" .,;:")
        desc += "..."

    toc_html = ""
    if len([t for t in toc if t[0] == 2]) >= 4:
        # A sublist belongs INSIDE the item it hangs off, not beside it. Emitting it as a
        # sibling of the <li> is invalid, and every paper with subsections had it.
        items = []
        depth = 2
        open_li = False
        for level, anchor, head in toc:
            entry = math_as_text(heading_label(head))
            link = '<a href="#%s">%s</a>' % (anchor, html.escape(entry))
            if level == 3:
                if depth == 2:
                    items.append("<ol>")          # opens inside the still-unclosed <li>
                else:
                    items.append("</li>")
                items.append("<li>" + link)
            else:
                if depth == 3:
                    items.append("</li></ol>")
                if open_li:
                    items.append("</li>")
                items.append("<li>" + link)
                open_li = True
            depth = level
        if depth == 3:
            items.append("</li></ol>")
        if open_li:
            items.append("</li>")
        toc_html = ('<nav class="toc" aria-label="Contents"><h2>Contents</h2><ol>%s</ol></nav>'
                    % "".join(items))

    attribution = ["<div class=\"attribution\">"]
    attr_p = []
    if ref:
        attr_p.append(inline(ref))
    # Some reference lines already end with the DOI, and appending it again printed the
    # same URL twice in a row.
    if doi and doi.rstrip("/").replace("https://", "") not in (ref or ""):
        attr_p.append('<a href="%s">%s</a>.' % (esc_attr(doi), html.escape(doi)))
    # What the reader is actually being handed. A page that serves an accepted manuscript or
    # a working paper must not let the citation above imply the publisher's typeset article:
    # the two can differ in the numbers, and on one paper in this corpus they did.
    _v = (meta.get("version") or "record").lower()
    if _v == "accepted_manuscript":
        attr_p.append("The text here is the accepted manuscript, before the publisher's "
                      "copy-editing and typesetting; cite the version of record.")
    elif _v == "working_paper":
        attr_p.append("The text here is the working paper.")
    # Sometimes "accepted manuscript" is true but not the whole truth. On contagion the
    # accepted manuscript carries twenty appendix tables the published article does not
    # print at all, so a reader told only "cite the version of record" would go looking
    # for numbers that are not there. A paper that needs a sentence of its own supplies it.
    if meta.get("version_note"):
        attr_p.append(inline(meta["version_note"]))
    attribution.append("<p>%s</p>" % " ".join(attr_p))
    parent_label = meta.get("parent_label")
    links = []
    if pdf:
        links.append('<a href="%s">%s (PDF)</a>' % (pdf, "Supplement" if parent_label else "Paper"))
    if doi:
        links.append('<a href="%s">%s</a>' % (esc_attr(doi), _doi_label(meta)))
    links.append('<a href="%s">%s</a>' % (home, _home_label(meta, parent_label)))
    attribution.append('<p class="attr-links">%s</p>' % " &nbsp;&middot;&nbsp; ".join(links))
    attribution.append("</div>")

    menu = ['<li class="current_page_item"><a href="%s">Full text</a></li>' % here]
    if pdf:
        menu.append('<li><a href="%s">%s (PDF)</a></li>'
                    % (pdf, "Supplement" if parent_label else "Paper"))
    if doi:
        menu.append('<li><a href="%s">%s</a></li>' % (esc_attr(doi), _doi_label(meta)))
    menu.append('<li><a href="%s">%s</a></li>' % (home, _home_label(meta, parent_label)))
    # A registered supplement is linked FROM the paper it belongs to. The link already runs
    # the other way, and on this paper the text sends the reader across constantly -- "In the
    # Supplementary Information (S1, S3-S6) we report the results" -- so making them go back
    # to the project page to find it is a detour the page can spare them.
    if not parent_label:
        for _slug, _doc in sorted(documents().items()):
            if (_doc.get("parent") or "").rstrip("/") == here.rstrip("/"):
                menu.append('<li><a href="/%s/">Supplement</a></li>'
                            % (_doc.get("slug") or _slug).strip("/"))
    # A reader who has just finished one full text is the likeliest reader of another, and
    # from here the only way to the list of them was the home page.
    menu.append('<li><a href="/papers/">Papers in full</a></li>')
    menu.append('<li><a href="/">All meta-analyses</a></li>')
    # These pages carry no sidebar, so the search box that is on the rest of the site is not
    # on the 55 pages with the most text to search. A menu entry is the way in from here.
    menu.append('<li><a href="/search/">Search</a></li>')

    return """<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "http://www.w3.org/TR/xhtml1/DTD/xhtml1-strict.dtd">
<html lang="en" xmlns="http://www.w3.org/1999/xhtml">
<head>
<meta http-equiv="content-type" content="text/html; charset=utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1" />
<title>{title} (full text)</title>
<meta name="description" content="{desc}" />
<link href="/style.css" rel="stylesheet" type="text/css" />
<link href="/paper.css" rel="stylesheet" type="text/css" />
<link rel="canonical" href="https://meta-analysis.cz{here}" />
{cite_meta}
<meta property="og:site_name" content="meta-analysis.cz" />
<meta property="og:type" content="article" />
<meta property="og:title" content="{title} (full text)" />
<meta property="og:description" content="{desc}" />
<meta property="og:url" content="https://meta-analysis.cz{here}" />{og_image}
<script type="application/ld+json">
{ld}
</script>
</head>
<body>
<div id="wrapper">
<!-- start header -->
<div id="logo">
\t<a class="masthead-home" href="/">meta-analysis.cz</a>
\t<p class="site-name"><a href="{home}">{short}</a></p>
\t<h2> <span class="mk">&raquo;</span>&nbsp;&nbsp;&nbsp; {strapline}</h2>
</div>
<div id="header">
\t<div id="menu">
\t\t<ul>
\t\t\t{menu}
\t\t</ul>
\t</div>
</div>
<!-- end header -->
</div>
<!-- start page -->
<div id="page">
\t<div id="content">
\t\t<div class="post">
\t\t\t<div class="entry">

<h1 class="paper-title">{h1}</h1>
{byline}

{attribution}

{toc}

{body}

\t\t\t</div>
\t\t</div>
\t</div>
</div>
<!-- end page -->
{footer}
</body>
</html>
""".format(
        title=html.escape(title),
        # The masthead names the paper in a few words. Cutting a long title at its first
        # colon gives "Survey Article" for one of them, which names nothing: papers.json
        # already carries the site's own short name for the literature, so use that before
        # falling back to the cut.
        short=html.escape(_short_title(parent_label, label, meta)),
        home=home,
        strapline="the supplement in full" if parent_label else "the full text",
        desc=esc_attr(desc),
        project=project,
        here=here,
        cite_meta="\n".join(cite_meta),
        # Dimensions are emitted because without them a platform scraping the URL for the
        # first time has to fetch the image before it can decide to show a card, and
        # commonly renders the first share with no picture at all.
        og_image=("\n"
                  '<meta property="og:image" content="https://meta-analysis.cz%s%s" />\n'
                  '<meta property="og:image:width" content="%d" />\n'
                  '<meta property="og:image:height" content="%d" />\n'
                  '<meta property="og:image:alt" content="%s" />'
                  # the alt is lifted off the <img>, where it is already escaped, so it
                  # has to be unescaped before esc_attr runs or an apostrophe reaches a
                  # social card as the literal text &amp;#x27;. The title fallback is raw
                  # and must not be unescaped, hence the unescape inside the or.
                  % (here, _card[0], _card[2], _card[3],
                     esc_attr(html.unescape(_card[1]) or title))) if _card else "",
        ld=json.dumps(ld, indent=1, ensure_ascii=False),
        menu="\n\t\t\t".join(menu),
        attribution="\n".join(attribution),
        h1=html.escape(title),
        # Under the cap the byline reads as a sentence, with "and" before the last name.
        # Over it the list is abbreviated the way the publication pages abbreviate it, and
        # the page still carries every name: the paper's own author list is a section of it.
        byline=('<p class="byline">%s</p>' % html.escape(
            ", ".join(authors[:-1]) + (" and " if len(authors) > 1 else "") + authors[-1]
            if len(authors) <= BYLINE_TRIGGER
            else author_line(authors, trigger=BYLINE_TRIGGER))
            if authors else ""),
        toc=toc_html,
        body=body,
        footer=load_footer(),
    )


RE_QUOTED_TITLE = re.compile(r"[\u201c\"]([^\u201d\"]{10,300})[\u201d\"]")


PIPE_STYLE = False        # does this journal print "3.2 | Heading"? set per paper in main()


def heading_label(head):
    """A section heading as the paper prints it.

    The dialect writes "3.2 | Reducing bias" because Wiley sets its headings that way, with
    a rule between the number and the title. Most journals do not, and transcribers followed
    the dialect's example regardless, so the pipe leaked onto pages whose papers never print
    one. Whether to keep it is decided per paper by looking at the PDF, not by taste."""
    if PIPE_STYLE:
        return head.strip()
    return re.sub(r"\s*\|\s*", ". ", head).strip()


def prints_pipe_headings(project, meta):
    """True when the paper's own text layer sets numbered headings with a vertical rule."""
    import subprocess
    pdf = pdf_path(project, meta)
    if not pdf:
        return False
    # A missing poppler must not be answered with False. This decides how a paper's headings
    # are rendered, so without the tool the build silently produces DIFFERENT pages: the two
    # papers whose PDFs really do print pipe headings, activism and pcc, come out 12 and 22
    # bytes short. That is an environment-dependent build, and it read as page drift the
    # first time --check ran before poppler was installed. A PDF this tool cannot parse is a
    # real False; a tool that is not there is a broken environment and should say so.
    if not _poppler.is_poppler(_poppler.tool("pdftotext")):
        raise SystemExit(
            "poppler's pdftotext is not on PATH. build_paper_page needs it to decide how a "
            "paper sets its headings, and without it the pages it writes differ from the "
            "ones in the repository. Install poppler-utils, or set POPPLER_BIN.")
    def read():
        text = subprocess.run([_poppler.tool("pdftotext"), "-f", "1", "-l", "12", pdf, "-"],
                              capture_output=True, text=True, check=True,
                              encoding="utf-8", errors="replace").stdout or ""
        return len(re.findall(r"^\s*\d+(?:\.\d+)?\s*\|\s*[A-Z]", text, re.M)) >= 2
    # Reading the PDFs was 80% of `--all --check` (159 of 198 s, 6 Oct 2026); the answer
    # depends only on the PDF's bytes, so it is cached between local runs (_pdf_cache.py).
    # A failed reading raises out of read() and is not stored.
    from _pdf_cache import cached
    try:
        return cached("pipe", pdf, read, ("build_paper_page.py",))
    except Exception:          # this PDF cannot be read; that is a genuine False
        return False


def article_title(meta):
    """The title the article was published under, not the label this site files it by.

    papers.json's "title" is the site's own name for a literature -- "A Meta-Analysis of the
    Price Elasticity of Gasoline Demand" -- which is how the catalogue should list it and is
    not what the journal printed. Twenty-one of the fifty-five differ. Putting the site label
    in citation_title tells Google Scholar the paper has a title it does not have, so the
    published title is taken from the quoted title in the reference line.

    A document registered in documents.json is the exception: a supplement is cited by the
    article it belongs to, so its reference line quotes that article's title and not its
    own. There the registry's own title is the published one."""
    if meta.get("parent"):
        return meta.get("title") or meta.get("project", "")
    # An entry may cite one paper while serving an earlier, differently titled version of
    # it, on the owner's instruction. Taking the title out of that citation would put the
    # published paper's name above text that is not it, so such an entry names its own
    # title and says which is which in its version_note.
    if meta.get("served_title"):
        return meta["served_title"]
    m = RE_QUOTED_TITLE.search(meta.get("reference_line") or "")
    if m:
        return m.group(1).strip().rstrip(",.").strip()
    return meta.get("title") or meta.get("project", "")


def documents():
    """Documents this site republishes that are not one of the papers.

    A supplement is not a paper: it has no entry in papers.json, no place in the site's
    catalogue and no headline result, but it is a document worth reading in HTML. Keeping
    it in its own small registry means the paper list stays what it says it is."""
    path = os.path.join(ROOT, "tools", "documents.json")
    if not os.path.exists(path):
        return {}
    return {d["project"]: d for d in json.load(open(path, encoding="utf-8"))}


def paper_pdf(project, meta):
    """The paper's PDF, named relative to <project>/.

    A registered document lives beside the paper it belongs to rather than in a directory
    of its own -- maive/supplement.pdf, not maive_supplement/supplement.pdf -- so its path
    is given from the site root and pdf_path() is what resolves either kind."""
    doc = documents().get(project)
    if doc:
        return doc["pdf"]
    # A paper filed under another project's landing (papers.json "parent") has no folder of
    # its own, so its entry names the PDF from the site root, like a registered document.
    if meta.get("parent") and meta.get("pdf"):
        return meta["pdf"]
    for m in meta.get("menu_links") or []:
        href = (m.get("href") or "")
        if href.endswith(".pdf") and not href.startswith("http") and "appendix" not in href.lower():
            if os.path.exists(os.path.join(ROOT, project, href)):
                return href
    for cand in ("%s2.pdf" % project, "%s.pdf" % project):
        if os.path.exists(os.path.join(ROOT, project, cand)):
            return cand
    return None


def transcript_pdf_path(project, meta):
    """The PDF the transcript was made FROM, which is not always the one the page links.

    A page may serve the published article as its "Paper (PDF)" while its HTML follows the
    accepted manuscript -- contagion does, because twenty of its appendix tables exist only
    in the manuscript. Checking fidelity against the published PDF would then report a page
    that is faithful to its source as a page full of invented text, and the honest way to
    silence that is to name the real source, not to loosen the check.
    """
    rel = meta.get("transcript_pdf")
    if not rel:
        return pdf_path(project, meta)
    if project in documents() or meta.get("parent"):
        return os.path.join(ROOT, rel)
    return os.path.join(ROOT, project, rel)


def transcript_pdf_paths(project, meta):
    """Every document this page's text is drawn from.

    Usually one. But dst_slovakia follows the PUBLISHED article for its numbers and table
    numbering while keeping the MANUSCRIPT's citation style, and both PDFs are hosted on
    the page. Checked against either alone it looks unfaithful: against the manuscript the
    journal's corrections read as invented, against the published article the reference
    list does. A word is invented only if it appears in neither.
    """
    out, seen = [], set()
    for p in (transcript_pdf_path(project, meta), pdf_path(project, meta)):
        if p and os.path.isfile(p) and p not in seen:
            seen.add(p)
            out.append(p)
    return out


def pdf_path(project, meta):
    """Where that PDF actually is on disk.

    Papers keep theirs inside their own directory; documents registered in documents.json
    give a path from the site root, because a supplement sits next to its paper."""
    rel = paper_pdf(project, meta)
    if not rel:
        return None
    if project in documents() or meta.get("parent"):
        return os.path.join(ROOT, rel)
    return os.path.join(ROOT, project, rel)


# The two papers whose full text was written by hand before the toolchain existed, and does
# not live at the address the convention would put it. Declared once, here, because every
# tool that looks for a paper's page needs the same answer: tools/check_paper_pages.py had
# its own idea and so checked neither of them, which is how /maive/paper/ pointed at a
# deleted figure without anything noticing.
# maive left this table when its transcript was written: /maive/paper/ is now generated from
# tools/transcripts/maive.md like every other paper, so check_paper_pages.py compares it
# against maive.pdf instead of skipping it as hand-built. Its address does not change, which
# is why it keeps an entry -- the page lives at /maive/paper/, which the convention already
# gives it, so no slug override is needed.
HAND_BUILT = {"guidelines": "guidelines/guide", "reporting": "guidelines/reporting"}


# A 347-author consortium paper would otherwise print a page of names -- reproducibility's
# byline ran to 5,669 characters, a wall between the title and the abstract's first sentence.
# How many names to keep and when to start dropping any are separate questions. In a dense
# publication list, abbreviating at nine keeps the entry to a line. A paper's own byline is
# the paper's byline: the same threshold cut Zuzana Irsova from conventional_wisdom's ten
# authors and three names from the AI guidelines' thirteen, so there nothing is dropped until
# the list is longer than any group of collaborators writes -- and then it drops to the same
# eight names, because a consortium byline abbreviated is a consortium byline either way. A
# paper's reference_line abbreviates on its own account and need not stop at eight: the
# reproducibility citation names three and says "and 344 others".
AUTHOR_CAP = 8
BYLINE_TRIGGER = 30


def author_line(names, cap=AUTHOR_CAP, trigger=None):
    # One name over the cap is not worth a truncation notice: "and 1 others" is not English,
    # and printing the name is shorter than saying it was withheld.
    if len(names) <= (trigger if trigger is not None else cap + 1):
        return ", ".join(names)
    return ", ".join(names[:cap]) + ", and %d others" % (len(names) - cap)


def venue_line(venue, volume=None, issue=None, page=None, article_number=None):
    """"Journal 45(3), 135-155": where an article appeared, as a reference list writes it.

    The volume carries the issue in parentheses. Nature Communications and its kind number
    articles rather than pages and cite as "16, 8454", so an article number takes the page
    slot. Defined here because two pages print this and they must agree: /publications/ had
    it and /papers/ did not, which left the Nature reproduction reading as a journal and a
    year next to the words "accepted manuscript" -- published work that looked forthcoming.
    """
    out = venue or ""
    if volume:
        out += " %s" % volume
        if issue:
            out += "(%s)" % issue
    if page:
        out += ", %s" % page
    elif article_number:
        out += ", %s" % article_number
    return out


def page_href(project, meta):
    """Where this page lives on the site.

    A paper's full text sits at /<project>/paper/. A registered document gives its own
    slug, because a supplement belongs beside the paper it supplements rather than in a
    directory of its own."""
    return "/%s/" % (meta.get("slug") or HAND_BUILT.get(project)
                     or "%s/paper" % project).strip("/")


def page_dir(project, meta):
    return os.path.join(ROOT, page_href(project, meta).strip("/"))


def pdf_href(project, meta):
    rel = meta.get("_pdf") or paper_pdf(project, meta)
    if not rel:
        return None
    if project in documents() or meta.get("parent"):
        return "/%s" % rel
    return "/%s/%s" % (project, rel)


_DOI_INDEX = None


def doi_index():
    """Every paper this site carries in full, keyed by its own DOI.

    A registered document shares the DOI of the paper it belongs to -- the MAIVE supplement
    carries the MAIVE article's -- so the paper wins the key. The DOI identifies the article,
    and a reference citing it is citing the article, not the supplement."""
    global _DOI_INDEX
    if _DOI_INDEX is None:
        idx = {}
        papers = json.load(open(os.path.join(ROOT, "tools", "papers.json"), encoding="utf-8"))
        # documents first, papers second, so a paper overwrites a document on a shared DOI
        for meta in list(documents().values()) + papers:
            m = re.search(r"10\.\d{4,9}/\S+", meta.get("doi_or_publisher_url") or "")
            if m:
                key = m.group(0).rstrip("/").lower()
                idx[key] = meta["project"]
                # A versioned preprint DOI (PsyArXiv's "osf.io/qr8e2_v2") names one version
                # of the paper. Another paper citing an earlier version is still citing this
                # one, so the version-free stem is indexed too (Oct 2026: exercise moved to v2
                # while outliers cites v1).
                stem = _doi_stem(key)
                if stem != key and idx.get(stem, meta["project"]) != meta["project"]:
                    raise SystemExit(f"DOI stem {stem} claimed by two projects")
                idx.setdefault(stem, meta["project"])
        _DOI_INDEX = idx
    return _DOI_INDEX


def _doi_stem(doi):
    """An OSF preprint DOI without its version suffix: "10.31234/osf.io/qr8e2_v1" -> ".../qr8e2".
    Only OSF-hosted preprints (PsyArXiv, SocArXiv, OSF Preprints) version their DOIs this way;
    any other DOI is returned unchanged, so no unrelated identifiers can meet on a stem."""
    return re.sub(r"^(10\.312\d\d/osf\.io/[a-z0-9]+)_v\d+$", lambda m: m.group(1), doi)


def cites_on_site(rendered, project):
    """If a reference names another paper published here, link it to that paper.

    Exact DOI only (an OSF preprint DOI also matches across its versions). Matching references by title would be a guess dressed as a fact, and the
    edges this can prove are the ones worth drawing: 63 of them across the corpus."""
    for doi in re.findall(r'href="https://doi\.org/([^"]+)"', rendered):
        key = doi.rstrip("/").lower()
        target = doi_index().get(key) or doi_index().get(_doi_stem(key))
        if target and target != project:
            meta = dict(documents().get(target) or {})
            if not meta:
                for p in json.load(open(os.path.join(ROOT, "tools", "papers.json"),
                                        encoding="utf-8")):
                    if p["project"] == target:
                        meta = p
                        break
            if not meta:
                continue
            href = page_href(target, meta)
            if os.path.exists(os.path.join(ROOT, href.strip("/"), "index.html")):
                return (' <a class="on-site" href="%s">Full text on this site</a>' % href)
    return ""


RE_HYPHEN_SPLIT = re.compile(r'([A-Za-z]{2,})-</p>\n<p>([a-z]{2,})')


def rejoin_hyphens(page):
    """A word broken by a PDF page break arrives as two paragraphs, "under-" then
    "perform". Join them, and let the document decide the hyphen: if the closed form occurs
    elsewhere in this paper it was a line break ("underperform"), and if the hyphenated form
    occurs it was a compound ("fixed-effects"). Anything the paper does not settle is left
    exactly as transcribed."""
    text = re.sub(r"<[^>]+>", " ", page).lower()

    def decide(m):
        a, b = m.group(1), m.group(2)
        closed, hyphen = (a + b).lower(), (a + "-" + b).lower()
        n_closed = len(re.findall(r"\b%s" % re.escape(closed), text))
        n_hyphen = len(re.findall(r"\b%s" % re.escape(hyphen), text))
        if n_closed and not n_hyphen:
            return a + b
        if n_hyphen and not n_closed:
            return a + "-" + b
        return m.group(0)

    return RE_HYPHEN_SPLIT.sub(decide, page)


REF_NOTE_SLOT = "<!--reference-note-->"
REF_NOTE = ('<p class="ref-note">Some entries below were printed without a link. Where a '
            'Crossref record matches one and no other record plausibly could, its DOI is '
            'shown; ambiguous references are left as they were printed.</p>')

_REF_DOIS = None


def reference_dois():
    """DOIs matched to references that were printed without one.

    This lives in a side file and NOT in the transcripts, on purpose. A transcript is
    checked word by word against its PDF; writing a DOI into one would be writing text the
    paper does not contain, and the fidelity gate would be right to fail it. The link is a
    rendering of the reference, not part of it, so it is attached at render time."""
    global _REF_DOIS
    if _REF_DOIS is None:
        path = os.path.join(ROOT, "tools", "reference_dois.json")
        try:
            with open(path, encoding="utf-8") as fh:
                _REF_DOIS = json.load(fh).get("entries", {})
        except FileNotFoundError:
            _REF_DOIS = {}
    return _REF_DOIS


def reference_key(rendered):
    """The identity of a reference is its visible text, and nothing else.

    Keying on the text rather than on (paper, position) means the same reference cited by
    six papers is matched once, and that renumbering or re-transcribing a reference list
    drops the stale links instead of moving them onto the wrong entries."""
    # Tags are removed, not replaced by a space: the matcher keys on exactly this string,
    # and the two must derive it the same way or every key misses by a space.
    text = html.unescape(re.sub(r"<[^>]+>", "", rendered))
    return hashlib.sha1(" ".join(text.split()).encode("utf-8")).hexdigest()[:16]


OUR_LINK = re.compile(r'\s*<a class="(?:ref-doi|on-site)"[^>]*>.*?</a>', re.S)


def strip_our_links(fragment):
    """Remove the links this builder appends, so re-reading a built page sees the reference
    as it was printed. Everything that keys on a reference's text depends on this."""
    return OUR_LINK.sub("", fragment)


def matched_doi_link(rendered):
    """Attach the matched DOI, if this reference has one and prints no link of its own."""
    if "<a " in rendered:
        return ""
    hit = reference_dois().get(reference_key(rendered))
    if not hit:
        return ""
    # No rel="nofollow": the DOI links this site already prints in running text carry none,
    # and a citation is the one kind of outbound link that is meant to be followed.
    return (' <a class="ref-doi" href="https://doi.org/%s">%s</a>'
            % (html.escape(hit["doi"], quote=True), html.escape(hit["doi"])))


def attach_reference_links(path):
    """Attach matched DOIs to a page this builder did not render.

    Two pages here are written by hand rather than generated from a transcript, and their
    reference lists are as unlinked as any other -- 158 entries between them. Rewriting the
    list items in place gives them the same links on the same evidence. Our own links are
    stripped first, so a re-run replaces them rather than stacking a second copy."""
    src = open(path, encoding="utf-8").read()
    m = re.search(r'<(ol|ul) class="references[^"]*">(.*?)</\1>', src, re.S)
    if not m:
        return 0
    added = [0]

    def one(mo):
        open_tag, body = mo.group(1), strip_our_links(mo.group(2))
        link = matched_doi_link(body)
        added[0] += bool(link)
        return "%s%s%s</li>" % (open_tag, body, link)

    rewritten = re.sub(r"(<li[^>]*>)(.*?)</li>", one, m.group(2), flags=re.S)
    listing = m.group(0).replace(m.group(2), rewritten, 1)
    src = src[:m.start()] + listing + src[m.end():]
    # With its newline, or a re-run leaves a blank line behind and the page never settles.
    src = src.replace(REF_NOTE + "\n", "").replace(REF_NOTE, "")
    if added[0]:
        src = src.replace(listing, REF_NOTE + "\n" + listing, 1)
    open(path, "w", encoding="utf-8").write(src)
    return added[0]


def link_from_project_page(project):
    """Put a "Read it in full" link in the project page's menu, once.

    A page nobody can reach from the paper's own page is a page nobody reads, and doing
    this by hand fifty times is fifty chances to forget one."""
    path = os.path.join(ROOT, project, "index.html")
    if not os.path.exists(path):
        return False
    src = open(path, encoding="utf-8").read()
    href = "/%s/paper/" % project
    if href in src:
        return False
    m = re.search(r"(<div id=\"menu\">\s*<ul>\s*(?:<li[^>]*>.*?</li>\s*)?)", src, re.S)
    if not m:
        return False
    entry = '\n\t\t\t<li><a href="%s">Read it in full</a></li>\n\t\t\t' % href
    src = src[:m.end()].rstrip() + entry + src[m.end():].lstrip()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(src)
    return True


def main(argv):
    # --check builds every page in memory and compares it to the checked-in file, writing
    # nothing. Every other generated artifact on this site has such a mode and is gated on
    # it in CI; the full-text pages, which are the largest thing the site publishes, had
    # none, so a page that stopped following from its transcript would have reached
    # production unremarked. verify_seo.py does not cover this: it compares each page to
    # git HEAD to prove the SEO generator did not touch prose, and by construction cannot
    # see a page that was committed already stale.
    check = "--check" in argv
    argv = [a for a in argv if a != "--check"]

    stale = []
    papers = {p["project"]: p for p in json.load(open(os.path.join(ROOT, "tools", "papers.json"), encoding="utf-8"))}
    papers.update(documents())
    if not argv or argv[0] == "--all":
        projects = sorted(p[:-3] for p in os.listdir(TRANSCRIPTS)
                          if p.endswith(".md") and not p.endswith(".draft.md"))
    else:
        projects = argv
    # attach_reference_links() and link_from_project_page() below WRITE to pages. In check
    # mode neither may run, so the hand-built pass is skipped entirely and the per-project
    # link step is not reached.
    if (not argv or argv[0] == "--all") and not check:
        for project, rel in sorted(HAND_BUILT.items()):
            path = os.path.join(ROOT, rel, "index.html")
            if os.path.exists(path):
                print("%-22s %6d reference link(s) attached (hand-built page)"
                      % (project, attach_reference_links(path)))

    for project in projects:
        src_path = os.path.join(TRANSCRIPTS, "%s.md" % project)
        if not os.path.exists(src_path):
            raise SystemExit("no transcript at %s" % src_path)
        meta = dict(papers[project])
        meta["_pdf"] = paper_pdf(project, meta)
        globals()["PIPE_STYLE"] = prints_pipe_headings(project, meta)
        builder = Builder(project, meta)
        body = builder.build(open(src_path, encoding="utf-8").read())
        if builder.abstract:
            # papers.json's abstract is the site's summary of the literature; the page shows
            # the paper's own. The metadata should say what the page says.
            meta["abstract"] = " ".join(builder.abstract)
        page = build_page(project, meta, body, builder.toc)
        outdir = page_dir(project, meta)
        if check:
            path = os.path.join(outdir, "index.html")
            try:
                have = io.open(path, encoding="utf-8", newline="").read()
            except (IOError, OSError):
                stale.append((project, "no page at %s" % os.path.relpath(path, ROOT)))
                continue
            # The written file uses newline="\n"; read it the same way so a checkout with
            # CRLF in the working tree does not read as drift on every page.
            if have.replace("\r\n", "\n") != page:
                stale.append((project, "%d bytes on disk, %d from the transcript"
                              % (len(have), len(page))))
            continue
        os.makedirs(outdir, exist_ok=True)
        # This writes all 72 full-text pages, and it is the one writer that kept the
        # platform default. On Linux that is UTF-8 and LF; on Windows it is cp1252, which
        # cannot encode the maths these pages carry, and CRLF, which rewrites every line
        # of every page it touches. That is where the line-ending churn came from that
        # made git list unchanged pages as modified and put 91 false dates in the sitemap.
        with open(os.path.join(outdir, "index.html"), "w",
                  encoding="utf-8", newline="\n") as fh:
            fh.write(page)
        # A document hangs off the page of the paper it belongs to, which may be hand-built;
        # only a project page gets the link written into it here.
        linked = project not in documents() and link_from_project_page(project)
        print("%-22s %6d bytes  %2d sections  %s%s" % (
            project, len(page), len(builder.toc),
            "figures " if "<figure>" in page else "",
            "linked" if linked else ""))

    if check:
        if stale:
            print("%d full-text page(s) no longer follow from their transcript:" % len(stale))
            for project, why in stale:
                print("  %-22s %s" % (project, why))
            raise SystemExit(1)
        print("all %d full-text pages match a fresh build" % len(projects))


if __name__ == "__main__":
    main(sys.argv[1:])
