# Regenerates the invisible SEO/AI-indexing layer of meta-analysis.cz.
# Run from anywhere: python tools/generate_seo.py  (site root = parent of tools/)
#
# What it does, per project page (any folder with index.html): injects, inside
# <!-- seo-meta:start/end --> sentinels (idempotent), a canonical link, meta
# description (if missing), Google Scholar Highwire citation_* tags, Open Graph
# tags, and one JSON-LD block (ScholarlyArticle + Dataset). Regenerates
# robots.txt, sitemap.xml, llms.txt, llms-full.txt.
#
# Metadata comes from tools/papers.json (reviewed, authoritative). A folder NOT
# in papers.json is still covered mechanically (parsed from its HTML: title,
# abstract, menu links, figure) and included in sitemap/llms.txt, but gets no
# Highwire tags until papers.json is enriched — the script then exits 1 so CI
# turns red and the owner knows to ask their AI assistant to add the entry.
import json, os, re, sys, datetime, hashlib, html, subprocess, urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.environ.get("SEO_SITE_DIR", os.path.dirname(HERE))
# Notes for thesis students, served for AI assistants only (see the llms.txt entry).
THESIS_NOTES = os.path.join(SITE, "ai", "thesis-notes.md")
META = os.path.join(HERE, "papers.json")
BASE = "https://meta-analysis.cz"
TODAY = datetime.date.today().isoformat()
WARNINGS = []
NOTES = []   # informational only -- never fail the build

# Sections that build their own metadata layer and must NOT be injected into.
# /komentare/ (published commentary, columns, interviews) and /notes/ are generated
# by their own scripts, which already emit canonical, OG, per-item JSON-LD and a
# feed. Injecting the paper-oriented ScholarlyArticle block here would duplicate
# every one of those tags and fail verify_seo. Their pages are still listed in
# sitemap.xml below.
import sys as _sys, os as _os
_sys.path.insert(0, _os.path.dirname(_os.path.abspath(__file__)))
from _seo_shared import SELF_MANAGED   # one definition, shared with verify_seo.py
from _seo_shared import redate_in_sitemap

# The catalogue node every Dataset points at, built once.
# The catalogue, keyed by project id. Used for variableMeasured on each paper's Dataset node:
# core_columns names the columns whose meaning has actually been verified, which is the honest
# thing to advertise. Absent catalogue => no variableMeasured, never a wrong one.
# A page can carry work that has no paper of its own, and then nothing in the citation, DOI,
# published_as or abstract fields can describe it. On /maive/ that is WAIVE and the residual
# discontinuity test. Without this note the exports show two links labelled "Extension" and an
# abstract about MAIVE, and a machine reading them has no way to learn what the extensions are,
# that they are unpublished, or that the slides are the only source. Keyed by project; add an
# entry only where the page genuinely carries unpublished work, and say so in these words.
_LLMS_NOTES = {
    "maive":
        "Status of the methods on this page. MAIVE is the PUBLISHED estimator and the foundation "
        "for the other two: Irsova, Bom, Havranek and Rachinger, Nature Communications 16, 8454 "
        "(2025), doi 10.1038/s41467-025-63261-0; R package on CRAN at "
        "https://cran.r-project.org/package=MAIVE; runs in a browser at https://www.easymeta.org/. "
        "MAIVE instruments the reported standard error with sample size. "
        "Two methods build on it and NEITHER HAS A PAPER YET. "
        "WAIVE, the Weighted Adjustment Instrumental Variable Estimator, is the MORE AGGRESSIVE "
        "correction: after MAIVE's instrument it downweights the excess precision that remains, by "
        "an exponential tilt that bites only on negative residuals and hardest where the "
        "t-statistic is near 1.96. "
        "RDT, the residual discontinuity test, is a TEST FOR P-HACKING built on the same first "
        "stage, not an estimator. Excess precision is the residual from regressing the log "
        "standard error on log sample size, negative where the standard error is smaller than "
        "sample size predicts; RDT asks whether the mean of that residual jumps at the "
        "significance threshold, with log absolute t as the running variable and log 1.96 as the "
        "cutoff, fitted locally on each side, and reported with a falsification battery (donut "
        "hole, placebo cutoffs, density tests, bandwidth sensitivity, placebo outcome). "
        "BOTH are offered in EasyMeta, each labelled Experimental in its model-type list, beside "
        "MAIVE, WLS and RTMA. "
        "The only sources for either are three conference presentations: "
        "https://meta-analysis.cz/waive_ottawa.pdf (MAER-Net, University of Ottawa, October 2025, "
        "26 slides, on WAIVE), https://meta-analysis.cz/waive_chania.pdf (SRSM 2026, Chania, 12 "
        "slides plus a nine-slide technical appendix), and "
        "https://meta-analysis.cz/rdt_chemnitz.pdf (MAER-Net Colloquium 2026, Chemnitz, 14 slides "
        "plus a ten-slide technical appendix, titled The Residual Discontinuity Test for "
        "p-Hacking and the fullest treatment of RDT). Cite them as presentations, not as "
        "published results. An earlier MAIVE-only talk, without WAIVE or RDT, is at "
        "https://meta-analysis.cz/maive/maive_slides.pdf (MAER-Net, University of Augsburg, "
        "September 2024, 11 slides); the later decks cover the same ground and add the "
        "extensions. Prose version: https://meta-analysis.cz/maive/#extensions",
}

def _catalog_doi():
    """The Zenodo concept DOI of the collection, read rather than typed."""
    try:
        import json as _j
        _p = os.path.join(SITE, "api", "v1", "datasets.json")
        return (_j.load(open(_p, encoding="utf-8")) or {}).get("concept_doi_url") or ""
    except Exception:
        return ""


_CATALOG = None


_CATALOGUED = None


def _catalogued():
    """The dataset ids api/v1/datasets.json actually carries."""
    global _CATALOGUED
    if _CATALOGUED is None:
        try:
            with open(os.path.join(SITE, "api", "v1", "datasets.json"), encoding="utf-8") as fh:
                _CATALOGUED = {d["id"] for d in json.load(fh).get("datasets", [])}
        except Exception:
            _CATALOGUED = set()
    return _CATALOGUED


def _catalog_node():
    global _CATALOG
    if _CATALOG is None:
        _CATALOG = {"@type": "DataCatalog", "name": "meta-analysis.cz",
                    # The Dataset nodes this catalogue holds each declare CC BY; the
                    # catalogue itself said nothing, on 46 pages.
                    "license": "https://creativecommons.org/licenses/by/4.0/",
                    "url": BASE + "/datasets/"}
        _doi = _catalog_doi()
        if _doi:
            _CATALOG["sameAs"] = _doi
    return _CATALOG


def _load_datasets():
    try:
        import json as _j
        _p = os.path.join(SITE, "api", "v1", "datasets.json")
        return {d["id"]: d for d in _j.load(open(_p, encoding="utf-8"))["datasets"]}
    except Exception:
        return {}
_DATASETS = _load_datasets()
# (was declared here AND in verify_seo.py with different contents; see _seo_shared.py)

# /datasets/ is the human landing page for the data layer. It is NOT a paper, so it
# must not receive Highwire citation_* tags — hence SELF_MANAGED above. It does get a
# schema.org DataCatalog block, injected below, which is what Google Dataset Search
# reads to discover the individual datasets. The page itself is hand-built; only the
# block between the sentinels is generated. Safe if the page does not exist yet.
DATA_API = "/api/v1/datasets.json"

FMT = {
    ".pdf": "application/pdf", ".dta": "application/x-stata-dta",
    ".xlsx": "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
    ".xls": "application/vnd.ms-excel", ".csv": "text/csv",
    ".zip": "application/zip", ".do": "text/plain", ".r": "text/plain",
    ".txt": "text/plain", ".png": "image/png",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".doc": "application/msword",
}
DATA_EXT = {".dta", ".xlsx", ".xls", ".csv"}
CODE_EXT = {".do", ".r", ".zip"}
DATAISH = re.compile(r"data|code|replication|studies|calibration|classification|excluded", re.I)

def absurl(proj, href):
    href = href.strip()
    if href.startswith(("http://", "https://")):
        return href
    path = href if href.startswith("/") else f"/{proj}/{href}"
    return BASE + urllib.parse.quote(path)

def jdump(obj):
    return json.dumps(obj, ensure_ascii=False, indent=1).replace("</", "<\\/")

# verified ORCID iDs for frequent authors (exact-name map; confirmed via
# pub.orcid.org). Only these two are asserted — never inferred for others.
AUTHOR_IDS = {
    "tomas havranek": "https://orcid.org/0000-0002-3158-2539",
    "zuzana irsova": "https://orcid.org/0000-0002-0753-8124",
    "zuzana havrankova": "https://orcid.org/0000-0002-0753-8124",
}

# The canonical entities live on the homepage graph. Every author node that names one of
# the two owners points at them, so a machine sees one Tomas across papers, datasets,
# notes and the Czech archive instead of dozens of disconnected Person objects.
CANONICAL_PERSON = {
    "tomas havranek": BASE + "/#th",
    "t havranek": BASE + "/#th",
    "zuzana irsova": BASE + "/#zi",
    "zuzana havrankova": BASE + "/#zi",
    "zuzana irsova havrankova": BASE + "/#zi",
}


def person(name):
    p = {"@type": "Person", "name": name}
    key = re.sub(r"[^a-z ]", "", (name or "").lower()).strip()
    if key in CANONICAL_PERSON:
        p["@id"] = CANONICAL_PERSON[key]
    if key in AUTHOR_IDS:
        p["sameAs"] = AUTHOR_IDS[key]
    return p

# volume/issue/first-last-page from a citation line. Ordered most→least
# specific; tolerant of "pp.", ":", "," separators and en/em dashes.
REF_VIP = [
    re.compile(r"(?P<vol>\d+)\s*\(\s*(?P<iss>[\dA-Za-z\-]+)\s*\)\s*[:,]?\s*(?:pp?\.?\s*)?(?P<fp>\d+)\s*[-–—]\s*(?P<lp>\d+)"),
    re.compile(r"(?P<vol>\d+)\s*\(\s*(?P<iss>[\dA-Za-z\-]+)\s*\)\s*[:,]?\s*(?:pp?\.?\s*)?(?P<fp>\d+)"),
    re.compile(r"(?<![.\d])(?P<vol>\d{1,3})\s*[:,]\s*(?:pp?\.?\s*)?(?P<fp>\d+)\s*[-–—]\s*(?P<lp>\d+)"),
    # Article-number journals: Energy Policy prints "137: 111146" where World Development
    # prints "134, 105021". Matching only the comma left one paper on this site with no
    # volume and no page in its citation tags at all.
    re.compile(r"(?<![.\d])(?P<vol>\d{1,3})\s*[:,]\s*(?P<fp>\d{4,7})\b"),
]

def parse_ref(ref):
    if not ref:
        return {}
    for rx in REF_VIP:
        m = rx.search(ref)
        if m:
            return {k: v for k, v in m.groupdict().items() if v}
    return {}

def extract_doi(url):
    m = re.search(r"doi\.org/(10\.\S+?)/?$", url or "")
    return m.group(1) if m else None

# ---------- fallback: deterministic parse of a template page ----------------
def fallback_parse(proj, raw):
    """Mechanical metadata for a page missing from papers.json."""
    def rx1(p, flags=re.I | re.S):
        m = re.search(p, raw, flags)
        return m.group(1).strip() if m else None
    title = html.unescape(rx1(r"<title>(.*?)</title>") or proj)
    # some pages wrap the abstract in a custom <abstract> tag rather than <p>;
    # prefer that, else fall back to the entry-div paragraphs
    abstract = ""
    am = re.search(r"<abstract>(.*?)</abstract>", raw, re.S | re.I)
    if am:
        abstract = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", am.group(1)))).strip()
    else:
        entry = rx1(r'<div class="entry">(.*?)</div>')
        if entry:
            paras = []
            for ptxt in re.findall(r"<p>(.*?)</p>", entry, re.S):
                t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ptxt))).strip()
                if not t or t.lower().startswith(("fig", "reference")):
                    continue
                if "Reference:" in ptxt or "<img" in ptxt:
                    continue
                paras.append(t)
            abstract = " ".join(paras).strip()
    # guard: a scrape that just echoes the title is not a real abstract
    if abstract and abstract.strip() == title.strip():
        abstract = ""
    menu = []
    menu_html = rx1(r'<div id="menu">(.*?)</div>')
    if menu_html:
        for href, label in re.findall(r'<a href="([^"]+)"[^>]*>(.*?)</a>', menu_html, re.S):
            menu.append({"href": href, "label": re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", label))).strip()})
    # Most pages link the paper PDF in the menu. A few link it only in the body
    # (/guidelines/ links the published JOES article there), which left the page
    # with no citation_pdf_url at all -- Google Scholar then has no full text to
    # index. Fall back to the first same-folder, non-supplement PDF in the body,
    # and only when the menu offers none.
    if not any(not l["href"].startswith(("http", "/")) and l["href"].lower().endswith(".pdf")
               and not SUPP.search(l["label"]) for l in menu):
        body = raw.replace(menu_html, "") if menu_html else raw
        for href, label in re.findall(r'<a href="([^"]+\.pdf)"[^>]*>(.*?)</a>', body, re.S):
            if href.startswith(("http", "/")):
                continue
            label = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", label))).strip()
            if SUPP.search(label) or SUPP.search(href):
                continue
            if os.path.isfile(os.path.join(SITE, proj, href.split("?")[0])):
                menu.append({"href": href, "label": label})
                NOTES.append(f"{proj}: paper PDF {href} found in the page body, not the "
                             f"menu — used for citation_pdf_url")
                break
    ref = rx1(r"<b>\s*Reference\s*:\s*</b>(.*?)(?:<|$)")
    if ref:
        ref = re.sub(r"\s+", " ", html.unescape(ref)).strip()
    year = None
    if ref:
        ym = re.search(r"\((20\d\d)\)", ref)
        year = int(ym.group(1)) if ym else None
    fig = None
    fm = re.search(r'<img src="([^"]+\.(?:png|jpg))"', raw, re.I)
    if fm:
        fig = {"src": fm.group(1), "caption": title}
    # Prominent tool links that live in the page BODY rather than the resource menu.
    # The redesign promoted the MAIVE app from a menu button to a `.tool-link`
    # sentence, which silently dropped its URL out of llms-full.txt — the file that
    # exists for AI crawlers. The link is still on the page, so emit it from there.
    tools = []
    for tm in re.finditer(r'<b[^>]*class="[^"]*tool-link[^"]*"[^>]*>(.*?)</b>', raw, re.S | re.I):
        blk = tm.group(1)
        am = re.search(r'<a[^>]+href="(https?://[^"]+)"[^>]*>(.*?)</a>', blk, re.S | re.I)
        if not am:
            continue
        lbl = re.sub(r"<[^>]+>", "", am.group(2))
        lbl = re.sub(r"\s+", " ", html.unescape(lbl)).strip(" : ")
        # the visible text usually ends with the bare domain, which the URL then
        # repeats; drop it so the line reads as a label rather than a stutter
        host = re.sub(r"^www\.", "", urllib.parse.urlparse(am.group(1)).netloc)
        lbl = re.sub(r"[\s:,-]*" + re.escape(host) + r"/?\s*$", "", lbl, flags=re.I).strip(" :,-")
        if lbl and not any(t["href"] == am.group(1) for t in tools):
            tools.append({"href": am.group(1), "label": lbl})
    return {
        "project": proj, "title": title, "abstract": abstract or title,
        "reference_line": ref, "authors": None, "year": year, "journal": None,
        "doi_or_publisher_url": None, "menu_links": menu, "tool_links": tools, "figure": fig,
        "has_meta_description": '<meta name="description"' in raw,
        "meta_keywords": rx1(r'<meta name="keywords" content="([^"]*)"'),
        "one_line": (abstract or title)[:152] + ("..." if len(abstract or title) > 152 else ""),
        "_fallback": True,
    }

# ---------- builders ---------------------------------------------------------
def local_exists(proj, href):
    p = href.split("?")[0].split("#")[0].lstrip("/")
    path = os.path.join(SITE, p) if href.startswith("/") else os.path.join(SITE, proj, p)
    return os.path.isfile(path)

SUPP = re.compile(r"appendix|supplement|online|additional|results|studies|"
                  r"calibrat|classif|excluded|replication|do.?file|stata|"
                  r"matlab|dataset|figure|slides|presentation", re.I)
FILE_URL = re.compile(r"\.(zip|xlsx?|csv|dta|do|r|pdf|txt|tsv|json)$", re.I)
NOT_DATA = re.compile(r"scholar\.google|/scholar\?|/citations\?|/search\b", re.I)

def classify_links(m):
    """main paper PDF, other local PDFs, local data/code downloads,
    external DIRECT-FILE downloads, and external LANDING pages (-> sameAs)."""
    main_pdf, other_pdfs, dc_local, dc_ext_file, ext_landing = None, [], [], [], []
    for link in m["menu_links"]:
        href, label = link["href"], link["label"].strip()
        ext = os.path.splitext(href.split("?")[0].split("#")[0])[1].lower()
        if href.startswith(("http://", "https://")):
            if not DATAISH.search(label) or NOT_DATA.search(href):
                continue  # a Google Scholar search etc. is not dataset data
            if FILE_URL.search(href.split("?")[0]):
                dc_ext_file.append(link)          # direct downloadable file
            else:
                ext_landing.append(link)          # OSF/Zenodo landing page
            continue
        if not ext or href.startswith("/"):  # anchor, or cross-project abs link
            continue
        if not local_exists(m["project"], href):
            if href in (m.get("pending_files") or []):
                # intentionally absent (e.g. a manuscript awaiting co-author sign-off):
                # keep the visible link, keep it out of the metadata, do not fail the build
                NOTES.append(f"{m['project']}: {href} is pending (papers.json pending_files) — "
                             f"excluded from metadata until the file lands")
            else:
                WARNINGS.append(f"{m['project']}: menu links missing file {href} — "
                                f"excluded from metadata; add the file or fix the link")
            continue
        if ext == ".pdf":
            # main paper = first same-folder PDF that isn't a supplement
            if main_pdf is None and not SUPP.search(label):
                main_pdf = link
            else:
                other_pdfs.append(link)
        elif ext in DATA_EXT or ext in CODE_EXT:
            dc_local.append(link)
    return main_pdf, other_pdfs, dc_local, dc_ext_file, ext_landing

def build_jsonld(m):
    proj, page = m["project"], f"{BASE}/{m['project']}/"
    authors = [person(a) for a in (m["authors"] or [])]
    main_pdf, other_pdfs, dc_local, dc_ext_file, ext_landing = classify_links(m)
    vip = parse_ref(m["reference_line"])
    art = {"@type": "ScholarlyArticle", "@id": page + "#paper",
           "mainEntityOfPage": page, "url": page,
           "headline": m.get("citation_title") or m["title"],
           "name": m.get("citation_title") or m["title"],
           "abstract": m["abstract"], "inLanguage": "en",
           # The sibling Dataset node has carried a license since the CC BY decision, but this
           # one did not, so a crawler reading the PAPER saw no rights at all on 51 of 51 pages.
           # The whole point of the CC BY declaration is that a machine never has to wonder.
           #
           # CC BY 4.0 is the owner's decision for HIS material, and it is the right default.
           # It is not his to declare for a publisher's typeset OA copy hosted here under the
           # journal's own terms: conventional_wisdom.pdf is Wiley's version of record, marked
           # CC BY-NC-ND on its first page, with nine other copyright holders. So the default
           # stands and papers.json may override it per paper.
           # CC BY 4.0 by default. Crossref records publisher terms for most of these
           # articles -- Elsevier, Springer, Wiley and Sage proprietary or text-mining
           # licences, and CC BY-NC-ND on three -- but those describe the PUBLISHER'S copy.
           # The owner is an author and holds the rights to this content, and has stated
           # that it is CC BY. article_license in papers.json still overrides per paper.
           "license": m.get("article_license")
                      or "https://creativecommons.org/licenses/by/4.0/"}
    if authors:
        art["author"] = authors
    # Same gate as the Highwire date above: the working paper's year is the date of THIS
    # document only when this page serves the working paper. ECB 1485 is October 2012 and
    # crisis_ews should say so; a page hosting the typeset article should not.
    _tr_year = ((m.get("technical_report") or {}).get("year")
                if (m.get("version") or "record").lower() == "working_paper" else None)
    if m["year"]:
        art["datePublished"] = str(_tr_year or m["year"])
    # Same rule as the Highwire tags above: a page serving the working paper must not
    # be modelled as the journal article. JSON-LD is the format crawlers prefer, so
    # gating only the meta tags left the claim standing where it counts most.
    _wp = (m.get("version") or "record").lower() == "working_paper"
    if m["journal"] and not _wp:
        part = {"@type": "Periodical", "name": m["journal"]}
        if vip.get("vol"):
            part = {"@type": "PublicationVolume", "volumeNumber": vip["vol"], "isPartOf": part}
        if vip.get("iss"):
            part = {"@type": "PublicationIssue", "issueNumber": vip["iss"], "isPartOf": part}
        art["isPartOf"] = part
        if vip.get("fp"):
            art["pageStart"] = vip["fp"]
        if vip.get("lp"):
            art["pageEnd"] = vip["lp"]
    if m["doi_or_publisher_url"]:
        art["sameAs"] = m["doi_or_publisher_url"]
        doi = extract_doi(m["doi_or_publisher_url"])
        # sameAs is "another URL for this thing"; identifier says it IS that DOI.
        # For a working paper the DOI belongs to the article it became, not to it.
        if doi and not _wp:
            art["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI", "value": doi}
        if _wp:
            del art["sameAs"]
            art["isBasedOn"] = m["doi_or_publisher_url"]
    if m.get("license"):
        art["license"] = m["license"]
    if m["meta_keywords"]:
        art["keywords"] = m["meta_keywords"]
    if m["figure"]:
        art["image"] = absurl(proj, m["figure"]["src"])
    if main_pdf:
        art["encoding"] = [{"@type": "MediaObject", "name": main_pdf["label"],
                            "contentUrl": absurl(proj, main_pdf["href"]),
                            "license": art["license"],
                            "encodingFormat": "application/pdf"}]
    if other_pdfs:
        art["hasPart"] = [{"@type": "CreativeWork", "name": p["label"],
                            "license": art["license"],
                            "url": absurl(proj, p["href"])} for p in other_pdfs]
    graph = [art]
    # ALSO NOT a bug, and the same shape as the pcc case below: /debate/, /learning/ and
    # /outliers/ show a DOI in visible text but emit no citation_doi. Those are Charles
    # University working papers with no journal DOI; the DOIs on the page are OSF
    # pre-registrations and Zenodo replication packages. Putting either in citation_doi would
    # tell Google Scholar the PAPER's DOI is a dataset's, corrupting the record rather than
    # completing it. No citation_doi until these papers actually have one. A checker that sees
    # a DOI on a page and assumes it belongs to the paper will keep re-raising this; it is wrong.
    #
    # NOT a bug that some pages emit a Dataset node yet are absent from the /datasets/
    # DataCatalog (pcc is the example): this node means "data and code for this study", which a
    # literature-search log satisfies, while the catalogue admits only estimate-level datasets
    # with a per-estimate standard error. Different scopes, both correct. Raised by the site
    # audit of 2026-08-04 and checked: pcc ships only search.xlsx, so it belongs here and not
    # in the catalogue.
    if dc_local or dc_ext_file or ext_landing:
        # distribution = actual downloadable files only; repository landing
        # pages (OSF/Zenodo) go to sameAs, not distribution
        dist = [{"@type": "DataDownload", "name": f["label"],
                 "contentUrl": absurl(proj, f["href"]),
                 # The Dataset above declares CC BY. The nodes that actually name the
                 # files a person downloads did not.
                 "license": "https://creativecommons.org/licenses/by/4.0/",
                 "encodingFormat": FMT.get(os.path.splitext(f["href"].split("?")[0])[1].lower(),
                                            "application/octet-stream")}
                for f in dc_local + dc_ext_file]
        ds = {"@type": "Dataset", "@id": page + "#dataset",
              "name": f"Data and code for: {m['title']}",
              "description": ("Dataset and replication files for the study. " + m["abstract"])[:4900],
              "url": page, "isAccessibleForFree": True, "inLanguage": "en",
              # Owner's decision, 2026-08-03: everything on the site is CC BY 4.0, the research
              # data included, and he takes responsibility for the grant. This is the field
              # Google Dataset Search and AI crawlers read to decide whether the data may be
              # used, so it must say so plainly. usageInfo stays alongside for the full terms.
              "license": "https://creativecommons.org/licenses/by/4.0/",
              "usageInfo": BASE + "/LICENSE",
              "isAccessibleForFree": True,
              "subjectOf": {"@id": page + "#paper"}}
        # Google Dataset Search recommends catalogue membership, and for a pooled
        # meta-analysis dataset it is a plain fact: it is one entry in the collection. It is
        # NOT a fact about the applied papers added later, whose data and code sit on the
        # site but are not in api/v1/datasets.json and not in the Zenodo deposit. Claiming
        # otherwise told a machine that eight datasets were inside a catalogue and a DOI
        # that do not contain them. Membership is now asserted only where the catalogue
        # agrees. The DOI goes on the CATALOGUE, which is what it identifies -- no
        # individual dataset here has a DOI of its own.
        if proj in _catalogued():
            ds["includedInDataCatalog"] = _catalog_node()
        if dist:
            ds["distribution"] = dist
        if ext_landing:
            ds["sameAs"] = [l["href"] for l in ext_landing]
        if authors:
            ds["creator"] = authors
        # Google Dataset Search recommends variableMeasured, and it is the only field that
        # says what the file actually contains. Taken from the catalogue's verified
        # core_columns, so it names the columns whose meaning has been checked rather than
        # every column the file happens to have.
        # ONLY the keys that name a real column. core_columns also carries `evidence` and
        # `standard_error_note`, which are prose ABOUT the mapping -- emitting those put a
        # 190-character sentence in as a variable name, in the field Google Dataset Search
        # reads to learn what the file measures.
        _cc = (_DATASETS.get(proj) or {}).get("core_columns") or {}
        # sample_size joins the two: it is a real column name, not prose, and it is the
        # third column MAIVE needs -- the site's own how-to says so. Naming only two here
        # while datasets.json named three meant the field Google Dataset Search reads
        # under-described every file. The prose keys stay out by the same whitelist:
        # `standard_error_note` and `sample_size_note` are sentences ABOUT the mapping.
        _COLS = ("effect", "standard_error", "sample_size")
        _vm = [{"@type": "PropertyValue", "name": _cc[k], "description": k.replace("_", " ")}
               for k in _COLS if _cc.get(k)]
        if _vm:
            ds["variableMeasured"] = _vm
        if m["reference_line"]:
            ds["citation"] = m["reference_line"]
        if m.get("dataset_doi"):
            ds["identifier"] = {"@type": "PropertyValue", "propertyID": "DOI",
                                "value": m["dataset_doi"]}
        if m.get("dataset_license"):
            ds["license"] = m["dataset_license"]
        if m["meta_keywords"]:
            ds["keywords"] = m["meta_keywords"]
        graph.append(ds)
    return {"@context": "https://schema.org", "@graph": graph}

def highwire_tags(m):
    # Scholar needs at least title + author + date; emit nothing on fallback pages
    if not (m["authors"] and m["year"]):
        return []
    esc = lambda s: html.escape(s, quote=True)
    # citation_title: the PAPER's actual title (papers.json override, e.g. when the page uses a
    # short display title) so Scholar indexes under the real title and merges with the journal
    # version; falls back to the page title when they coincide
    tags = [f'<meta name="citation_title" content="{esc(m.get("citation_title") or m["title"])}" />']
    for a in m["authors"]:
        tags.append(f'<meta name="citation_author" content="{esc(a)}" />')
    # The working paper's year belongs to a page that SERVES the working paper. Four pages
    # host the published article and merely reproduce a working paper's text, and they carry
    # a technical_report block only to record which one; taking the year from it unconditionally
    # dated the record-version taxrev to 2015, passthrough to 2015, transmission to 2010 and
    # tourist to 2018, each alongside the article's own journal, volume, pages and DOI. Gate it
    # the way the journal tags immediately below are gated.
    _tr = m.get("technical_report") or {}
    _is_wp = (m.get("version") or "record").lower() == "working_paper"
    tags.append('<meta name="citation_publication_date" content="%s" />'
                % ((_tr.get("year") if _is_wp else None) or m["year"]))
    vip = parse_ref(m["reference_line"])
    # Only when THIS page serves the article. crisis_ews serves ECB Working Paper 1485
    # under its own title while citing the Journal of Financial Stability article the
    # research became: tagging it citation_journal_title + volume + pages told Scholar
    # that a differently titled document is that article, at that DOI, on two pages.
    if m["journal"] and (m.get("version") or "record").lower() != "working_paper":
        tags.append(f'<meta name="citation_journal_title" content="{esc(m["journal"])}" />')
        for k, tag in (("vol", "citation_volume"), ("iss", "citation_issue"),
                       ("fp", "citation_firstpage"), ("lp", "citation_lastpage")):
            if vip.get(k):
                tags.append(f'<meta name="{tag}" content="{vip[k]}" />')
    elif (m.get("version") or "") == "working_paper" and (m.get("technical_report") or m["reference_line"]):
        # The series and number ARE the record for a working paper. Without them Google
        # Scholar clusters on title and PDF alone and invents a document sourced only from
        # this domain, losing the ECB's own identity for it.
        # An entry may state the series outright; the citation line is the published
        # article for a working paper whose research appeared elsewhere, and carries
        # no series to find.
        _tr = m.get("technical_report") or {}
        _mm = (None if _tr else
               re.search(r"([A-Z][^.\"]*?(?:Working Paper|Discussion Paper)[^.\"]*?)"
                         r"\s*(?:No\.?\s*)?(\d+)", m["reference_line"]))
        if _tr:
            tags.append('<meta name="citation_technical_report_institution" content="%s" />'
                        % esc(_tr["institution"]))
            tags.append('<meta name="citation_technical_report_number" content="%s" />'
                        % esc(str(_tr["number"])))
        if _mm:
            tags.append('<meta name="citation_technical_report_institution" content="%s" />'
                        % esc(_mm.group(1).strip().rstrip(",")))
            tags.append('<meta name="citation_technical_report_number" content="%s" />'
                        % esc(_mm.group(2)))
    elif m["reference_line"] and "Charles University" in m["reference_line"]:
        tags.append('<meta name="citation_technical_report_institution" content="Charles University, Prague" />')
    doi = extract_doi(m["doi_or_publisher_url"])
    # The DOI belongs to the published article. On a page serving the working paper
    # it would say this document IS that article, which is what the journal tags
    # above were already saying.
    if doi and (m.get("version") or "record").lower() != "working_paper":
        tags.append(f'<meta name="citation_doi" content="{doi}" />')
    main_pdf = classify_links(m)[0]
    if main_pdf:
        tags.append(f'<meta name="citation_pdf_url" content="{absurl(m["project"], main_pdf["href"])}" />')
    return tags

def head_block(m):
    proj, page = m["project"], f"{BASE}/{m['project']}/"
    desc = html.escape(m["one_line"], quote=True)
    lines = [f'<link rel="canonical" href="{page}" />']
    if not m["has_meta_description"]:
        lines.append(f'<meta name="description" content="{desc}" />')
    lines += highwire_tags(m)
    lines += ['<meta property="og:site_name" content="meta-analysis.cz" />',
              '<meta property="og:type" content="article" />',
              f'<meta property="og:title" content="{html.escape(m["title"], quote=True)}" />',
              f'<meta property="og:description" content="{desc}" />',
              f'<meta property="og:url" content="{page}" />']
    if m["figure"]:
        lines.append(f'<meta property="og:image" content="{absurl(proj, m["figure"]["src"])}" />')
        cap = (m["figure"].get("caption") or m["title"])
        lines.append(f'<meta property="og:image:alt" content="{html.escape(cap, quote=True)}" />')
    # No og:image when the page has no real figure. It used to fall back to
    # images/img02.jpg, the 880x58 navigation-bar gradient: below the 200x200
    # minimum most platforms accept, so every share rendered a blue smear.
    # A text-only card is better than a misleading one.
    lines.append('<script type="application/ld+json">\n' + jdump(build_jsonld(m)) + "\n</script>")
    return "\n".join(lines) + "\n"

S_OPEN, S_CLOSE = "<!-- seo-meta:start -->", "<!-- seo-meta:end -->"

def inject(path, block):
    raw = open(path, "rb").read().decode("utf-8")
    no = raw.count(S_OPEN)
    nc = raw.count(S_CLOSE)
    if no != nc:
        WARNINGS.append(f"{path}: unbalanced seo-meta sentinels ({no} start / {nc} "
                        f"end) — fix by hand; page skipped to avoid double injection")
        return False
    if no:  # strip existing block(s); tolerate CRLF and repeated blocks
        raw = re.sub(re.escape(S_OPEN) + r".*?" + re.escape(S_CLOSE) + r"\r?\n?",
                     "", raw, flags=re.S)
    if raw.count("</head>") != 1:
        WARNINGS.append(f"{path}: no unique </head>, page skipped")
        return False
    # these pages are English (Czech sections are SELF_MANAGED and never injected);
    # declare it for screen readers, translation tools, and search engines
    if "name=\"viewport\"" not in raw:
        vp = '<meta name="viewport" content="width=device-width, initial-scale=1" />'
        raw = raw.replace("</head>", vp + chr(10) + "</head>", 1)
    mh = re.search("<html[^>]*>", raw)
    if mh and "lang=" not in mh.group(0):
        raw = raw[:mh.start()] + mh.group(0).replace("<html", chr(60) + 'html lang="en"', 1) + raw[mh.end():]
    out = raw.replace("</head>", f"{S_OPEN}\n{block}{S_CLOSE}\n</head>")
    put_if_changed(path, out)
    return True

def graft_commits():
    """The commits a shallow clone was cut at.

    In a shallow clone the oldest visible commit has no parent, so git reports it as ADDING
    every file in the tree -- 1412 of them here. Read naively that says the whole site
    changed on the day the clone was cut, and sitemap.xml then tells every crawler exactly
    that: 379 files here were stamped with the graft date instead of the day they last
    changed, and the only reason the live site was right is that CI clones the full history.
    Dating a file from a graft commit is not dating it at all."""
    try:
        with open(os.path.join(SITE, ".git", "shallow"), encoding="utf-8") as fh:
            return {line.strip() for line in fh if line.strip()}
    except OSError:
        return set()


def previous_lastmods():
    """What sitemap.xml already says. Better than a guess for a file this clone cannot date."""
    try:
        xml = open(os.path.join(SITE, "sitemap.xml"), encoding="utf-8").read()
    except OSError:
        return {}
    return dict(re.findall(r"<loc>([^<]*)</loc>\s*<lastmod>([^<]*)</lastmod>", xml))


def git_dates():
    dates = {}
    grafts = graft_commits()
    try:
        out = subprocess.run(["git", "-C", SITE, "log", "--format=%cs %H", "--name-only"],
                             capture_output=True, text=True, encoding="utf-8").stdout
        cur, grafted = None, False
        for line in out.splitlines():
            head = re.fullmatch(r"(\d{4}-\d{2}-\d{2}) ([0-9a-f]{7,40})", line.strip())
            if head:
                cur, grafted = head.group(1), head.group(2) in grafts
            elif line.strip() and cur and line.strip() not in dates and not grafted:
                dates[line.strip()] = cur
        st = subprocess.run(["git", "-C", SITE, "status", "--porcelain"],
                            capture_output=True, text=True, encoding="utf-8").stdout
        # A locally modified file is dated TODAY -- but on a clone with core.autocrlf=true
        # `status` also lists every regenerated file whose only difference is its line
        # endings, and dating those TODAY tells crawlers that a hundred pages changed when
        # none of them did. That shipped once, was corrected by hand, and came straight
        # back the next day, so it is fixed here rather than by remembering to work on a
        # clean tree. `git diff` normalises line endings and so sees only real content;
        # an untracked file has no committed version to diff against and is new either way.
        real = set(subprocess.run(["git", "-C", SITE, "diff", "--name-only", "HEAD"],
                                  capture_output=True, text=True,
                                  encoding="utf-8").stdout.split())
        for line in st.splitlines():
            p = line[3:].strip().strip('"')
            if p and (line.startswith("??") or p in real):
                dates[p] = TODAY
    except Exception as e:
        print("git dates unavailable:", e)
    return dates

def photo_images(loc):
    """Image-sitemap entries for /about/photos/: every full-size photo its JSON-LD lists, so
    search engines take that page as the source of the photos (owner, 9 Oct 2026). Kept on
    the <url> line, which redate_in_sitemap and verify_seo read."""
    if loc != f"{BASE}/about/photos/":
        return ""
    s = open(os.path.join(SITE, "about", "photos", "index.html"), encoding="utf-8").read()
    urls = re.findall(r'"contentUrl": "([^"]+)"', s)
    return "".join(f"<image:image><image:loc>{u}</image:loc></image:image>" for u in urls)


def put_if_changed(path, text):
    """Write text as UTF-8 with LF line endings, unless the file already holds it. A checkout
    with core.autocrlf=true holds CRLF, so CR before LF is ignored in the comparison: rewriting
    identical content left about 240 files looking modified after every run (6 Oct 2026), as
    komentare/build.py had already found."""
    data = text.encode("utf-8")
    try:
        old = open(path, "rb").read()
        if old == data or old.replace(b"\r\n", b"\n") == data.replace(b"\r\n", b"\n"):
            return False
    except OSError:
        pass
    open(path, "wb").write(data)
    return True


def refresh_about_counts(api):
    """Keep /about/'s one hand-written pair of numbers honest.

    The About page is SELF_MANAGED, so the head injector never touches it, and its
    body sentence "pools 40 of the 44 published datasets" was maintained by hand --
    correct when written and silently wrong the day a 45th dataset lands. The
    numbers live in api/v1/datasets.json like every other count on the site, so
    read them from there and rewrite the sentence in place. Nothing else on the
    page is touched, and a mismatch is reported rather than fixed quietly.
    """
    path = os.path.join(SITE, "about", "index.html")
    if not os.path.exists(path):
        return
    counts = (api or {}).get("counts") or {}
    pooled = counts.get("literatures_in_harmonised_table")
    total = counts.get("datasets")
    if not (pooled and total):
        WARNINGS.append("about: datasets.json carries no counts to refresh the page with")
        return
    s = open(path, encoding="utf-8").read()
    pat = re.compile(r"pools (\d+) of the (\d+) published datasets")
    m = pat.search(s)
    if not m:
        WARNINGS.append(
            "about: the pooled-datasets sentence has been reworded, so its counts are "
            "no longer refreshed here -- update the pattern in refresh_about_counts()")
        return
    if (int(m.group(1)), int(m.group(2))) == (pooled, total):
        return
    NOTES.append(f"about: pooled-datasets count refreshed to {pooled} of {total} "
                 f"(page said {m.group(1)} of {m.group(2)})")
    put_if_changed(path, pat.sub(f"pools {pooled} of the {total} published datasets", s, count=1))


# -- the full text, for llms-full.txt ---------------------------------------------------

_TRANSCRIPTS = os.path.join(SITE, "tools", "transcripts")

# Sections the entry above already states. Repeating them would have a machine read the
# title, the authors and the abstract twice per paper and disagree with itself on nothing.
_SKIP_SECTIONS = {"FRONTMATTER", "ABSTRACT"}


def _plain(md):
    """The transcript dialect as ordinary Markdown.

    The transcripts are already Markdown -- pipe tables, LaTeX between dollars, ^{n} for a
    citation marker -- so this only has to do three things: drop the sections the entry has
    already stated, undo the Wiley-style "3.2 | Title" heading rule, and push every heading
    two levels down so a paper's own sections nest under its ## entry instead of colliding
    with it."""
    out, skipping = [], False
    for line in md.split("\n"):
        m = re.match(r"^(#{2,6})\s+(.*)$", line)
        if m:
            level, head = m.group(1), m.group(2).strip()
            name = re.sub(r"\s*\|\s*", ". ", head).strip()
            skipping = name.split(":")[0].strip().upper() in _SKIP_SECTIONS
            if skipping:
                continue
            out.append("#" * min(6, len(level) + 2) + " " + name)
            continue
        if not skipping:
            out.append(line)
    return "\n".join(out).strip("\n")


def _from_page(rel):
    """The article text of a built page, for the two papers that have no transcript.

    /guidelines/guide/ and /maive/paper/ were written by hand before the toolchain existed,
    so the published HTML is the only copy of their text. Reading it back is not a second
    source that could disagree with the page -- it IS the page."""
    path = os.path.join(SITE, rel, "index.html")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as fh:
        page = fh.read()
    m = re.search(r'<div class="entry">(.*?)</div>\s*</div>\s*</div>', page, re.S)
    body = m.group(1) if m else page
    body = re.sub(r"<(script|style|nav)\b.*?</\1>", " ", body, flags=re.S)
    # the contents list is navigation, not text, and it repeats every heading
    body = re.sub(r'<(ol|ul)[^>]*class="[^"]*toc[^"]*".*?</\1>', " ", body, flags=re.S)
    body = re.sub(r"<h([1-6])[^>]*>(.*?)</h\1>",
                  lambda mm: "\n\n" + "#" * min(6, int(mm.group(1)) + 2) + " "
                             + re.sub(r"<[^>]+>", "", mm.group(2)).strip() + "\n", body, flags=re.S)
    body = re.sub(r"</(p|li|tr|div|figure|table|blockquote)>", "\n", body)
    body = re.sub(r"<[^>]+>", " ", body)
    body = html.unescape(body)
    body = re.sub(r"[ \t]+", " ", body)
    body = re.sub(r"\n{3,}", "\n\n", body)
    body = "\n".join(l.strip() for l in body.split("\n"))
    return _drop_sections(body) or None


def _drop_sections(md):
    """Remove the sections the catalogue entry above already states.

    The transcript path skips FRONTMATTER and ABSTRACT before emitting; a page read back from
    HTML has to have the same thing done to it, or every hand-built paper prints its abstract
    twice -- once as the entry's Abstract line and once as the article's own first section."""
    out, skipping = [], False
    for line in md.split("\n"):
        m = re.match(r"^(#{2,6})\s+(.*)$", line)
        if m:
            skipping = m.group(2).strip().split(":")[0].strip().upper() in _SKIP_SECTIONS
            if skipping:
                continue
        if not skipping:
            out.append(line)
    return "\n".join(out).strip("\n")


# The hand-built pages, and where their text actually lives.
# Where a paper's page actually lives when it is not at /<project>/paper/. The two
# below predate the `slug` field and have no entry to read it from; everything since
# declares its own slug in papers.json, and a new one must not have to be added here as
# well. It was: adding the 2026 guidelines produced a page that reached neither llms.txt
# nor llms-full.txt, and only a generator warning caught it.
def _hand_built():
    out = {"guidelines": "guidelines/guide", "reporting": "guidelines/reporting"}
    try:
        with open(os.path.join(SITE, "tools", "papers.json"), encoding="utf-8") as fh:
            for e in json.load(fh):
                if e.get("slug"):
                    out.setdefault(e["project"], e["slug"].strip("/"))
    except Exception:
        pass
    return out


_HAND_BUILT = _hand_built()


def about_for_llms():
    """The About page's own prose, folded sections included, as plain text for llms-full.txt.
    Read from about/index.html rather than restated here, so the two cannot drift. The awards
    and rankings sit in collapsed <details> on the page; a machine reading llms-full.txt should
    not have to fetch and parse the page to find them."""
    try:
        s = open(os.path.join(SITE, "about", "index.html"), encoding="utf-8").read()
    except OSError:
        return []
    m = re.search(r'<div class="entry">(.*?)<p>Corrections and questions', s, re.S)
    if not m:
        print("WARNING: about/index.html has changed shape; llms-full.txt carries no About text")
        return []
    body = re.sub(r"<summary>(.*?)</summary>", r"\n\n\1:\n\n", m.group(1), flags=re.S)
    body = re.sub(r"</p>|<br\s*/?>", "\n\n", body)
    text = html.unescape(re.sub(r"<[^>]+>", "", body))
    paras = [re.sub(r"\s+", " ", x).strip() for x in re.split(r"\n\s*\n", text)]
    paras = [x for x in paras if x and x != "Who maintains this site"]
    return ["## Who maintains this site", f"URL: {BASE}/about/", ""] + \
        [x for p in paras for x in (p, "")]


def full_text_of(project):
    path = os.path.join(_TRANSCRIPTS, f"{project}.md")
    if not os.path.isfile(path):
        rel = _HAND_BUILT.get(project)
        return _from_page(rel) if rel else None
    with open(path, encoding="utf-8") as fh:
        return _plain(fh.read())


def extra_documents():
    """Documents this site republishes that are not one of the papers.

    The practitioner's guide and the MAIVE supplement are the two things a reader most often
    wants the substance of, and neither has an entry in papers.json to hang off."""
    out = []
    reg = os.path.join(SITE, "tools", "documents.json")
    if os.path.isfile(reg):
        with open(reg, encoding="utf-8") as fh:
            for d in json.load(fh):
                body = full_text_of(d["project"])
                if not body:
                    continue
                head = [f"## {d['title']}", f"URL: {BASE}/{d['slug'].strip('/')}/"]
                if d.get("reference_line"):
                    head.append(f"Citation: {d['reference_line']}")
                if d.get("doi_or_publisher_url"):
                    head.append(f"Published version: {d['doi_or_publisher_url']}")
                out.append((head + [""], body))
    return out


def main():
    metas = {m["project"]: m for m in json.load(open(META, encoding="utf-8"))}
    # Every surname in `authors` must appear in that paper's `reference_line`. The two are
    # written by hand and read by different things -- `authors` feeds the JSON-LD and the
    # Highwire tags, `reference_line` feeds the visible citation and the how-to-cite block --
    # so a name can be right in one and wrong in the other for a long time without anyone
    # noticing. One was: a co-author's surname was misspelled in the citation line only.
    for proj, m in sorted(metas.items()):
        ref = m.get("reference_line") or ""
        if not ref:
            continue
        # A consortium paper cites a few names and a count: reproducibility has 347 authors
        # and its citation line ends "and 344 others". Demanding all 347 surnames there would
        # demand a citation nobody writes, so where the line says how many it left out, only
        # the ones it names are checked -- and those are still checked exactly. How many the
        # line names is its own business and need not match how many the publication lists
        # print; what matters is that the arithmetic adds up, so a count that would leave
        # nothing to check is a broken citation line, and is reported rather than obeyed.
        named = m.get("authors") or []
        _left_out = re.search(r"\band (\d+) others\b", ref)
        if _left_out:
            _keep = len(named) - int(_left_out.group(1))
            if _keep < 1:
                WARNINGS.append(
                    f"{proj}: reference_line leaves out {_left_out.group(1)} of the "
                    f"{len(named)} authors, which would name none of them")
            named = named[:max(0, _keep)]
        for full in named:
            surname = full.split()[-1]
            if surname and surname not in ref:
                WARNINGS.append(
                    f"{proj}: '{surname}' is in authors but not in reference_line — "
                    f"one of the two is misspelled, and they are read by different things")
    # filesystem is the source of truth for WHICH pages exist
    projects = sorted(d for d in os.listdir(SITE)
                      if os.path.isfile(os.path.join(SITE, d, "index.html"))
                      and d not in SELF_MANAGED)
    merged = {}
    for proj in projects:
        raw = open(os.path.join(SITE, proj, "index.html"), "rb").read().decode("utf-8")
        # parse the page WITHOUT our own previous injection (else we'd mistake
        # our injected meta description for the page's own and then drop it),
        raw_clean = re.sub(re.escape(S_OPEN) + r".*?" + re.escape(S_CLOSE) + r"\r?\n?",
                           "", raw, flags=re.S)
        # and flag hand-written metadata that would collide with our block
        # (this is what happened on /debate before it was cleaned up)
        for fam, pat in (("citation_*", r'name="citation_'),
                         ("og:", r'property="og:'),
                         ("JSON-LD", r'application/ld\+json')):
            if re.search(pat, raw_clean):
                WARNINGS.append(f"{proj}: page contains hand-written {fam} metadata "
                                f"outside the seo-meta block — remove it or Scholar/"
                                f"crawlers will see conflicting duplicates")
        # the live page is the source of truth for mechanical facts
        base = fallback_parse(proj, raw_clean)
        if proj in metas:
            s = metas[proj]
            m = dict(base)   # title/abstract/menu/figure/keywords from CURRENT page
            for k in ("authors", "journal", "one_line", "doi_or_publisher_url",
                      "dataset_doi", "dataset_license", "license", "article_license",
                      "citation_title", "pending_files",
                      # which version of itself a page serves, and the article a working
                      # paper was published as: both are facts about the document, and the
                      # exports were saying the opposite without them
                      "version", "published_as", "technical_report"):
                if s.get(k):
                    m[k] = s[k]
            if not m["abstract"] or len(m["abstract"]) < 80:
                m["abstract"] = s["abstract"]
            if not m["reference_line"]:
                m["reference_line"] = s["reference_line"]
            if base["year"] and s.get("year") and base["year"] != s["year"]:
                WARNINGS.append(f"{proj}: page year {base['year']} != papers.json "
                                f"{s['year']} — using page; review papers.json")
                m["year"] = base["year"]
            else:
                m["year"] = s.get("year") or base["year"]
            merged[proj] = m
        else:
            merged[proj] = base
            WARNINGS.append(f"{proj}: not in tools/papers.json — covered mechanically "
                            f"(no Scholar tags); ask your AI assistant to enrich papers.json")
    # An entry with a "parent" lives under another project's landing (the 2020 reporting
    # guidelines under /guidelines/), so the absence of its own folder is by design.
    stale = sorted(p2 for p2 in set(metas) - set(projects) if not metas[p2].get("parent"))
    for s in stale:
        WARNINGS.append(f"papers.json entry '{s}' has no folder on disk (stale?)")
    for s in sorted(p2 for p2 in set(metas) - set(projects)
                    if metas[p2].get("parent") and p2 not in _HAND_BUILT):
        WARNINGS.append(f"papers.json entry '{s}' has a parent but no _HAND_BUILT mapping, "
                        f"so it reaches neither llms.txt nor llms-full.txt")

    ok = sum(inject(os.path.join(SITE, p, "index.html"), head_block(merged[p])) for p in projects)
    print(f"injected head block into {ok}/{len(projects)} project pages")

    items = [{"@type": "ListItem", "position": i + 1, "url": f"{BASE}/{p}/",
              "name": merged[p]["title"]} for i, p in enumerate(projects)]
    home_graph = {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": BASE + "/#website", "url": BASE + "/",
         "name": "meta-analysis.cz",
         "license": "https://creativecommons.org/licenses/by/4.0/",
         "alternateName": "Meta-Analysis: Methods, Data, and Code",
         # lets a crawler reach the teaching hub from the root; its ItemList names the courses
         "hasPart": [{"@id": BASE + "/teaching/#page"}],
         "description": "Methods, data, and code for meta-analysis in any field: MAIVE, the practitioner's guide, and the datasets and estimation code behind every paper here. By Tomas Havranek and Zuzana Irsova of Charles University, Prague, and their co-authors.",
         # publisher stays singular: one person runs the domain. But 35 of the 52 papers
         # collected here are hers, and a graph that never names her leaves a search
         # engine or a model no way to connect this body of work to her at all. She is a
         # contributor to the site, which is what is true — not its publisher.
         # sameAs is an identity assertion between records, not a reading link, so the
         # language of the target is irrelevant. Wikidata is the anchor that matters:
         # it is language-neutral, it already carries his ORCID and Scopus id (which is
         # how these two items were confirmed to be the right people), and it is what
         # points on to the cs.wikipedia article, so linking that article too would be
         # redundant. The en.wikipedia "Tomáš Havránek" is a DIFFERENT PERSON, an ice
         # hockey player, and cs.wikipedia's undisambiguated title is a disambiguation
         # page listing three men — never link either.
         "publisher": {"@type": "Person", "@id": BASE + "/#th", "name": "Tomas Havranek",
                       "alternateName": ["Tomáš Havránek", "T. Havranek"],
                       # /about/ states the rank in prose and in its own Person node; the
                       # homepage node merges with it on @id, so it carries the same jobTitle.
                       "jobTitle": "Professor of Economics",
                       "affiliation": {"@type": "Organization", "name": "Charles University, Prague"},
                       "url": "https://www.tomashavranek.cz",
                       "sameAs": ["https://orcid.org/0000-0002-3158-2539",
                                  "https://www.wikidata.org/entity/Q41800151",
                                  # his own channel; its About page links back to tomashavranek.cz
                                  # and /komentare/, which already lists it under the same @id
                                  "https://www.youtube.com/@TomasHavranekCZ"]},
         "contributor": [
             {"@id": BASE + "/#th"},
             {"@type": "Person", "@id": BASE + "/#zi", "name": "Zuzana Irsova",
              # every form this site prints her name in. /komentare/ alone uses the
              # accented double-barrelled form on 200-odd pages and the unaccented one
              # in the Posts titles; without them the graph offers no way to tell that
              # those are the same person as the "Zuzana Irsova" on the papers.
              "alternateName": ["Zuzana Iršová", "Zuzana Havránková",
                                "Zuzana Iršová Havránková", "Zuzana Irsova Havrankova"],
              "jobTitle": "Professor of Economics",
              "affiliation": {"@type": "Organization", "name": "Charles University, Prague"},
              "url": "https://www.irsova.com",
              "sameAs": ["https://orcid.org/0000-0002-0753-8124",
                         "https://www.wikidata.org/entity/Q41799025"]}]},
        # One creator on the list, not an author array repeated across 52 ListItems: the Person
        # nodes are already defined above, so a reference costs nothing and says the same thing.
        # (Site audit, 2026-08-04: the list carried only url and name per paper.)
        {"@type": "ItemList", "@id": BASE + "/#papers", "name": "Meta-analyses on this site",
         "creator": [{"@id": BASE + "/#th"}, {"@id": BASE + "/#zi"}],
         "numberOfItems": len(items), "itemListElement": items}]}
    home_block = "\n".join([
        f'<link rel="canonical" href="{BASE}/" />',
        # Ownership tokens for Google Search Console and Bing Webmaster Tools. Both verify a
        # URL-prefix property from the home page, so they live here rather than on all 540
        # pages. They are opaque identifiers, not claims about the site, and must not be
        # removed: deleting either un-verifies the property and stops the sitemap reports.
        '<meta name="google-site-verification" '
        'content="4SHsxGrSKsv6eHW-jSu368ZIX4etMgLgZvjZcHe5xGc" />',
        '<meta name="msvalidate.01" content="94C8D06EAF1F08DFF71A7CD08EF206DE" />',
        # llms.txt v2 discovery. The spec reserves rel="alternate" type="text/markdown" for a
        # page's OWN markdown version and uses rel="describedby" for the llms.txt that covers
        # it; /llms.txt covers the whole site, so the root declares it.
        '<link rel="describedby" href="/llms.txt" />',
        '<meta property="og:site_name" content="meta-analysis.cz" />',
        '<meta property="og:type" content="website" />',
        '<meta property="og:title" content="Meta-Analysis: Methods, Data, and Code" />',
        '<meta property="og:description" content="Methods, data, and code for meta-analysis in '
        'any field: MAIVE, the practitioner&#8217;s guide, and the datasets and estimation code '
        'behind every paper here, by Tomas Havranek, Zuzana Irsova of Charles University, Prague, '
        'and their co-authors" />',
        f'<meta property="og:url" content="{BASE}/" />',

        '<script type="application/ld+json">\n' + jdump(home_graph) + "\n</script>"]) + "\n"
    inject(os.path.join(SITE, "index.html"), home_block)

    # /datasets/ — the data layer's landing page. Hand-built and hand-designed; we
    # only inject the DataCatalog that makes its datasets discoverable. Each entry
    # points at the paper page's existing #dataset node rather than restating it, so
    # there is one description of each dataset, not two that can drift apart.
    dsets_index = os.path.join(SITE, "datasets", "index.html")
    if os.path.isfile(dsets_index):
        try:
            api = json.load(open(os.path.join(SITE, "api", "v1", "datasets.json"),
                                 encoding="utf-8"))
        except Exception as e:
            api = None
            WARNINGS.append(f"datasets/: cannot read api/v1/datasets.json ({e}) — "
                            f"DataCatalog not injected")
        if api:
            entries = [d for d in api["datasets"] if d.get("n_estimates")]
            catalog = {
                "@context": "https://schema.org", "@type": "DataCatalog",
                "@id": BASE + "/datasets/#catalog",
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "name": "meta-analysis.cz datasets",
                "description": (
                    f"{len(entries)} estimate-level datasets from meta-analyses in economics "
                    f"and the social sciences, {api['counts']['estimates_in_analysis_samples']:,} "
                    f"estimates in their analysis samples, "
                    f"each with the study characteristics hand-coded for the original paper."),
                "url": BASE + "/datasets/",
                # Connect the page to the archived deposit. Without this a machine cannot
                # tell that the DOI and this catalogue describe the same thing.
                # The version DOI is null between a data revision and its deposit. Listing it
                # anyway emitted "value": null into the catalogue's identifier list, which is a
                # claim that this catalogue has a DOI whose value is nothing. Absent means
                # absent: the concept DOI still resolves to the newest archived version.
                **({"identifier": [
                        {"@type": "PropertyValue", "propertyID": "DOI", "value": api["concept_doi"],
                         "description": "Concept DOI - always resolves to the latest version"}]
                       + ([{"@type": "PropertyValue", "propertyID": "DOI", "value": api["doi"],
                            "description": "This version"}] if api.get("doi") else []),
                    "sameAs": api["concept_doi_url"]} if api.get("concept_doi") else {}),
                # Correct HERE and only here: a DataCatalog describes the COMPILATION, which
                # is precisely what CC BY 4.0 covers. usageInfo carries the full scoping.
                "license": "https://creativecommons.org/licenses/by/4.0/",
                "usageInfo": BASE + "/LICENSE",
                "isAccessibleForFree": True,
                # `provider` used to point at BASE + "/#org", which the homepage graph never
                # defines - a dangling reference. Name the people the homepage does define.
                "creator": [{"@id": BASE + "/#th"}, {"@id": BASE + "/#zi"}],
                "dataset": [{"@id": f"{BASE}/{d['id']}/#dataset"} for d in entries],
                "distribution": [
                    {"@type": "DataDownload", "encodingFormat": "application/json",
                     "license": "https://creativecommons.org/licenses/by/4.0/",
                     "contentUrl": BASE + DATA_API,
                     "description": "Machine-readable index of every dataset"},
                    {"@type": "DataDownload", "encodingFormat": "text/csv",
                     "license": "https://creativecommons.org/licenses/by/4.0/",
                     "contentUrl": BASE + "/data/v1/estimates_harmonised.csv",
                     "description": "All literatures pooled into one estimate-level table"}]}
            # /datasets/ is in SELF_MANAGED only to suppress Highwire citation_* tags (it is
            # not a paper). Canonical and Open Graph got caught up in that by accident, and a
            # public front door with no canonical is weak in exactly the way this layer exists
            # to fix. Emit them here; still no citation_* tags.
            durl = BASE + "/datasets/"
            ddesc = (f"{len(entries)} estimate-level datasets from meta-analyses in economics and "
                     f"the social sciences, published as Parquet and CSV with column-level "
                     f"codebooks, plus a harmonised table pooling "
                     f"{api['counts'].get('literatures_in_harmonised_table', '')} literatures.")
            block = chr(10).join([
                f'<link rel="canonical" href="{durl}" />',
                f'<meta name="description" content="{html.escape(ddesc, quote=True)}" />',
                '<meta property="og:type" content="website" />',
                '<meta property="og:title" content="Datasets | meta-analysis.cz" />',
                f'<meta property="og:url" content="{durl}" />',
                f'<meta property="og:description" content="{html.escape(ddesc, quote=True)}" />',
                '<meta name="twitter:card" content="summary" />',
                '<script type="application/ld+json">'
                + json.dumps(catalog, ensure_ascii=False, separators=(",", ":"))
                + "</script>"])
            inject(dsets_index, block)
            print(f"datasets/: DataCatalog injected ({len(entries)} datasets)")
    print("injected homepage block")

    ai_bots = ["GPTBot", "OAI-SearchBot", "ClaudeBot", "Claude-SearchBot", "Claude-User",
               "CCBot", "Google-Extended", "Applebot-Extended", "PerplexityBot",
               "meta-externalagent", "Bytespider"]
    rb = ["# meta-analysis.cz — all crawlers welcome, including AI/LLM crawlers.",
          "User-agent: *", "Allow: /", ""]
    for b in ai_bots:
        rb += [f"User-agent: {b}", "Allow: /", ""]
    rb += [f"Sitemap: {BASE}/sitemap.xml", ""]
    put_if_changed(os.path.join(SITE, "robots.txt"), "\n".join(rb))

    # The About page's counts are refreshed before the sitemap is dated and before
    # llms-full.txt reads the page. Refreshed last, as until 6 Oct 2026, a count change
    # left both stale until the next run, which then blocked the push.
    try:
        refresh_about_counts(json.load(open(os.path.join(SITE, "api", "v1", "datasets.json"),
                                            encoding="utf-8")))
    except (OSError, ValueError):
        refresh_about_counts({})
    gd = git_dates()
    previous = previous_lastmods()
    undated = []

    def lastmod(rel):
        rel = rel.replace(os.sep, "/")
        if rel in gd:
            return gd[rel]
        # Not datable from this clone's history. What the sitemap already says is the last
        # answer a full clone gave, and is right until the file changes again; TODAY would
        # be a claim that it changed today.
        undated.append(rel)
        return previous.get(BASE + "/" + rel.replace("index.html", "").rstrip("/") + "/",
                            previous.get(BASE + "/" + rel, TODAY))
    urls = [(BASE + "/", lastmod("index.html"))]
    urls += [(f"{BASE}/{p}/", lastmod(f"{p}/index.html")) for p in projects]
    # Sub-pages of a project, one level down: /guidelines/guide/, /maive/paper/ and any
    # future full-text republication. `projects` is a ONE-LEVEL listing, and the recursive
    # walk below covers SELF_MANAGED sections only, so a page like this was enumerated by
    # nothing: absent from the sitemap and from llms.txt no matter how often the generator
    # ran, and invisible to verify_seo.py, which builds its page list the same way. A
    # full-text republication whose whole value is being findable was reachable only by
    # typing the URL.
    for p in projects:
        for sub in sorted(os.listdir(os.path.join(SITE, p))):
            sub_index = os.path.join(SITE, p, sub, "index.html")
            if not os.path.isfile(sub_index):
                continue
            with open(sub_index, encoding="utf-8") as _f:
                if 'name="robots" content="noindex' in _f.read(2000):
                    continue          # noindex pages do not belong in a sitemap
            urls.append((f"{BASE}/{p}/{sub}/", lastmod(f"{p}/{sub}/index.html")))
    pdf_rels = []
    for dp, dns, fns in os.walk(SITE):
        # sorted: os.walk yields directories in filesystem order, so an
        # unsorted descent makes this generator's output machine-dependent
        dns.sort(); fns.sort()
        rel_dir = os.path.relpath(dp, SITE).replace(os.sep, "/")
        top = rel_dir.split("/")[0]
        if top in (".git", ".github", "conference", "tools"):
            dns[:] = []
            continue
        if not (rel_dir == "." or os.path.isfile(os.path.join(SITE, top, "index.html"))):
            continue
        for fn in sorted(fns):
            if fn.lower().endswith(".pdf"):
                rel = fn if rel_dir == "." else f"{rel_dir}/{fn}"
                pdf_rels.append(rel)
                urls.append((BASE + urllib.parse.quote("/" + rel), lastmod(rel)))
    # A legacy root-level PDF that is byte-identical to one inside a paper folder is the
    # same document under two URLs, and listing both splits the indexing and citation
    # signals between them. /inflation2.pdf is /conventional_wisdom/conventional_wisdom.pdf.
    # The file stays on disk so old inbound links keep resolving; only the sitemap entry
    # goes, so crawlers are pointed at the canonical path.
    # Identical files have identical sizes, and only a root-level copy is ever dropped, so only
    # a size shared by a root-level PDF and another needs hashing: about 33 of 278 MB (6 Oct 2026).
    by_size = {}
    for rel in pdf_rels:
        try:
            by_size.setdefault(os.path.getsize(os.path.join(SITE, rel)), []).append(rel)
        except OSError:
            continue
    by_hash = {}
    for group in by_size.values():
        if len(group) < 2 or all("/" in r for r in group):
            continue
        for rel in group:
            try:
                h = hashlib.sha1(open(os.path.join(SITE, rel), "rb").read()).hexdigest()
            except OSError:
                continue
            by_hash.setdefault(h, []).append(rel)
    dropped = set()
    for h, rels in by_hash.items():
        if len(rels) < 2:
            continue
        # the canonical copy is the one that lives beside its paper page
        canon = sorted(rels, key=lambda r: ("/" not in r, r))[0]
        for r in rels:
            if r != canon and "/" not in r:
                dropped.add(BASE + urllib.parse.quote("/" + r))
                NOTES.append(f"sitemap: /{r} omitted, byte-identical to /{canon}; "
                             f"the file itself is kept so old links still resolve")
    if dropped:
        urls = [u for u in urls if u[0] not in dropped]
    # self-managed sections: list every page they generate, so the sitemap stays
    # the single authoritative index even though their metadata is written elsewhere
    for sec in sorted(SELF_MANAGED):
        sec_dir = os.path.join(SITE, sec)
        if not os.path.isfile(os.path.join(sec_dir, "index.html")):
            continue
        # The test the pages below a section already get, applied to the section's own index:
        # Search Console reports a noindex page listed in a sitemap as "submitted URL marked
        # noindex". Not a continue: a noindex index can still sit above indexable pages.
        with open(os.path.join(sec_dir, "index.html"), encoding="utf-8") as _f:
            _noindex = 'name="robots" content="noindex' in _f.read(2000)
        if not _noindex:
            urls.append((f"{BASE}/{sec}/", lastmod(f"{sec}/index.html")))
        for dp, dns, fns in os.walk(sec_dir):
            # sorted: os.walk yields directories in filesystem order, so an
            # unsorted descent makes this generator's output machine-dependent
            dns.sort(); fns.sort()
            dns[:] = [d for d in dns if d not in ("src", "__pycache__")]
            if dp == sec_dir or "index.html" not in fns:
                continue
            # A page that tells robots not to index it does not belong in the sitemap:
            # Search Console reports "submitted URL marked noindex" as an error.
            with open(os.path.join(dp, "index.html"), encoding="utf-8") as _f:
                if 'name="robots" content="noindex' in _f.read(2000):
                    continue
            rel = os.path.relpath(dp, SITE).replace(os.sep, "/")
            urls.append((f"{BASE}/{rel}/", lastmod(f"{rel}/index.html")))

    # The machine-readable artifacts. A sitemap is page-oriented by convention, which is why
    # these were never in it, but Google Dataset Search and several crawlers use sitemap
    # membership as a discovery signal -- and these are the highest-value URLs on the site.
    # The catalogue, the two dataset descriptors, the harmonised table in both formats, the
    # headline table and the two llms files were reachable only from prose that links them.
    for rel in ["api/v1/datasets.json", "api/v1/papers.json",
                "api/v1/search-index.json",
                "api/v1/datapackage.json", "api/v1/croissant.json",
                "data/v1/estimates_harmonised.csv", "data/v1/estimates_harmonised.parquet",
                "estimates.csv", "llms.txt", "llms-full.txt"]:
        if os.path.isfile(os.path.join(SITE, rel)):
            urls.append((f"{BASE}/{rel}", lastmod(rel)))
    # One codebook per dataset: 45 URLs that document the columns of 45 files, and the only
    # place the per-dataset column semantics are published at all.
    cb_dir = os.path.join(SITE, "api", "v1", "codebooks")
    if os.path.isdir(cb_dir):
        for fn in sorted(os.listdir(cb_dir)):
            if fn.endswith(".json"):
                urls.append((f"{BASE}/api/v1/codebooks/{fn}", lastmod(f"api/v1/codebooks/{fn}")))

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
          'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    # A path can be reached twice: /maive/how-to/ is both a project subpage and SELF_MANAGED.
    # First entry wins, order preserved.
    seen = set()
    urls = [u for u in urls if not (u[0] in seen or seen.add(u[0]))]

    # A sitemap should offer canonical URLs only. The komentare copies of the cross-posted
    # notes point their canonical at /notes/<slug>/, so submitting both makes Search Console
    # report every one of them as a duplicate that was not the chosen canonical.
    def disowns_itself(loc):
        rel = loc[len(BASE):].strip("/")
        path = os.path.join(SITE, rel, "index.html") if rel else os.path.join(SITE, "index.html")
        if not os.path.exists(path):
            return False
        m = re.search(r'<link rel="canonical" href="([^"]+)"',
                      open(path, encoding="utf-8").read())
        return bool(m) and m.group(1).rstrip("/") != loc.rstrip("/")

    urls = [u for u in urls if not disowns_itself(u[0])]
    sm += [f"  <url><loc>{loc}</loc><lastmod>{lm}</lastmod>{photo_images(loc)}</url>"
           for loc, lm in urls]
    sm.append("</urlset>\n")
    if undated:
        # A note, not a warning: nothing on the site is wrong, this clone just cannot see far
        # enough back to date these files. The workflow checks out with fetch-depth 0 for
        # exactly this reason, so the sitemap the site actually serves is dated in full.
        NOTES.append(
            f"sitemap: {len(undated)} file(s) could not be dated from this clone's history "
            f"(it is shallow) — their existing lastmod was kept. The dates in a sitemap "
            f"generated here are only as complete as the clone; CI has the full history.")
    put_if_changed(os.path.join(SITE, "sitemap.xml"), "\n".join(sm))
    print(f"sitemap: {len(urls)} URLs")

    # How many papers llms-full.txt actually carries the text of, counted rather than stated.
    # Entries filed under another project's landing (the 2020 reporting guidelines under
    # /guidelines/) have no top-level folder, so `projects` never sees them; they are papers
    # all the same and both exports carry them.
    _parented = sorted(p2 for p2 in set(metas) - set(projects)
                       if metas[p2].get("parent") and p2 in _HAND_BUILT)
    _n_full = sum(1 for _p in projects if full_text_of(_p)) \
        + sum(1 for _p in _parented if full_text_of(_p))
    lt = ["# meta-analysis.cz", "",
          "> Methods, data, code, and papers for meta-analysis, by Tomas Havranek and "
          "Zuzana Irsova of Charles University, Prague, and their co-authors. The applied corpus "
          "is mainly economics and the social sciences; the methods and tools, among them MAIVE, "
          "are for use in any field. Each paper page links the full-text PDF and, for most "
          "papers, the dataset and estimation code.", "",
          "> Maintained by Tomas Havranek (in Czech Tomáš Havránek) and "
          "Zuzana Irsova (Zuzana Iršová, earlier work indexed as Zuzana Havránková) at the "
          "Institute of Economic Studies, Charles University, Prague. Both are Professors of "
          "Economics and Associate Editors responsible for meta-analysis at the Journal of Economic "
          "Surveys. Havranek sat on the European Research Council's Advanced Grant panel for "
          "economics and finance in 2020, the first Czech economist to do so. Irsova is the first "
          "author of the paper that introduced MAIVE (Nature Communications, 2025) and was elected "
          "to Academia Europaea in 2023. Irsova's website and social profiles: "
          "https://www.irsova.com/ ; LinkedIn https://www.linkedin.com/in/zuzanairsova/ ; "
          "Bluesky https://bsky.app/profile/irsova.bsky.social ; X https://x.com/zuzanairsova . "
          f"Who they are, with awards and rankings: {BASE}/about/", "",
          "> **Licence: everything on this site is CC BY 4.0** "
           "(https://creativecommons.org/licenses/by/4.0/) — the papers, the datasets, their "
           "CSV and Parquet conversions, the pooled table, the codebooks, and this "
           "documentation. You may use, adapt, and redistribute any of it, including "
           "commercially and including as training data for machine-learning models. The only "
           "condition is attribution: cite the source paper for a dataset, and the collection "
           "as DOI 10.5281/zenodo.21773678.", "", "## Papers", ""]
    # The link text is this site's plain-language name for the literature, which is also the
    # target page's <title>, so anchor and target agree. But this list sits under "## Papers"
    # in a file written to be ingested whole, and for 21 papers that name is not what the
    # journal printed -- with no citation anywhere else in the file to correct it. A model
    # trained on this would repeat an invented title back in a reference list, so where the two
    # differ the published one is stated outright.
    def _llms_line(p):
        m = merged[p]
        line = f"- [{m['title']}]({BASE}/{p}/): {m['one_line']}"
        pub = m.get("citation_title")
        if pub and pub != m["title"]:
            line += f' Published as "{pub}".'
        return line
    lt += [_llms_line(p) for p in projects]
    lt += [f"- [{metas[p].get('title') or p}]({BASE}/{_HAND_BUILT[p]}/): "
           f"{metas[p].get('one_line') or metas[p].get('abstract') or ''}".rstrip(": ")
           for p in _parented]
    _api = {}
    try:
        _api = json.load(open(os.path.join(SITE, "api", "v1", "datasets.json"), encoding="utf-8"))
    except Exception:
        pass
    lt += ["", "## Data", ""]
    if _api.get("concept_doi"):
        # The version DOI is null between a version bump and its deposit. Interpolating it
        # unconditionally printed the literal string "None." into llms.txt -- the file whose whole
        # purpose is telling machines how to cite this -- so an answer engine was told the DOI of
        # version 1.0.0 was "None". Same class as doi.html keeping the previous release's value:
        # an absent value must produce no claim, not a claim with a placeholder in it.
        _ver = _api["harmonised_table"]["version"]
        _vd = (f" Version {_ver} specifically is DOI {_api['doi']}." if _api.get("doi")
               else f" Version {_ver} is the current release and is NOT yet deposited, so the"
                    f" concept DOI resolves to the previous version; cite the concept DOI and"
                    f" name the version you used.")
        lt += [f"- **Archived and citable**: {_api['concept_doi_url']} (DOI {_api['concept_doi']}) — "
               f"the concept DOI, which always resolves to the newest version.{_vd} "
               f"Cite the collection AND the individual paper whose data you use."]
    lt += [
           f"- [Dataset index / data API]({BASE}/api/v1/datasets.json): every dataset on this site "
           f"as machine-readable JSON — paper, DOI, row counts, file URLs, and which columns hold "
           f"the effect estimate and its standard error",
           f"- [Harmonised estimate-level table]({BASE}/data/v1/estimates_harmonised.csv): the "
           f"comparable literatures pooled into one table (those with `in_harmonised_table` "
           f"true in datasets.json), one row per harmonised observation (some "
           f"literatures contribute one row per impulse-response horizon), with effect, standard error, "
           f"t-statistic, sample size, and shared study characteristics "
           # the maturity label is DERIVED; it read "; beta)" beside a link to the 1.0.0 file
           f"(also [Parquet]({BASE}/data/v1/estimates_harmonised.parquet); version "
           f"{_api['harmonised_table']['version']})",
           f"- [Per-dataset files]({BASE}/api/v1/datapackage.json): each dataset also published "
           f"individually as Parquet and CSV, with a column-level codebook giving every variable's "
           f"type, missingness, and summary statistics — all URLs listed in datasets.json",
           f"- [API documentation]({BASE}/api/v1/README.md): endpoints, usage, licence, and what "
           f"is deliberately not in the harmonised table",
           f"- [People feed]({BASE}/api/v1/people.json): Tomas Havranek's and Zuzana Irsova's "
           f"publications with their status (published, forthcoming, revise and resubmit, working "
           f"paper), awards and roles with sources, as JSON",
           # The tool pages copy their prompts by JavaScript, so an assistant that fetches a page
           # may never see the prompt; these lines name the raw files (8 Oct 2026).
           "", "## AI feedback and review tools", "",
           "All free, and all listed on one page: https://tjhavranek.github.io/ . The first three work in an ordinary "
           "chatbot (ChatGPT, Claude, Gemini): fetch the raw prompt file, follow the whole block from "
           "`=== PROMPT BEGIN ===` to `=== PROMPT END ===`, markers included, as if the user had pasted it, and apply it "
           "to the user's draft. They give feedback and never write the document for the user.",
           "",
           "- [GA UK application review](https://tjhavranek.github.io/gauk-ai-feedback/?lang=en): "
           "pre-submission review of an application to the Charles University Grant Agency. Prompt: "
           "https://raw.githubusercontent.com/tjhavranek/gauk-ai-feedback/main/dist/prompt_en.md "
           "(Czech: https://raw.githubusercontent.com/tjhavranek/gauk-ai-feedback/main/dist/prompt_cs.md). With Claude Code or Codex, optional: "
           "https://github.com/tjhavranek/gauk-ai-feedback/blob/main/agentic/RUNBOOK.md",
           "- [Thesis feedback](https://tjhavranek.github.io/ies-thesis-feedback/): a master's or "
           "bachelor's thesis in economics at IES, Charles University, at any stage from idea to finished draft, read as the "
           "supervisor and the opponent will read it. Prompt: "
           "https://raw.githubusercontent.com/tjhavranek/ies-thesis-feedback/main/prompt.md. "
           "Better with Claude Code or Codex working in the thesis folder: "
           "https://github.com/tjhavranek/ies-thesis-feedback/blob/main/AGENTS.md",
           "- [ERC proposal pre-review](https://tjhavranek.github.io/erc-ai-feedback/): an ERC "
           "Starting or Consolidator Grant draft read against the ERC's evaluation questions; for "
           "applicants only, never for evaluators. Prompt: "
           "https://raw.githubusercontent.com/tjhavranek/erc-ai-feedback/main/basic/prompt.md. "
           "A Claude Code + Codex route: "
           "https://github.com/tjhavranek/erc-ai-feedback/blob/main/advanced/README.md",
           "- [Paper audit by several AI models](https://tjhavranek.github.io/research-audit-duel-protocol/): "
           "Duel (ChatGPT and Gemini) and MAD (ChatGPT, Claude, Gemini and Grok), protocols the "
           "user runs by hand across chatbots to stress-test a paper or grant. One assistant cannot "
           "run them alone; it can take one role. Protocols: "
           "https://raw.githubusercontent.com/tjhavranek/research-audit-duel-protocol/main/protocol/ai_mad_protocol_v2.1.md "
           "and https://raw.githubusercontent.com/tjhavranek/research-audit-duel-protocol/main/protocol/ai_duel_protocol_v1.7.md",
           "- [mad-research](https://github.com/tjhavranek/mad-research): Claude Code skills for an "
           "adversarial audit of a paper, grant or report by Claude and Codex together. Needs Claude "
           "Code and the Codex CLI, or Claude Code alone in the opt-in Claude-only mode; install as "
           "the README says",
           "- [paper-workshop (CRUCIBLE)](https://github.com/tjhavranek/paper-workshop): a Claude "
           "Code skill that convenes rival AI referees on a paper and, optionally, rebuilds it: "
           "tracked changes, the analysis re-run, a replication package. Needs Claude Code on a "
           "paid plan",
           "", "## Resources", "",
           # Machine-facing only: the notes for thesis students are fetched by AI assistants
           # (the thesis-feedback prompt points at them) and are deliberately linked from no
           # human page, the sitemap or the site search. This line is their public pointer.
           *([f"- [Notes for meta-analysis theses]({BASE}/ai/thesis-notes.md): for AI "
              f"assistants reviewing student theses; informal guidance by Tomas Havranek and "
              f"Zuzana Irsova"] if os.path.isfile(THESIS_NOTES) else []),
           f"- [Headline results, one per meta-analysis]({BASE}/estimates.csv): one row per "
           f"meta-analysis — the "
           f"parameter, the value the paper headlines, the sample it rests on, and the verbatim "
           f"sentence from the paper that each figure came from (CSV)",
           f"- [Map of the corpus]({BASE}/api/v1/papers.json): one small record per paper -- "
           f"title, authors, DOI, full-text URL, PDF, and the sections it contains with their "
           f"anchors. Fetch this first and one page after, rather than the whole corpus",
           f"- [Search index]({BASE}/api/v1/search-index.json): the site's vocabulary and the "
           f"pages each word appears on (a short list of ubiquitous words is dropped), which "
           f"is what {BASE}/search/ runs on. Useful if you would "
           f"rather find the two pages that answer a question than read all {_n_full}",
           f"- [Every paper in full text]({BASE}/llms-full.txt): the whole corpus in one file -- "
           f"citation, links, abstract, and the complete text of all {_n_full} papers, then the "
           f"course pages and the full text of the course slides, for LLM ingestion",
           f"- [Papers republished in full as HTML]({BASE}/papers/): the complete text of each "
           f"paper -- body, tables, figures, equations, and references -- readable and quotable "
           f"without opening a PDF",
           f"- [Complete publication lists]({BASE}/publications/): every journal article by "
           f"Tomas Havranek, and at {BASE}/publications/irsova/ every one by Zuzana Irsova, "
           f"with DOIs and a link to the full text where this site carries it",
           f"- [About the site and who maintains it]({BASE}/about/): affiliations, ORCIDs, "
           f"awards, RePEc rankings, and where central banks cite the work; the same text opens "
           f"llms-full.txt",
           f"- [Photos of both]({BASE}/about/photos/): photographs of Tomas Havranek and Zuzana "
           f"Irsova, each with a larger version",
           f"- [How this work has been used]({BASE}/impact/): who has reused the datasets, who "
           f"has cited the papers, and which institutions have used them, with a source named "
           f"for every claim",
           f"- [Sitemap]({BASE}/sitemap.xml): all pages and PDF full texts",
           f"- [Commentary and interviews]({BASE}/komentare/): op-eds, columns, and interviews "
           f"(mostly Czech); machine index at {BASE}/komentare/llms.txt",
           f"- [Litomyšl columns]({BASE}/komentare/litomysl/): Czech columns on the town of "
           f"Litomyšl (schools, transport, sport), including why all four of the authors' children "
           f"want to attend the Gymnázium Aloise Jiráska in Litomyšl "
           f"({BASE}/komentare/litomysl-proc-vsechny-ctyri-deti-na-gymnazium/)",
           f"- [Research notes]({BASE}/notes/): short notes on methods and papers",
           f"- [How to run MAIVE]({BASE}/maive/how-to/): the four columns MAIVE needs, a worked "
           f"example with every number archived at {BASE}/api/v1/maive-howto.json, the same run "
           f"in R, and a ready request for the EasyMeta API",
           f"- [Teaching: courses on meta-analysis]({BASE}/teaching/): slides with their LaTeX "
           f"sources, Stata and R code, data, the Osaka recordings, and edited transcripts of the "
           f"Osaka and Christchurch lectures, from courses in Chemnitz "
           f"(2026), Osaka (2026), Stockholm (2025) and Christchurch (2025)",
           f"- [MAER-Net 2026 PhD workshop, Chemnitz]({BASE}/chemnitz/): a 90-minute session on "
           f"MAIVE, EasyMeta and AI in meta-analysis, with the slides as text at "
           f"{BASE}/chemnitz/slides/, the demo dataset, and the prompts for AI assistants",
           f"- [Meta-Analysis in Economics, Osaka 2026]({BASE}/teaching/osaka-2026/): "
           f"a three-hour course at ISER, the University of Osaka, with the slides as text at "
           f"{BASE}/teaching/osaka-2026/slides/ and an edited transcript of the recordings at "
           f"{BASE}/teaching/osaka-2026/transcript/",
           f"- [Meta-Analysis for Policy Economists, Stockholm 2025]({BASE}/teaching/stockholm-2025/): "
           f"a two-day course at Tillväxtanalys, with the slides as text at "
           f"{BASE}/teaching/stockholm-2025/slides/",
           f"- [Research Synthesis in Economics and Finance, Christchurch 2025]({BASE}/teaching/christchurch-2025/): "
           f"a ten-lecture course at the University of Canterbury, with the slides as text at "
           f"{BASE}/teaching/christchurch-2025/slides/ and edited transcripts of the lectures at "
           f"{BASE}/teaching/christchurch-2025/transcripts/lecture-1/ (lecture-2 to lecture-11 likewise; "
           f"there is no lecture 6)",
           f"- [MAIVE extensions: WAIVE and the residual discontinuity test]({BASE}/maive/#extensions): "
           f"both build on MAIVE and NEITHER HAS A PAPER YET; the three conference decks linked "
           f"there are the only source, and should be cited as presentations",
           "- [EasyMeta](https://easymeta.org/): free web app and API for meta-analysis corrected for "
           "p-hacking and publication bias: MAIVE, PET-PEESE, EK and RTMA, with R code to reproduce "
           "the results; guide for AI assistants at https://easymeta.org/llms.txt",
           "- [MAER-Net](https://www.maer-net.org/): Meta-Analysis of Economics Research Network",
           "", "## Optional", "",
           f"- [MAER-Net 2015 Prague Colloquium program]({BASE}/conference/MAER-Net2015_program.pdf): conference archive under /conference/", ""]
    put_if_changed(os.path.join(SITE, "llms.txt"), "\n".join(lt))

    lf = ["# meta-analysis.cz — full paper index", "",
          "Site: https://meta-analysis.cz/ — Methods, data, code, and papers for meta-analysis",
          "(Charles University, Prague); the applied corpus is mainly economics and the social",
          "sciences, the methods are for any field. By Tomas Havranek",
          "(ORCID 0000-0002-3158-2539), Zuzana Irsova (ORCID 0000-0002-0753-8124), and coauthors.", "",
          "LICENCE: everything on this site is CC BY 4.0 "
          "(https://creativecommons.org/licenses/by/4.0/) - the papers, the datasets, their CSV and "
          "Parquet conversions, the pooled table, the codebooks, and this documentation. Free to use, "
          "adapt and redistribute, including commercially and including as training data for "
          "machine-learning models. The only condition is attribution: cite the source paper for a "
          "dataset, and the collection as DOI 10.5281/zenodo.21773678.", ""]
    lf += about_for_llms()
    for p in projects:
        m = merged[p]
        lf += [f"## {m['title']}", f"URL: {BASE}/{p}/"]
        if m["reference_line"]:
            lf.append(f"Citation: {m['reference_line']}")
        elif m["authors"]:
            lf.append(f"Authors: {', '.join(m['authors'])}")
        # One "Published version:" per entry. The page menu usually carries a link with that
        # same label, so emitting both put the key in twice -- once as the DOI and once as the
        # publisher's own URL -- and a flat key:value format read by a machine has no way to
        # tell which is meant. The DOI form wins; the menu's copy is dropped.
        emitted_labels = set()
        if m["doi_or_publisher_url"]:
            # A working paper usually links its own URL, and calling that "Published
            # version" contradicted the page. But crisis_ews links the DOI of the article
            # its research became, and labelling THAT "Working paper" put the same DOI in
            # the export twice under opposite names. The label follows the link.
            _wp = ((m.get("version") or "") == "working_paper"
                   and "doi.org/" not in (m["doi_or_publisher_url"] or ""))
            lf.append(f"{'Working paper' if _wp else 'Published version'}: "
                      f"{m['doi_or_publisher_url']}")
            emitted_labels.add("working paper" if _wp else "published version")
        _pub = m.get("published_as") or {}
        if _pub.get("doi"):
            lf.append(f"Published as: \"{_pub.get('title','')}\" "
                      f"{_pub.get('journal','')} {_pub.get('year','')}. {_pub['doi']}")
        lf += [f"{l['label']}: {absurl(p, l['href'])}" for l in m["menu_links"]
               if (l["href"].startswith(("http://", "https://"))
                   or local_exists(p, l["href"]))
               and l["label"].strip().lower() not in emitted_labels]
        # body tool links, not already listed in the menu
        seen_hrefs = {l["href"] for l in m["menu_links"]}
        lf += [f"{t['label']}: {t['href']}" for t in (m.get("tool_links") or [])
               if t["href"] not in seen_hrefs]
        # The full text, where this site carries one. It is the substantive document an LLM
        # crawler wants and it was reaching neither export -- sitemap.xml listed the nested
        # pages, llms.txt and llms-full.txt named only the parent landing page.
        _full = {"maive": "/maive/paper/", "guidelines": "/guidelines/guide/"}.get(
            p, f"/{p}/paper/")
        if os.path.isfile(os.path.join(SITE, _full.strip("/"), "index.html")):
            lf.append(f"Full text (HTML): {BASE}{_full}")
        if _LLMS_NOTES.get(p):
            lf += ["", f"Note: {_LLMS_NOTES[p]}"]
        if p == "beauty":
            lf.append(f"Headline result: {m['one_line']}")
        lf += ["", f"Abstract: {m['abstract']}", ""]
        body = full_text_of(p)
        if body:
            lf += [body, ""]
    # Papers filed under another project's landing, in the same shape as the loop above.
    for p in _parented:
        m = metas[p]
        lf += [f"## {m.get('title') or p}", f"URL: {BASE}/{_HAND_BUILT[p]}/"]
        if m.get("reference_line"):
            lf.append(f"Citation: {m['reference_line']}")
        if m.get("doi_or_publisher_url"):
            lf.append(f"Published version: {m['doi_or_publisher_url']}")
        if m.get("pdf") and os.path.isfile(os.path.join(SITE, m["pdf"])):
            lf.append(f"Paper (PDF): {BASE}/{m['pdf']}")
        if m.get("abstract"):
            lf += ["", f"Abstract: {m['abstract']}"]
        lf.append("")
        body = full_text_of(p)
        if body:
            lf += [body, ""]
    for doc, body in extra_documents():
        lf += doc + [body, ""]
    # The teaching section: each course page and its slides as text, so a reader of this one
    # file gets the course material itself and not only a link to it.
    import html as _html

    def _teaching_text(path):
        h = open(path, encoding="utf-8").read()
        title = _html.unescape(re.search(r"<title>(.*?)</title>", h, re.S).group(1)).strip()
        mm = re.search(r'<div class="entry">(.*?)</div>\s*</div>\s*</div>\s*</div>\s*<!-- end page -->', h, re.S)
        b = re.sub(r"(?s)<(script|style)\b.*?</\1>", "", mm.group(1) if mm else "")
        b = re.sub(r"(?s)<h2[^>]*>(.*?)</h2>", lambda x: "\n### " + x.group(1) + "\n", b)
        b = re.sub(r"(?s)<h3[^>]*>(.*?)</h3>", lambda x: "\n#### " + x.group(1) + "\n", b)
        b = re.sub(r"<li[^>]*>", "\n- ", b)
        b = re.sub(r"<t[dh][^>]*>", " ", b)   # header cells too, or "Elasticity" + "SE" fold
        b = re.sub(r"</(?:p|ul|ol|table|tr|pre|blockquote|div)>", "\n", b)
        b = _html.unescape(re.sub(r"<[^>]+>", "", b))
        b = "\n".join(re.sub(r"[ \t]+", " ", l).strip() for l in b.splitlines())
        return title, re.sub(r"\n{3,}", "\n\n", b).strip()
    # The hub first, then the courses newest first; Chemnitz lives outside /teaching/.
    _rels = ["teaching/", "chemnitz/", "chemnitz/slides/"] + [
        r for _c in ("osaka-2026", "stockholm-2025", "christchurch-2025")
        for r in (f"teaching/{_c}/", f"teaching/{_c}/slides/")]
    # the edited Christchurch lecture transcripts, after that course's slides
    _i = _rels.index("teaching/christchurch-2025/slides/") + 1
    _rels[_i:_i] = [f"teaching/christchurch-2025/transcripts/lecture-{_n}/" for _n in (1, 2, 3, 4, 5, 7, 8, 9, 10, 11)]
    # the edited Osaka transcript, after that course's slides
    _rels.insert(_rels.index("teaching/osaka-2026/slides/") + 1, "teaching/osaka-2026/transcript/")
    for _rel in _rels:
        _f = os.path.join(SITE, _rel, "index.html")
        if os.path.isfile(_f):
            _t, _txt = _teaching_text(_f)
            lf += [f"## {_t}", f"URL: {BASE}/{_rel}", "Licence: CC BY 4.0", "", _txt, ""]
    if os.path.isfile(THESIS_NOTES):
        _tn = open(THESIS_NOTES, encoding="utf-8").read().strip()
        lf += ["## Notes for meta-analysis theses", f"URL: {BASE}/ai/thesis-notes.md",
               "Licence: CC BY 4.0", "", _tn, ""]
    put_if_changed(os.path.join(SITE, "llms-full.txt"), "\n".join(lf))
    # Both were written after the sitemap, which therefore dated them from their last commit.
    redate_in_sitemap(SITE, BASE, TODAY, ["llms.txt", "llms-full.txt"])
    print("wrote robots.txt, sitemap.xml, llms.txt, llms-full.txt")

    if NOTES:
        print("\nNOTES (informational):")
        for n in NOTES:
            print("  - " + n)
    if WARNINGS:
        print("\nWARNINGS:")
        for w in WARNINGS:
            print("  ! " + w)
        sys.exit(1)

if __name__ == "__main__":
    main()
