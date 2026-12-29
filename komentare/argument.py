"""Pages of genre "argument": one place for everything Tomáš Havránek says on one question.

The source is an ordinary Markdown item in src/. This module turns its body into a page that
works for a reader with one minute and for one with an hour: the thesis and key numbers, the
video's transcript folded away right under them, the main arguments with charts, what really speaks
against them, the objections people raise (one fold each, each with its own address), how his
view changed, and the sources. Nothing depends on JavaScript, and folded text is in the HTML,
so search engines, assistants and screen readers get all of it.

Beyond the Markdown build.py reads, a body may hold
  * a pipe table; a paragraph that is only bold text right above it becomes the caption;
  * a chart: ![what it shows, in words](<CHART_URL><name>.svg "Title. Zdroj: source") on its own line,
    drawn into the page from item-img/charts/ so that it follows the light and dark theme;
  * in the section {#namitky}: ### group headings and #### objections.
Front matter: `facts: "number | what it is || number | what it is"`.
"""
import html
import re
from pathlib import Path

CHARTS = Path(__file__).resolve().parent / "item-img" / "charts"
HEAD = re.compile(r"^(#{2,4})\s+(.*?)(?:\s*\{#([a-z0-9][a-z0-9-]*)\})?\s*$")
CHART_URL = "https://meta-analysis.cz/komentare/item-img/charts/"
IMG = re.compile(r'^!\[([^\]]+)\]\(' + re.escape(CHART_URL) + r'([a-z0-9-]+)\.svg "([^"]+)"\)$')

CSS = """<style>
  .arg-note { margin: 0.35rem 0 0; font-size: 0.85rem; color: var(--muted); }
  .prose > .arg { --wide: 46rem; max-width: none; }
  .arg > * { max-width: var(--measure); }
  .arg .teze { font-size: 1.22rem; line-height: 1.5; margin-bottom: 1.2em; }
  .arg .cisla { display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.9rem; max-width: var(--wide); list-style: none; padding: 0; margin: 0 0 1.6rem; }
  .arg .cisla li { margin: 0; padding: 0.95rem 1.05rem 1rem; background: var(--surface); border: 1px solid var(--rule); border-top: 3px solid var(--accent); border-radius: 4px; font-size: 0.95rem; line-height: 1.45; color: var(--muted); }
  .arg .cisla b { display: block; margin-bottom: 0.25rem; font-size: 1.75rem; line-height: 1.15; font-weight: 600; letter-spacing: -0.02em; color: var(--accent); font-variant-numeric: lining-nums; }
  .arg .obsah { max-width: var(--wide); margin: 0 0 1.6rem; padding: 0; list-style: none; display: flex; flex-wrap: wrap; gap: 0 1.3rem; font-size: 0.95rem; }
  .arg > nav { max-width: var(--wide); }
  .arg .obsah li { margin: 0; }
  .arg .obsah a { display: inline-block; padding: 0.4rem 0; }
  .arg h2 { font-size: 1.45rem; margin-top: 2.1em; padding-top: 0.9em; border-top: 1px solid var(--rule); scroll-margin-top: 0.5rem; }
  .arg h3 { scroll-margin-top: 0.8rem; }
  .arg details { border-bottom: 1px solid var(--rule); scroll-margin-top: 0.5rem; }
  .arg summary { min-height: 44px; padding: 0.7rem 0 0.7rem 1.3rem; text-indent: -1.15rem; font-weight: 600; line-height: 1.4; cursor: pointer; list-style-position: inside; }
  .arg summary::marker { color: var(--accent); }
  .arg details:target > summary { color: var(--accent); }
  .arg details > :not(summary) { margin-left: 1.3rem; }
  .arg details > p { margin-bottom: 0.8em; }
  .arg .prepis { border: 1px solid var(--rule); border-radius: 4px; background: var(--surface); padding: 0 1.05rem; margin: 0 0 1.4rem; }
  .arg .prepis[open] { padding-bottom: 0.5rem; }
  .arg .prepis > :not(summary) { margin-left: 0; }
  .arg .nam { border-top: 1px solid var(--rule); margin: 0.6rem 0 1.8rem; }
  .arg .kotva { font-size: 0.85rem; }
  .arg .kotva a { display: inline-block; min-height: 44px; padding: 0.6rem 0; color: var(--muted); }
  .arg .graf { max-width: var(--wide); margin: 1.5rem 0 1.9rem; padding: 1.1rem 1.15rem 0.9rem; background: var(--surface); border: 1px solid var(--rule); border-radius: 4px; }
  .arg .graf svg { display: block; width: 100%; height: auto; font-family: inherit; }
  .arg .graf figcaption { margin-bottom: 0.7rem; font-weight: 600; line-height: 1.4; }
  .arg .graf .zdroj { margin: 0.6rem 0 0; font-size: 0.83rem; line-height: 1.45; color: var(--muted); }
  .arg .graf .uzky { display: none; }
  .arg .tab { max-width: var(--wide); margin: 1.2rem 0 1.4rem; overflow-x: auto; }
  .arg table { width: 100%; border-collapse: collapse; font-size: 0.95rem; line-height: 1.35; font-variant-numeric: tabular-nums lining-nums; }
  .arg caption { text-align: left; font-weight: 600; padding-bottom: 0.5rem; }
  .arg th, .arg td { padding: 0.45rem 0.5rem; border-bottom: 1px solid var(--rule); text-align: right; vertical-align: top; }
  .arg th:first-child { text-align: left; padding-left: 0; font-weight: 600; }
  .arg thead th { font-size: 0.83rem; font-weight: 400; color: var(--muted); vertical-align: bottom; }
  .arg .zdroje { font-size: 0.93rem; line-height: 1.55; }
  @media (max-width: 40rem) {
    .arg .cisla { grid-template-columns: 1fr; gap: 0.6rem; }
    .arg .cisla li { display: grid; grid-template-columns: 7.2rem 1fr; gap: 0.7rem; align-items: center; border-top: 1px solid var(--rule); border-left: 3px solid var(--accent); padding: 0.7rem 0.8rem; }
    .arg .cisla b { margin: 0; font-size: 1.35rem; }
    .arg .graf { padding: 0.9rem 0.7rem 0.7rem; }
    .arg .graf .siroky { display: none; }
    .arg .graf .uzky { display: block; }
    .arg table { font-size: 0.82rem; }
    .arg th, .arg td { padding: 0.4rem 0.22rem; }
    .arg thead th { font-size: 0.7rem; }
  }
  @media print { .arg details > * { display: block; } }
</style>
"""
# Without JavaScript everything works; the script only opens the fold a link points to.
JS = """<script>
(function(){function o(){var e=location.hash&&document.getElementById(decodeURIComponent(location.hash.slice(1)));
if(e&&e.tagName==="DETAILS"){e.open=true;e.scrollIntoView();}}
addEventListener("hashchange",o);o();})();
</script>"""


def nbsp(h):
    """Non-breaking spaces in Czech text outside the tags: after one-letter words, inside numbers
    and between a number and its unit."""
    def fix(t):
        t = re.sub(r"(?<![\w&])([ksvzouaiKSVZOUAI]) (?=\S)", "\\1\u00a0", t)
        t = re.sub(r"(\d) (?=\d{3}(?!\d))", "\\1\u00a0", t)
        t = re.sub(r"(\d) (?=(?:%|°|tisíc|milion|miliard|bilion|tun|eur|dolar|korun|hektar|let\b|Kč|bod))", "\\1\u00a0", t)
        return re.sub(r"(§|\bs\.|\btab\.) (?=\d)", "\\1\u00a0", t)
    return "".join(x if x.startswith("<") else fix(x) for x in re.split(r"(<[^>]+>)", h))


def plain(md):
    t = re.sub(r"!?\[((?:[^\[\]]|\[[^\]]*\])+)\]\((?:[^()\s]|\([^()\s]*\))+(?: \"[^\"]*\")?\)", r"\1", md)
    return re.sub(r"\*\*|(?<!\w)\*(?=\S)|(?<=\S)\*(?!\w)", "", t).strip()


def table(rows, caption, inline):
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    if len(cells) < 3 or not all(re.fullmatch(r":?-{2,}:?", c) for c in cells[1]) or len({len(c) for c in cells}) != 1:
        raise SystemExit("argument: a table needs a header, a |---| line and rows of one length: " + rows[0])
    head = "".join(f'<th scope="col">{inline(c)}</th>' for c in cells[0]) if any(cells[0]) else ""
    body = "\n".join(f'<tr><th scope="row">{inline(c[0])}</th>' + "".join(f"<td>{inline(x)}</td>" for x in c[1:]) + "</tr>"
                     for c in cells[2:])
    return ('<div class="tab"><table>' + (f"<caption>{inline(caption)}</caption>" if caption else "")
            + (f"\n<thead><tr>{head}</tr></thead>" if head else "") + f"\n<tbody>\n{body}\n</tbody></table></div>")


def chart(alt, name, title):
    """The chart in two drawings, wide and narrow (<name>-uzky.svg), so its text stays readable on
    a phone. The words of `alt` are what a screen reader and a crawler get."""
    f, g = CHARTS / f"{name}.svg", CHARTS / f"{name}-uzky.svg"
    if not (f.exists() and g.exists()):
        raise SystemExit(f"argument: chart {name}.svg or {name}-uzky.svg is missing in item-img/charts/")
    head, _, src = title.partition(" Zdroj: ")
    head = head.rstrip(".") if head.count(".") == 1 else head
    label = html.escape(alt, quote=True)
    svg = [re.sub(r"<svg ", f'<svg class="{c}" role="img" aria-label="{label}" ', p.read_text(encoding="utf-8").strip(), count=1)
           for c, p in (("siroky", f), ("uzky", g))]
    return (f'<figure class="graf"><figcaption>{html.escape(head, quote=False)}</figcaption>\n{svg[0]}\n{svg[1]}'
            + (f'\n<p class="zdroj">Zdroj: {html.escape(src, quote=False)}</p>' if src else "") + "</figure>")


def blocks(lines, md_to_html, inline):
    """Markdown lines to HTML, with the tables and charts build.py does not read."""
    out, buf, i = [], [], 0

    def flush():
        if "\n".join(buf).strip():
            h = md_to_html("\n".join(buf))
            out.append(re.sub(r'<h([34]) id="[^"]*">', r"<h\1>", h))
        buf.clear()
    while i < len(lines):
        m = IMG.match(lines[i].strip())
        if m:
            flush()
            out.append(chart(*m.groups()))
        elif lines[i].lstrip().startswith("|"):
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                j += 1
            k = len(buf) - 1
            while k >= 0 and not buf[k].strip():
                k -= 1
            cap = re.fullmatch(r"\*\*([^*]+)\*\*", buf[k].strip()) if k >= 0 else None
            if cap:
                del buf[k:]
            flush()
            out.append(table(lines[i:j], cap and cap.group(1), inline))
            i = j
            continue
        else:
            buf.append(lines[i])
        i += 1
    flush()
    return "\n".join(out)


def sections(body):
    """[(title, id, lines)], the part before the first ## with no title."""
    out = [("", "", [])]
    for line in body.replace("\r\n", "\n").split("\n"):
        m = HEAD.match(line)
        if m and len(m.group(1)) == 2:
            if not m.group(3):
                raise SystemExit("argument: a ## heading needs its {#id}: " + line)
            out.append((m.group(2), m.group(3), []))
        else:
            out[-1][2].append(line)
    return out


def objections(lines):
    """[(group, question, id, answer lines)] of the section {#namitky}, and its lead lines."""
    lead, out, group = [], [], ""
    for line in lines:
        m = HEAD.match(line)
        if m and len(m.group(1)) == 3:
            group = m.group(2)
        elif m:
            if not m.group(3):
                raise SystemExit("argument: an objection needs its {#id}: " + line)
            out.append((group, m.group(2), m.group(3), []))
        elif out:
            out[-1][3].append(line)
        else:
            lead.append(line)
    return lead, out


def render(a, md_to_html, inline):
    """(html, FAQPage questions) of an item's body."""
    esc = lambda t: html.escape(t, quote=False)                              # noqa: E731
    secs, faq, main = sections(a["body"]), [], []
    lead = blocks(secs[0][2], md_to_html, inline)
    lead = lead.replace("<p>", '<p class="teze">', 1)
    facts = [tuple(x.strip() for x in f.split("|")) for f in a.get("facts", "").split("||") if f.strip()]
    if facts:
        lead += '\n<ul class="cisla">' + "".join(f"<li><b>{inline(n)}</b> <span>{inline(t)}</span></li>" for n, t in facts) + "</ul>"
    folded = ""
    toc = []
    for title, sid, lines in secs[1:]:
        if sid == "prepis":
            folded = (f'<details class="prepis" id="prepis"><summary>{inline(title)}</summary>\n'
                      f"{blocks(lines, md_to_html, inline)}\n</details>")
            continue
        n = ""
        if sid == "namitky":
            intro, obs = objections(lines)
            n = f" ({len(obs)})"
            h, last, first = [blocks(intro, md_to_html, inline)], None, True
            for group, q, oid, ans in obs:
                if group != last:
                    h.append(("" if last is None else "</div>\n") + (f"<h3>{inline(group)}</h3>\n" if group else "") + '<div class="nam">')
                    last = group
                h.append(f'<details id="{oid}"{" open" if first else ""}>\n<summary>{inline(q)}</summary>\n'
                         f'{blocks(ans, md_to_html, inline)}\n<p class="kotva"><a href="#{oid}">Odkaz na tuto otázku</a></p>\n</details>')
                first = False
                faq.append({"@type": "Question", "name": plain(q).strip("„“"), "url": f"#{oid}",
                            "acceptedAnswer": {"@type": "Answer", "text": plain("\n".join(ans))}})
            inner = "\n".join(h) + "\n</div>"
        else:
            inner = blocks(lines, md_to_html, inline)
            if sid == "zdroje":
                inner = f'<div class="zdroje">{inner}</div>'
        toc.append(f'<li><a href="#{sid}">{inline(title)}{n}</a></li>')
        main.append(f'<h2 id="{sid}">{inline(title)}</h2>\n{inner}')
    nav = '<nav aria-label="Obsah stránky"><ul class="obsah">' + "".join(toc) + "</ul></nav>"
    page = "\n\n".join(x for x in (lead, folded, nav, *main) if x)
    ids = re.findall(r'<(?:h2|details)[^>]* id="([^"]+)"', page)
    if len(ids) != len(set(ids)):
        raise SystemExit(f'{a["file"]}: two sections or objections share an id')
    return f'<div class="arg">{nbsp(page)}</div>\n{JS}', faq


def feed_html(a, md_to_html, inline):
    """The body for the RSS feed: plain headings, tables and the charts in words."""
    lines = [re.sub(r"\s*\{#[a-z0-9-]+\}\s*$", "", x) if x.startswith("#") else x for x in a["body"].split("\n")]
    lines = [f"*Graf: {m[3].partition(' Zdroj: ')[0]}* {m[1]}" if (m := IMG.match(x.strip())) else x for x in lines]
    return blocks(lines, md_to_html, inline)
