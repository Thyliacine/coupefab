"""Guides library: load content/guides/*.md, render guide pages, hubs, index and search index."""
import json
import re
from functools import lru_cache
from pathlib import Path

from .md import render, inline
from .taxonomy import HUBS, HUB_ORDER, SOFTWARE_GROUPS, LEVELS, T, PATHS, hub_path
from .layout import esc, SITE

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content" / "guides"
MONTHS_FR = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def fmt_date(iso, lang):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} {MONTHS_FR[m-1]} {y}" if lang == "fr" else f"{MONTHS_EN[m-1]} {d}, {y}"


class Guide:
    def __init__(self, meta, body_fr, body_en):
        self.m = meta
        self.id = meta["id"]
        self.hub = meta["hub"]
        self.group = meta.get("group", "")
        self.order = int(meta.get("order", "50"))
        self.level = meta.get("level", "debutant")
        self.schema = meta.get("schema", "Article")
        self.related_ids = [x.strip() for x in meta.get("related", "").split(",") if x.strip()]
        self.tags = [x.strip() for x in meta.get("tags", "").split(",") if x.strip()]
        self.prices = meta.get("prices", "no").lower() in ("yes", "oui", "true", "1")
        self.reviewed = meta.get("reviewed", "2026-11-26")
        self.body = {"fr": body_fr, "en": body_en}
        self.featured = meta.get("featured", "no") == "yes"

    def slug(self, lang):
        return self.m[f"{lang}_slug"]

    def url(self, lang):
        return f"/guides/{self.slug('fr')}/" if lang == "fr" else f"/en/guides/{self.slug('en')}/"

    def title(self, lang):
        return self.m[f"{lang}_title"]

    def desc(self, lang):
        return self.m[f"{lang}_desc"]

    def nav(self, lang):
        n = self.m.get("nav")
        if n and "|" in n:
            a, b = n.split("|", 1)
            return (a if lang == "fr" else b).strip()
        return self.title(lang)

    def kicker(self, lang):
        k = self.m.get("kicker")
        if k and "|" in k:
            a, b = k.split("|", 1)
            return (a if lang == "fr" else b).strip()
        return HUBS[self.hub][2 if lang == "fr" else 3]

    def words(self, lang):
        return len(re.findall(r"\w+", self.body[lang]))


def _parse(path: Path) -> Guide:
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        raise ValueError(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).split("\n"):
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    rest = m.group(2)
    parts = re.split(r"^=== (fr|en)\s*$", rest, flags=re.M)
    bodies = {}
    for i in range(1, len(parts), 2):
        bodies[parts[i]] = parts[i + 1].strip()
    for k in ("id", "hub", "fr_slug", "en_slug", "fr_title", "en_title", "fr_desc", "en_desc"):
        if k not in meta:
            raise ValueError(f"{path}: missing {k}")
    if meta["hub"] not in HUBS:
        raise ValueError(f"{path}: unknown hub {meta['hub']}")
    return Guide(meta, bodies.get("fr", ""), bodies.get("en", ""))


@lru_cache(maxsize=1)
def registry():
    guides = [_parse(p) for p in sorted(CONTENT.glob("*.md"))]
    ids = [g.id for g in guides]
    dup = {i for i in ids if ids.count(i) > 1}
    if dup:
        raise ValueError(f"duplicate guide ids: {dup}")
    _expand_wikilinks(guides)
    return guides


_WIKI = re.compile(r"\[\[([a-z0-9-]+)(?:\|([^\]]+))?\]\]")
_PENDING = {}
_SPECIAL = {"prix": ("/prix/", "/en/sheet-prices/", "comparateur de prix", "price comparison tool")}


def _expand_wikilinks(guides):
    """[[guide-id]] or [[guide-id|label]] -> markdown link in the body's language."""
    idx = {g.id: g for g in guides}
    for g in guides:
        for lang in ("fr", "en"):
            def sub(m, lang=lang, g=g):
                gid, label = m.group(1), m.group(2)
                if gid in _SPECIAL:
                    fr_u, en_u, fr_l, en_l = _SPECIAL[gid]
                    return f"[{label or (fr_l if lang == 'fr' else en_l)}]({fr_u if lang == 'fr' else en_u})"
                if gid not in idx:  # guide not written yet: plain text for now
                    print(f"warning: {g.id}: pending wikilink [[{gid}]]")
                    return label or _PENDING.get(gid, gid.replace("-", " ").title())
                o = idx[gid]
                return f"[{label or o.nav(lang)}]({o.url(lang)})"
            g.body[lang] = _WIKI.sub(sub, g.body[lang])


def by_id():
    return {g.id: g for g in registry()}


def related(g, n=6):
    idx = by_id()
    out = [idx[i] for i in g.related_ids if i in idx and i != g.id]
    for other in registry():
        if len(out) >= n:
            break
        if other.id != g.id and other not in out and (other.hub == g.hub or set(other.tags) & set(g.tags)):
            out.append(other)
    return out[:n]


def card(g, lang, compact=False):
    lv = LEVELS.get(g.level, LEVELS["debutant"])[0 if lang == "fr" else 1]
    mins = max(3, round(g.words(lang) / 210))
    meta = f'<span class="card-meta">{esc(g.kicker(lang))} · {lv} · {mins} {T[lang]["read"]}</span>'
    if compact:
        return f'<a class="gcard gcard-sm" href="{g.url(lang)}"><strong>{esc(g.title(lang))}</strong>{meta}</a>'
    return (f'<a class="gcard" href="{g.url(lang)}" data-hub="{g.hub}">{meta}<strong>{esc(g.title(lang))}</strong>'
            f'<span class="card-desc">{esc(g.desc(lang))}</span></a>')


def breadcrumbs(lang, items):
    """items: list of (label, href or None)."""
    lis, ld = [], []
    for pos, (label, href) in enumerate(items, 1):
        if href:
            lis.append(f'<li><a href="{href}">{esc(label)}</a></li>')
            ld.append({"@type": "ListItem", "position": pos, "name": label, "item": SITE + href})
        else:
            lis.append(f'<li aria-current="page">{esc(label)}</li>')
            ld.append({"@type": "ListItem", "position": pos, "name": label})
    schema = json.dumps({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": ld}, ensure_ascii=False)
    aria = "Fil d’Ariane" if lang == "fr" else "Breadcrumb"
    return f'<nav class="crumbs" aria-label="{aria}"><ol>{"".join(lis)}</ol></nav><script type="application/ld+json">{schema}</script>'


def _strip(html_text):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html_text)).strip()


def _faq_schema(body_html):
    m = re.search(r'<h2 id="faq[^"]*">.*?</h2>(.*?)(?=<h2 |\Z)', body_html, re.S)
    if not m:
        return None
    qa = re.findall(r"<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|\Z)", m.group(1), re.S)
    ents = [{"@type": "Question", "name": _strip(q), "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}} for q, a in qa if _strip(a)]
    if not ents:
        return None
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": ents}


def _step_items(fragment):
    """Top-level <li> texts. A nested list would confuse the step count, so skip those fragments."""
    if fragment.count("<li") != fragment.count("</li>") or fragment.count("<ol") or fragment.count("<ul"):
        return []
    return [_strip(s) for s in re.findall(r"<li>(.*?)</li>", fragment, re.S) if _strip(s)]


def _howto_schema(g, lang, body_html, url):
    """HowTo from the longest real procedure.

    Prefer a numbered procedure (`ol.steps`). If the guide has none with at
    least three steps, use the longest checklist: several HowTo guides are
    written as a pre-job checklist rather than a 1. 2. 3. list.
    """
    ordered = []
    for frag in re.findall(r'<ol class="steps">(.*?)</ol>', body_html, re.S):
        items = _step_items(frag)
        if len(items) >= 3:
            ordered.append(items)
    steps = max(ordered, key=len) if ordered else []
    if len(steps) < 3:
        checks = []
        for frag in re.findall(r'<ul class="checklist">(.*?)</ul>', body_html, re.S):
            items = _step_items(frag)
            if len(items) >= 3:
                checks.append(items)
        steps = max(checks, key=len) if checks else []
    if len(steps) < 3:
        return None
    out = []
    for txt in steps:
        # Split on a real sentence or a colon, not on 1.6 mm or G90.1.
        name = re.split(r"\.\s+|:\s+", txt, maxsplit=1)[0][:110]
        out.append({"@type": "HowToStep", "name": name, "text": txt})
    return {"@context": "https://schema.org", "@type": "HowTo", "name": g.title(lang), "description": g.desc(lang),
            "inLanguage": "fr-CA" if lang == "fr" else "en-CA", "step": out}


def _wrap_sections(body_html, lang):
    # Style "Sources" and "for Michaël to review" sections
    body_html = re.sub(r'(<h2 id="sources[^"]*">.*?</h2>)(.*?)(?=<h2 |\Z)',
                       r'<section class="sources">\1\2</section>', body_html, flags=re.S)
    body_html = re.sub(r'(<h2 id="(?:a-valider[^"]*|for-michael[^"]*)">.*?</h2>)(.*?)(?=<h2 |<section |\Z)',
                       r'<section class="review-box">\1\2</section>', body_html, flags=re.S)
    return body_html


_SHOPS = None


def _shops_data():
    global _SHOPS
    if _SHOPS is None:
        f = Path(__file__).resolve().parent.parent / "content" / "shops.json"
        _SHOPS = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {"shops": {}, "by_guide": {}}
    return _SHOPS


def _shops_section(g, lang):
    """'Quebec shops offering this service' block (data: content/shops.json). Returns (html, toc_entry) or ("", None)."""
    d = _shops_data()
    keys = d["by_guide"].get(g.id)
    if not keys:
        return "", None
    fr = lang == "fr"
    shops = [(k, d["shops"][k]) for k in keys]
    partners = [x for x in shops if x[1].get("partner")]
    others = sorted([x for x in shops if not x[1].get("partner")], key=lambda x: x[1]["name"].lower())
    hid = "ateliers-quebec" if fr else "quebec-shops"
    title = "Ateliers au Québec qui offrent ce service" if fr else "Quebec shops offering this service"
    cards = []
    for k, s in partners + others:
        url = s.get("urls", {}).get(g.id, s["url"])
        badge = (f' <span class="pill pill-partner">{"Partenaire" if fr else "Partner"}</span>' if s.get("partner") else "")
        host = re.sub(r"^https?://(www\.)?", "", url).split("/")[0]
        cards.append(f'<li class="shop{" shop-partner" if s.get("partner") else ""}"><div class="shop-h"><strong>{esc(s["name"])}</strong>{badge}</div>'
                     f'<p class="shop-city">{esc(s["city"])}, QC</p><p class="shop-d">{esc(s["fr" if fr else "en"])}</p>'
                     f'<a class="shop-link" href="{esc(url)}" rel="noopener" target="_blank">{esc(host)} <span aria-hidden="true">↗</span>'
                     f'<span class="vh"> {"(nouvel onglet)" if fr else "(opens in a new tab)"}</span></a></li>')
    note = []
    if partners:
        note.append("Partenaire : entreprise liée à l’équipe CoupeFab. Les autres ateliers sont listés sans frais ni ordre de préférence."
                    if fr else "Partner: a company linked to the CoupeFab team. The other shops are listed free of charge and in no order of preference.")
    else:
        note.append("Ateliers listés sans frais ni ordre de préférence (ordre alphabétique)." if fr
                    else "Shops are listed free of charge and in no order of preference (alphabetical).")
    note.append("Services vérifiés sur le site officiel de chaque atelier le 26 novembre 2026 ; confirmez capacité et délais avant de commander."
                if fr else "Services checked on each shop’s official website on November 26, 2026; confirm capacity and lead time before ordering.")
    if len(shops) < 3:
        note.append("Peu d’ateliers québécois annoncent publiquement ce service ; nous n’en listons aucun que nous n’avons pas pu vérifier."
                    if fr else "Few Quebec shops advertise this service publicly; we list none we could not verify.")
    html_ = (f'<section class="shops"><h2 id="{hid}">{title}</h2><ul class="shop-grid">{"".join(cards)}</ul>'
             f'<p class="shop-note">{" ".join(note)}</p></section>')
    return html_, (2, hid, title)


# ---------- Guide tabs (progressive enhancement: anchor nav without JS, ARIA tabs with js/tabs.js) ----------
TAB_ORDER = ["apercu", "procedure", "parametres", "codes", "depannage", "securite", "verif", "faq"]
TAB_LABELS = {
    "apercu": ("Aperçu", "Overview"), "procedure": ("Procédure", "Procedure"), "parametres": ("Paramètres", "Settings"),
    "codes": ("Codes d’erreur", "Error codes"), "depannage": ("Dépannage", "Troubleshooting"),
    "securite": ("Sécurité", "Safety"), "verif": ("Liste de vérification", "Checklist"), "faq": ("FAQ et sources", "FAQ & sources"),
}
_TAB_RULES = [
    ("faq", r"^(faq|sources|a-valider|for-michael)"),
    ("codes", r"^(codes-d-erreur|error-codes|codes-erreur|alarmes|alarms|messages-d-erreur|error-messages)"),
    ("verif", r"^(liste-de-verification|checklist|controle-avant|pre-cycle|ordering-checklist|commissioning-checklist|.*-checklist$)"),
    ("securite", r"^(securite|safety|sante-securite|health-and-safety|epi|ppe|cadenassage|lockout|risques|hazards)"),
    ("depannage", r"^(erreurs-frequentes|common-mistakes|depannage|troubleshoot|symptome|symptom|diagnostic|quick-diagnosis|problemes|problems|demarche-de-depannage)"),
    ("procedure", r"^(demarche|step-by-step|workflow|procedure|etapes|steps|routine|mise-en-service|commissioning|typical-workflow|le-deroule|the-full-run)"),
    ("parametres", r"^(parametres|reglages|settings|parameters|fiche-rapide|quick-facts|tableaux?-de|charts?|plages|ranges)"),
]


def _classify(hid, hub):
    for key, rx in _TAB_RULES:
        if re.search(rx, hid):
            return key
    return "apercu"


def _apply_tabs(g, lang, body_html, overrides):
    """Group the guide's H2 sections into tabs. Returns (html, tabs list) or (body_html, [])."""
    parts = re.split(r'(?=<section class="(?:sources|review-box|shops|ec-guide)">)|(?<!">)(?=<h2 id=")', body_html)
    pre, secs = "", []
    for part in parts:
        m = re.match(r'(?:<section class="[a-z-]+">)?<h2 id="([^"]+)"', part)
        if not m:
            if secs:
                secs[-1][1] += part
            else:
                pre += part
            continue
        secs.append([m.group(1), part])
    if len(secs) < 3:
        return body_html, []
    buckets = {k: [] for k in TAB_ORDER}
    hids = {k: [] for k in TAB_ORDER}
    for hid, html_ in secs:
        key = overrides.get(hid) or _classify(hid, g.hub)
        buckets[key].append(html_)
        hids[key].append(hid)
    used = [k for k in TAB_ORDER if buckets[k]]
    if pre.strip():
        buckets["apercu"].insert(0, pre)
        if "apercu" not in used:
            used.insert(0, "apercu")
    if len(used) < 2:
        return body_html, []
    fr = lang == "fr"
    labels = {k: TAB_LABELS[k][0 if fr else 1] for k in used}
    if g.hub == "troubleshooting" and "apercu" in labels:
        labels["apercu"] = "Diagnostic" if fr else "Diagnosis"
    nav = "".join(f'<li><a href="#t-{k}" data-tab="{k}">{esc(labels[k])}</a></li>' for k in used)
    panels = "".join(f'<section class="gtab-panel" id="t-{k}" data-tab-label="{esc(labels[k])}">{"".join(buckets[k])}</section>' for k in used)
    aria = "Sections du guide" if fr else "Guide sections"
    html_ = (f'<div class="gtabs" data-gtabs><nav class="gtabs-nav" aria-label="{aria}"><ul class="gtabs-list">{nav}</ul></nav>'
             f'<div class="gtabs-panels">{panels}</div></div>')
    return html_, [(k, labels[k], hids[k]) for k in used]


def guide_page(g, lang, form_newsletter):
    t, p = T[lang], PATHS[lang]
    body_html, toc = render(g.body[lang], lang)
    body_html = _wrap_sections(body_html, lang)
    shops_html, shops_toc = _shops_section(g, lang)
    if shops_html:
        m = re.search(r'<section class="(?:review-box|sources)">', body_html)
        pos = m.start() if m else len(body_html)
        body_html = body_html[:pos] + shops_html + body_html[pos:]
        idx = next((i for i, (lvl, hid, txt) in enumerate(toc) if lvl == 2 and (hid.startswith(("sources", "a-valider", "for-michael")))), len(toc))
        toc = list(toc)
        toc.insert(idx, shops_toc)
    codes_keys = [x.strip() for x in g.m.get("codes", "").split(",") if x.strip()]
    if codes_keys:
        from .errorcodes import guide_section
        ec_html, ec_toc = guide_section(codes_keys, lang)
        m = re.search(r'<h2 id="(?:faq|sources)[^"]*"|<section class="(?:review-box|sources)">', body_html)
        pos = m.start() if m else len(body_html)
        body_html = body_html[:pos] + ec_html + body_html[pos:]
        toc = list(toc)
        idx = next((i for i, (lvl, hid, txt) in enumerate(toc) if lvl == 2 and hid.startswith(("faq", "sources", "a-valider", "for-michael"))), len(toc))
        toc.insert(idx, ec_toc)
    overrides = dict(x.split(":", 1) for x in (y.strip() for y in g.m.get("tabs", "").split(",")) if ":" in x)
    tab_list = []
    if g.m.get("tabs", "").strip() != "off":
        body_html, tab_list = _apply_tabs(g, lang, body_html, {k.strip(): v.strip() for k, v in overrides.items()})
    url = g.url(lang)
    lv = LEVELS.get(g.level, LEVELS["debutant"])[0 if lang == "fr" else 1]
    mins = max(3, round(g.words(lang) / 210))
    crumbs = breadcrumbs(lang, [(t["home"], p["home"]), (t["guides"], p["guides"]),
                                (HUBS[g.hub][2] if lang == "fr" else HUBS[g.hub][3], hub_path(g.hub, lang)),
                                (g.nav(lang), None)])
    toc_items = [(i, txt) for lvl, i, txt in toc if lvl == 2]
    toc_html = ""
    if tab_list and len(toc_items) >= 3:
        names = dict(toc_items)
        groups = []
        for k, label, ids in tab_list:
            sub = "".join(f'<li><a href="#{i}">{esc(names[i])}</a></li>' for i in ids if i in names)
            groups.append(f'<li class="toc-tab"><a href="#t-{k}" data-tab="{k}">{esc(label)}</a>' + (f'<ol>{sub}</ol>' if sub else "") + "</li>")
        toc_html = f'<details class="toc toc-tabs" open><summary>{t["on_page"]}</summary><ol>{"".join(groups)}</ol></details>'
    elif len(toc_items) >= 3:
        lis = "".join(f'<li><a href="#{i}">{esc(txt)}</a></li>' for i, txt in toc_items)
        toc_html = (f'<details class="toc" open><summary>{t["on_page"]}</summary><ol>{lis}</ol></details>')
    rel = related(g)
    rel_html = ""
    if rel:
        rel_html = f'<section class="related"><h2>{t["related"]}</h2><div class="gcards" data-pager="24">{"".join(card(r, lang) for r in rel)}</div></section>'
    price_cta = ""
    if g.prices:
        price_cta = (f'<aside class="price-cta"><div><p class="price-cta-k">{"Outil CoupeFab" if lang == "fr" else "CoupeFab tool"}</p>'
                     f'<p class="price-cta-t">{t["prices_cta_t"]}</p><p>{t["prices_cta_d"]}</p></div>'
                     f'<a class="btn" href="{p["prices"]}">{t["prices_cta_b"]}</a></aside>')
    schemas = []
    art = {"@context": "https://schema.org", "@type": "TechArticle" if g.hub != "shop" else "Article",
           "headline": g.title(lang), "description": g.desc(lang), "inLanguage": "fr-CA" if lang == "fr" else "en-CA",
           "dateModified": g.reviewed, "datePublished": g.m.get("published", "2026-11-26"), "url": SITE + url,
           "mainEntityOfPage": SITE + url, "proficiencyLevel": "Beginner" if g.level == "debutant" else ("Expert" if g.level == "avance" else "Intermediate"),
           "author": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/favicon.svg"}},
           "about": g.tags}
    schemas.append(art)
    if g.schema.lower() == "howto":
        h = _howto_schema(g, lang, body_html, url)
        if h:
            schemas.append(h)
    f = _faq_schema(body_html)
    if f:
        schemas.append(f)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    report_href = p["about"] + "#contact"
    from .layout import ASSET_V
    assets = (f'<link rel="stylesheet" href="/css/guides2.css?v={ASSET_V}">'
              + (f'<script src="/js/tabs.js?v={ASSET_V}" defer></script>' if tab_list else ""))
    body = f"""
{assets}
{crumbs}
<article class="guide{' has-tabs' if tab_list else ''}" data-guide="{g.id}">
  <header class="guide-head">
    <p class="kicker">{esc(g.kicker(lang))}</p>
    <h1>{esc(g.title(lang))}</h1>
    <p class="guide-lede">{inline(g.desc(lang))}</p>
    <p class="guide-meta">
      <span>{t['reviewed']} <time datetime="{g.reviewed}">{fmt_date(g.reviewed, lang)}</time></span>
      <span>{mins} {t['read']}</span>
      <span>{t['level']} : {lv}</span>
    </p>
  </header>
  <div class="guide-grid">
    <aside class="guide-side">{toc_html}</aside>
    <div class="prose guide-body">
{body_html}
{price_cta}
      <p class="report"><a href="{report_href}">{t['report']} →</a></p>
    </div>
  </div>
  {rel_html}
  <section class="news-band news-band-slim">
    <div><p class="news-band-t">{t['news_t']}</p><p>{t['news_d']}</p></div>
    <p><a class="btn" href="{p['news']}">{t['news']} →</a></p>
  </section>
</article>
{ld}
"""
    return body


def hub_page(hub, lang):
    t, p = T[lang], PATHS[lang]
    fr = lang == "fr"
    title = HUBS[hub][2 if fr else 3]
    blurb = HUBS[hub][4 if fr else 5]
    gs = sorted([g for g in registry() if g.hub == hub], key=lambda g: (g.order, g.title(lang).lower()))
    crumbs = breadcrumbs(lang, [(t["home"], p["home"]), (t["guides"], p["guides"]), (title, None)])
    if hub == "software":
        sections = []
        for gid, lfr, len_ in SOFTWARE_GROUPS:
            items = [g for g in gs if g.group == gid]
            if items:
                sections.append(f'<h2 class="sec-h">{lfr if fr else len_}</h2><div class="gcards" data-pager="24">{"".join(card(g, lang) for g in items)}</div>')
        rest = [g for g in gs if g.group not in {x[0] for x in SOFTWARE_GROUPS}]
        if rest:
            sections.append(f'<div class="gcards" data-pager="24">{"".join(card(g, lang) for g in rest)}</div>')
        inner = "".join(sections)
    else:
        inner = f'<div class="gcards" data-pager="24">{"".join(card(g, lang) for g in gs)}</div>'
    if hub == "troubleshooting":
        from .errorcodes import data as _ecd, URL as _ECU
        n = len(_ecd()["codes"])
        if n:
            inner = (f'<aside class="price-cta ec-hub-cta" style="margin:0 0 1.5rem"><div><p class="price-cta-k">{"Référence" if fr else "Reference"}</p>'
                     f'<p class="price-cta-t">{"Chercher un code d’erreur ou une alarme" if fr else "Look up an error code or alarm"}</p>'
                     f'<p>{n} {"codes tirés des manuels officiels : Haas, Siemens, FANUC, Hypertherm, ESAB, Lincoln, Grbl…" if fr else "codes from official manuals: Haas, Siemens, FANUC, Hypertherm, ESAB, Lincoln, Grbl…"}</p></div>'
                     f'<a class="btn" href="{_ECU[lang]}">{"Ouvrir la recherche de codes" if fr else "Open code lookup"}</a></aside>') + inner
    others = "".join(f'<a class="chip" href="{hub_path(h, lang)}">{esc(HUBS[h][2 if fr else 3])}</a>' for h in HUB_ORDER if h != hub)
    items_ld = [{"@type": "ListItem", "position": i + 1, "url": SITE + g.url(lang), "name": g.title(lang)} for i, g in enumerate(gs)]
    ld = json.dumps({"@context": "https://schema.org", "@type": "CollectionPage", "name": title, "description": blurb,
                     "inLanguage": "fr-CA" if fr else "en-CA", "mainEntity": {"@type": "ItemList", "itemListElement": items_ld}}, ensure_ascii=False)
    return f"""
<div class="page">
{crumbs}
<header class="page-head">
  <p class="kicker">{t['guides']} · {len(gs)}</p>
  <h1>{esc(title)}</h1>
  <p class="lede">{esc(blurb)}</p>
</header>
{inner}
<nav class="chips other-hubs" aria-label="{'Autres sections' if fr else 'Other sections'}">{others}</nav>
</div>
<script type="application/ld+json">{ld}</script>
"""


START_PATHS = {
    "fr": [
        ("Débuter en plasma CNC", ["plasma-cutting", "dxf-best-practices", "sheetcam", "lead-ins-pierce", "kerf", "plasma-troubleshooting"]),
        ("Concevoir de la tôle qui se plie bien", ["solidworks-sheet-metal", "bend-allowance", "press-brake", "tolerances"]),
        ("Fraiseuse et tour : premiers programmes", ["gcode", "work-offsets", "feeds-speeds", "mastercam-2d", "milling-troubleshooting"]),
    ],
    "en": [
        ("Getting started with CNC plasma", ["plasma-cutting", "dxf-best-practices", "sheetcam", "lead-ins-pierce", "kerf", "plasma-troubleshooting"]),
        ("Designing sheet metal that bends right", ["solidworks-sheet-metal", "bend-allowance", "press-brake", "tolerances"]),
        ("Mill and lathe: first programs", ["gcode", "work-offsets", "feeds-speeds", "mastercam-2d", "milling-troubleshooting"]),
    ],
}


def index_page(lang):
    t, p = T[lang], PATHS[lang]
    fr = lang == "fr"
    reg = registry()
    idx = by_id()
    crumbs = breadcrumbs(lang, [(t["home"], p["home"]), (t["guides"], None)])
    paths_html = []
    for name, ids in START_PATHS[lang]:
        steps = [idx[i] for i in ids if i in idx]
        if len(steps) < 2:
            continue
        lis = "".join(f'<li><a href="{g.url(lang)}">{esc(g.nav(lang))}</a></li>' for g in steps)
        paths_html.append(f'<div class="path"><p class="path-t">{esc(name)}</p><ol>{lis}</ol></div>')
    hubs_html = []
    for h in HUB_ORDER:
        gs = sorted([g for g in reg if g.hub == h], key=lambda g: (g.order, g.title(lang).lower()))
        if not gs:
            continue
        hubs_html.append(f"""
<section class="hub-sec" id="{HUBS[h][0] if fr else HUBS[h][1]}" data-hub-sec="{h}">
  <div class="hub-sec-head"><h2><a href="{hub_path(h, lang)}">{esc(HUBS[h][2 if fr else 3])}</a></h2><p>{esc(HUBS[h][4 if fr else 5])}</p></div>
  <div class="gcards" data-pager="24">{''.join(card(g, lang) for g in gs)}</div>
</section>""")
    chips = f'<button type="button" class="chip" aria-pressed="true" data-filter="all">{"Tout" if fr else "All"} ({len(reg)})</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-filter="{h}">{esc(HUBS[h][2 if fr else 3].split(" ")[0] if h != "software" else ("Logiciels" if fr else "Software"))} ({sum(1 for g in reg if g.hub == h)})</button>'
        for h in HUB_ORDER)
    intro = ("Des guides pratiques, pas des brochures : étapes, tableaux, listes de vérification, erreurs fréquentes et FAQ. "
             "Chaque chiffre renvoie à une documentation officielle ou à une charte de fabricant."
             if fr else
             "Practical guides, not brochures: steps, tables, checklists, common mistakes and FAQs. Every number points to official documentation or a manufacturer chart.")
    return f"""
<div class="page">
{crumbs}
<header class="page-head">
  <p class="kicker">{t['guides']} · {len(reg)} {'guides FR + EN' if fr else 'guides, FR + EN'}</p>
  <h1>{'Bibliothèque de guides CNC' if fr else 'CNC guide library'}</h1>
  <p class="lede">{intro}</p>
  <div class="inline-search">
    <label class="vh" for="guide-filter">{t['search']}</label>
    <input type="search" id="guide-filter" placeholder="{esc(t['search_ph'])}" autocomplete="off">
  </div>
  <div class="chips" role="group" aria-label="{'Filtrer par section' if fr else 'Filter by section'}">{chips}</div>
</header>
<section class="paths" aria-label="{'Parcours suggérés' if fr else 'Suggested paths'}">
  <h2 class="sec-h">{'Par où commencer' if fr else 'Where to start'}</h2>
  <div class="paths-grid">{''.join(paths_html)}</div>
</section>
<p class="filter-empty" hidden>{t['no_results']}</p>
{''.join(hubs_html)}
</div>
"""


def search_index(lang):
    out = []
    for g in registry():
        _, toc = render(g.body[lang], lang)
        heads = " · ".join(txt for lvl, _, txt in toc if lvl == 2 and not txt.lower().startswith(("sources", "à valider", "for michaël")))
        out.append({"t": g.title(lang), "d": g.desc(lang), "u": g.url(lang), "h": heads,
                    "c": HUBS[g.hub][2 if lang == "fr" else 3], "k": " ".join(g.tags)})
    # non-guide destinations
    p = PATHS[lang]
    if lang == "fr":
        out += [
            {"t": "Prix des tôles et des métaux", "d": "Comparateur des prix publiés : tôle, plaque, barre, tube. Meilleur prix par spécification.", "u": p["prices"], "h": "", "c": "Outil", "k": "prix acier inox aluminium tôle plaque fournisseur"},
            {"t": "Occasions Québec", "d": "Digest d’équipements CNC et de fabrication usagés au Québec.", "u": p["used"], "h": "", "c": "Outil", "k": "usagé occasion table plasma kijiji encan"},
        ]
    else:
        out += [
            {"t": "Sheet-metal and metal prices", "d": "Published price comparison: sheet, plate, bar, tube. Best price per spec.", "u": p["prices"], "h": "", "c": "Tool", "k": "price steel stainless aluminum sheet plate supplier"},
            {"t": "Used equipment in Quebec", "d": "Digest of used CNC and fab equipment in Quebec.", "u": p["used"], "h": "", "c": "Tool", "k": "used plasma table auction"},
        ]
    from .errorcodes import search_entries
    out += search_entries(lang)
    return out


def write_search_indexes():
    for lang, dest in (("fr", ROOT / "guides" / "recherche.json"), ("en", ROOT / "en" / "guides" / "search.json")):
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(json.dumps(search_index(lang), ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
