"""Course-style rendering for guides (hero, modules, sticky progress TOC, takeaways, quiz,
prev/next lessons), the guides hub organised in learning paths, and one syllabus page per path."""
import json
import hashlib
import random
import re

from .md import render, inline
from .taxonomy import HUBS, HUB_ORDER, LEVELS, T, PATHS as SITE_PATHS, hub_path
from .layout import esc, SITE
from . import course as C
from . import guides as G

APPENDIX = ("faq", "sources", "ateliers-quebec", "quebec-shops", "a-valider", "for-michael")

L = {
    "fr": {"learn": "Ce que vous allez apprendre", "skills": "Compétences", "prereq": "Préalables", "none": "Aucun : on part de zéro.",
           "modules": "modules", "module": "Module", "quiz": "Vérifiez vos acquis", "quiz_d": "questions · corrigé instantané, rien n’est envoyé",
           "check": "Vérifier mes réponses", "reset": "Recommencer", "answer": "Voir la réponse", "right": "Bonne réponse", "wrong": "Pas tout à fait",
           "key": "À retenir", "progress": "Progression", "read_pct": "lu", "lesson": "Leçon", "of": "de", "path": "Parcours",
           "prev": "Leçon précédente", "next": "Leçon suivante", "voice": "Point de vue", "on_floor": "Sur le plancher",
           "start": "Commencer le parcours", "resume": "Continuer", "lessons": "leçons", "hours": "h", "min": "min",
           "syllabus": "Programme du parcours", "all_paths": "Tous les parcours", "done": "terminé", "level_all": "Tous les niveaux",
           "trade_all": "Tous les métiers", "quiz_short": "Quiz", "appendix": "Annexes"},
    "en": {"learn": "What you’ll learn", "skills": "Skills", "prereq": "Prerequisites", "none": "None: we start from scratch.",
           "modules": "modules", "module": "Module", "quiz": "Check your understanding", "quiz_d": "questions · instant feedback, nothing is sent",
           "check": "Check my answers", "reset": "Try again", "answer": "Show the answer", "right": "Correct", "wrong": "Not quite",
           "key": "Key takeaways", "progress": "Progress", "read_pct": "read", "lesson": "Lesson", "of": "of", "path": "Path",
           "prev": "Previous lesson", "next": "Next lesson", "voice": "Perspective", "on_floor": "On the floor",
           "start": "Start the path", "resume": "Continue", "lessons": "lessons", "hours": "h", "min": "min",
           "syllabus": "Path syllabus", "all_paths": "All paths", "done": "done", "level_all": "All levels",
           "trade_all": "All trades", "quiz_short": "Quiz", "appendix": "Appendix"},
}


def _lv(level, lang):
    return LEVELS.get(level, LEVELS["debutant"])[0 if lang == "fr" else 1]


def minutes(g, lang):
    w = g.words(lang) + C.words(g.id, lang)
    c = C.get(g.id)
    q = len(c[lang]["quiz"]) if c and lang in c else 0
    return max(4, round(w / 200) + (1 if q else 0))


def _fmt_dur(mins, lang):
    if mins < 60:
        return f"{mins} {L[lang]['min']}"
    h, m = divmod(mins, 60)
    return f"{h} {L[lang]['hours']} {m:02d}" if m else f"{h} {L[lang]['hours']}"


def _skills(g, n=6):
    return [t for t in g.tags[:n]]


def _quiz_html(gid, quiz, lang):
    l = L[lang]
    items = []
    for i, q in enumerate(quiz, 1):
        opts = []
        right = ""
        # Stable shuffle (same order in FR and EN, same order on every build) so the
        # right answer is not always in the same slot.
        order = list(range(len(q["opts"])))
        random.Random(int(hashlib.md5(f"{gid}-{i}".encode()).hexdigest()[:8], 16)).shuffle(order)
        for j in order:
            txt, ok = q["opts"][j]
            if ok:
                right = txt
            opts.append(f'<label class="c-opt"><input type="radio" name="{gid}-q{i}" value="{j}"{" data-ok" if ok else ""}><span>{inline(txt)}</span></label>')
        items.append(f'<li class="c-q"><fieldset><legend><span class="c-qn">{i}</span>{inline(q["q"])}</legend>{"".join(opts)}</fieldset>'
                     f'<p class="c-fb" aria-live="polite" hidden></p>'
                     f'<details class="c-why"><summary>{l["answer"]}</summary><p><strong>{inline(right)}</strong>'
                     + (f' {inline(q["why"])}' if q["why"] else "") + '</p></details></li>')
    hid = "verifiez-vos-acquis" if lang == "fr" else "check-your-understanding"
    html_ = (f'<section class="c-quiz" data-quiz aria-labelledby="{hid}"><h2 id="{hid}">{l["quiz"]}</h2>'
            f'<p class="c-quiz-d">{len(quiz)} {l["quiz_d"]}</p><ol class="c-qs">{"".join(items)}</ol>'
            f'<div class="c-quiz-bar"><button type="button" class="btn" data-quiz-check hidden>{l["check"]}</button>'
            f'<button type="button" class="btn-ghost" data-quiz-reset hidden>{l["reset"]}</button>'
            f'<p class="c-quiz-score" aria-live="polite"></p></div></section>')
    return html_, (2, hid, l["quiz"])


def _lesson_nav(g, lang):
    l = L[lang]
    ps = C.paths_for(g.id)
    idx = G.by_id()
    if ps:
        p = ps[0]
        ids = [i for i in p[9] if i in idx]
        k = ids.index(g.id)
        prev = idx[ids[k - 1]] if k > 0 else None
        nxt = idx[ids[k + 1]] if k + 1 < len(ids) else None
        crumb = (f'<a class="c-pathlink" href="{C.path_url(p, lang)}">{l["path"]} · {esc(p[5] if lang == "fr" else p[6])}</a>'
                 f'<span class="c-lesson-n">{l["lesson"]} {k + 1} {l["of"]} {len(ids)}</span>')
    else:
        same = sorted([x for x in G.registry() if x.hub == g.hub], key=lambda x: (x.order, x.title(lang).lower()))
        k = same.index(g)
        prev = same[k - 1] if k > 0 else None
        nxt = same[k + 1] if k + 1 < len(same) else None
        crumb = f'<a class="c-pathlink" href="{hub_path(g.hub, lang)}">{esc(HUBS[g.hub][2 if lang == "fr" else 3])}</a>'
    cells = []
    if prev:
        cells.append(f'<a class="c-pn c-prev" href="{prev.url(lang)}" rel="prev"><span>← {l["prev"]}</span><strong>{esc(prev.nav(lang))}</strong></a>')
    else:
        cells.append('<span class="c-pn c-empty"></span>')
    if nxt:
        cells.append(f'<a class="c-pn c-next" href="{nxt.url(lang)}" rel="next"><span>{l["next"]} →</span><strong>{esc(nxt.nav(lang))}</strong></a>')
    nav = f'<nav class="c-lessons" aria-label="{l["path"]}">{"".join(cells)}</nav>'
    return crumb, nav, ps[0] if ps else None


def guide_page(g, lang, form_newsletter):
    t, p = T[lang], SITE_PATHS[lang]
    l = L[lang]
    fr = lang == "fr"
    c = C.get(g.id)
    cl = c[lang] if c and lang in c else None
    body_html, toc = render(g.body[lang], lang)
    body_html = G._wrap_sections(body_html, lang)
    toc = list(toc)
    appendix_ids = set()
    shops_html, shops_toc = G._shops_section(g, lang)
    if shops_html:
        m = re.search(r'<section class="(?:review-box|sources)">', body_html)
        pos = m.start() if m else len(body_html)
        body_html = body_html[:pos] + shops_html + body_html[pos:]
        idx = next((i for i, (lvl, hid, txt) in enumerate(toc) if lvl == 2 and hid.startswith(("sources", "a-valider", "for-michael"))), len(toc))
        toc.insert(idx, shops_toc)
        appendix_ids.add(shops_toc[1])
    codes_keys = [x.strip() for x in g.m.get("codes", "").split(",") if x.strip()]
    if codes_keys:
        from .errorcodes import guide_section
        ec_html, ec_toc = guide_section(codes_keys, lang)
        m = re.search(r'<h2 id="(?:faq|sources)[^"]*"|<section class="(?:review-box|sources)">', body_html)
        pos = m.start() if m else len(body_html)
        body_html = body_html[:pos] + ec_html + body_html[pos:]
        idx = next((i for i, (lvl, hid, txt) in enumerate(toc) if lvl == 2 and hid.startswith(("faq", "sources", "a-valider", "for-michael"))), len(toc))
        toc.insert(idx, ec_toc)

    def is_app(hid):
        return hid in appendix_ids or hid.startswith(APPENDIX)
    # key takeaways + quiz go right before the FAQ / sources / shops appendix
    extra, extra_toc = "", []
    if cl and cl["key"]:
        kid = "a-retenir" if fr else "key-takeaways"
        extra += (f'<section class="c-key" aria-labelledby="{kid}"><h2 id="{kid}">{l["key"]}</h2><ul>'
                  + "".join(f"<li>{inline(k)}</li>" for k in cl["key"]) + "</ul></section>")
        extra_toc.append((2, kid, l["key"]))
        appendix_ids.add(kid)
    quiz_n = 0
    if cl and cl["quiz"]:
        qh, qtoc = _quiz_html(g.id, cl["quiz"], lang)
        extra += qh
        extra_toc.append(qtoc)
        appendix_ids.add(qtoc[1])
        quiz_n = len(cl["quiz"])
    if extra:
        m = re.search(r'<section class="(?:shops|sources)">|<h2 id="faq', body_html)
        pos = m.start() if m else len(body_html)
        body_html = body_html[:pos] + extra + body_html[pos:]
        first_app = next((i for i, (lvl, hid, txt) in enumerate(toc) if lvl == 2 and is_app(hid)), len(toc))
        toc[first_app:first_app] = extra_toc
    # number the modules
    mods = [(hid, txt) for lvl, hid, txt in toc if lvl == 2 and not is_app(hid)]
    num = {hid: n for n, (hid, _) in enumerate(mods, 1)}

    def number(m):
        hid = m.group(1)
        if hid in num:
            return f'<h2 id="{hid}" class="c-mod" data-mod="{num[hid]}"><span class="c-mod-n">{l["module"]} {num[hid]}</span>'
        return m.group(0)
    body_html = re.sub(r'<h2 id="([^"]+)">', number, body_html)
    overrides = dict(x.split(":", 1) for x in (y.strip() for y in g.m.get("tabs", "").split(",")) if ":" in x)
    tab_list = []
    if g.m.get("tabs", "").strip() != "off":
        body_html, tab_list = G._apply_tabs(g, lang, body_html, {k.strip(): v.strip() for k, v in overrides.items()})
    # voice block
    voice_html = ""
    vkey = c["voice"] if c else ("mechanic" if g.hub in ("process", "troubleshooting") and g.id not in ("cnc-mill", "cnc-lathe", "edm", "five-axis", "swiss-turn-mill", "milling-troubleshooting") else "machinist")
    vlabel = C.VOICES[vkey][0 if fr else 1]
    if cl and cl["intro"]:
        tips = ""
        if cl["tips"]:
            tips = (f'<div class="c-floor"><p class="c-floor-h">{l["on_floor"]}</p><ul>'
                    + "".join(f"<li>{inline(x)}</li>" for x in cl["tips"]) + "</ul></div>")
        voice_html = (f'<section class="c-voice" aria-label="{esc(C.VOICES[vkey][2 if fr else 3])}"><p class="c-voice-h">'
                      f'<span class="c-voice-ico" aria-hidden="true">{C.ICONS["usinage" if vkey == "machinist" else "atelier"]}</span>'
                      f'{esc(C.VOICES[vkey][2 if fr else 3])}</p><p class="c-voice-t">{inline(cl["intro"])}</p>{tips}</section>')
    # hero data
    mins = minutes(g, lang)
    lv = _lv(g.level, lang)
    learn = cl["learn"] if cl and cl["learn"] else [txt for _, txt in mods[:5]]
    idx = G.by_id()
    pre_ids = (c or {}).get("prereq", [])
    pre = [idx[i] for i in pre_ids if i in idx]
    pre_html = ("".join(f'<li><a href="{x.url(lang)}">{esc(x.nav(lang))}</a></li>' for x in pre)
                if pre else f"<li>{l['none']}</li>")
    skills = "".join(f'<li>{esc(s)}</li>' for s in _skills(g))
    path_crumb, lesson_nav, path = _lesson_nav(g, lang)
    crumbs = G.breadcrumbs(lang, [(t["home"], p["home"]), (t["guides"], p["guides"]),
                                  (HUBS[g.hub][2] if fr else HUBS[g.hub][3], hub_path(g.hub, lang)), (g.nav(lang), None)])
    # sticky TOC with progress
    mod_lis = "".join(f'<li><a href="#{hid}" data-toc-mod="{num[hid]}"><span class="c-tn">{num[hid]}</span><span class="c-tt">{esc(txt)}</span></a></li>' for hid, txt in mods)
    app_lis = "".join(f'<li><a href="#{hid}"><span class="c-tn" aria-hidden="true">·</span><span class="c-tt">{esc(txt)}</span></a></li>'
                      for lvl, hid, txt in toc if lvl == 2 and is_app(hid))
    toc_html = (f'<nav class="c-toc" aria-label="{t["on_page"]}" data-ctoc><details class="c-toc-d" open>'
                f'<summary><span class="c-toc-k">{t["on_page"]}</span><span class="c-toc-cur" aria-hidden="true"></span>'
                f'<span class="c-bar" aria-hidden="true"><span></span></span></summary>'
                f'<p class="c-toc-p"><span data-pct>0</span> % {l["read_pct"]} · {len(mods)} {l["modules"]}</p>'
                f'<ol class="c-toc-mods">{mod_lis}</ol>'
                + (f'<p class="c-toc-app">{l["appendix"]}</p><ol class="c-toc-apps">{app_lis}</ol>' if app_lis else "")
                + "</details></nav>")
    price_cta = ""
    if g.prices:
        price_cta = (f'<aside class="price-cta"><div><p class="price-cta-k">{"Outil CoupeFab" if fr else "CoupeFab tool"}</p>'
                     f'<p class="price-cta-t">{t["prices_cta_t"]}</p><p>{t["prices_cta_d"]}</p></div>'
                     f'<a class="btn" href="{p["prices"]}">{t["prices_cta_b"]}</a></aside>')
    rel = G.related(g)
    rel_html = (f'<section class="related"><h2>{t["related"]}</h2><div class="gcards" data-pager="24">{"".join(G.card(r, lang) for r in rel)}</div></section>'
                if rel else "")
    # schema
    url = g.url(lang)
    art = {"@context": "https://schema.org", "@type": "TechArticle" if g.hub != "shop" else "Article",
           "headline": g.title(lang), "description": g.desc(lang), "inLanguage": "fr-CA" if fr else "en-CA",
           "dateModified": g.reviewed, "datePublished": g.m.get("published", "2026-11-26"), "url": SITE + url,
           "mainEntityOfPage": SITE + url,
           "proficiencyLevel": "Beginner" if g.level == "debutant" else ("Expert" if g.level == "avance" else "Intermediate"),
           "educationalLevel": lv, "learningResourceType": "Lesson", "timeRequired": f"PT{mins}M", "teaches": learn,
           "author": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/"},
           "publisher": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/", "logo": {"@type": "ImageObject", "url": SITE + "/favicon.svg"}},
           "about": g.tags}
    if path:
        art["isPartOf"] = {"@type": "Course", "name": path[5] if fr else path[6], "url": SITE + C.path_url(path, lang),
                           "description": path[7] if fr else path[8], "provider": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/"}}
    schemas = [art]
    if g.schema.lower() == "howto":
        h = G._howto_schema(g, lang, body_html, url)
        if h:
            schemas.append(h)
    f = G._faq_schema(body_html)
    if f:
        schemas.append(f)
    ld = "".join(f'<script type="application/ld+json">{json.dumps(s, ensure_ascii=False)}</script>' for s in schemas)
    from .layout import ASSET_V
    assets = (f'<link rel="stylesheet" href="/css/guides2.css?v={ASSET_V}"><link rel="stylesheet" href="/css/course.css?v={ASSET_V}">'
              f'<script src="/js/course.js?v={ASSET_V}" defer></script>'
              + (f'<script src="/js/tabs.js?v={ASSET_V}" defer></script>' if tab_list else ""))
    meta_bits = [f'<li class="c-lvl c-lvl-{g.level}">{lv}</li>', f'<li>{_fmt_dur(mins, lang)}</li>', f'<li>{len(mods)} {l["modules"]}</li>']
    if quiz_n:
        meta_bits.append(f'<li>{l["quiz_short"]} · {quiz_n}</li>')
    meta_bits.append(f'<li>{l["voice"]} : {vlabel}</li>')
    return f"""
{assets}
<article class="guide{' has-tabs' if tab_list else ''}" data-guide="{g.id}" data-course data-level="{g.level}">
  <header class="c-hero">
    <div class="c-hero-in">
      <div class="c-hero-main">
        {crumbs}
        <p class="c-hero-path">{path_crumb}</p>
        <p class="kicker">{esc(g.kicker(lang))}</p>
        <h1>{esc(g.title(lang))}</h1>
        <p class="guide-lede">{inline(g.desc(lang))}</p>
        <ul class="c-meta">{''.join(meta_bits)}</ul>
        <p class="c-rev">{t['reviewed']} <time datetime="{g.reviewed}">{G.fmt_date(g.reviewed, lang)}</time></p>
      </div>
      <aside class="c-hero-card" aria-label="{l['learn']}">
        <p class="c-card-h">{l['learn']}</p>
        <ul class="c-learn">{''.join(f'<li>{inline(x)}</li>' for x in learn)}</ul>
        <p class="c-card-h">{l['skills']}</p>
        <ul class="c-skills">{skills}</ul>
        <p class="c-card-h">{l['prereq']}</p>
        <ul class="c-pre">{pre_html}</ul>
      </aside>
    </div>
  </header>
  <div class="c-grid">
    <aside class="c-side">{toc_html}</aside>
    <div class="prose guide-body">
{voice_html}
{body_html}
{price_cta}
{lesson_nav}
      <p class="report"><a href="{p['about']}#contact">{t['report']} →</a></p>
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


# ---------- hub + path pages ----------
def _path_stats(pth, lang):
    idx = G.by_id()
    gs = [idx[i] for i in pth[9] if i in idx]
    mins = sum(minutes(g, lang) for g in gs)
    return gs, mins


def _path_card(pth, lang):
    l = L[lang]
    fr = lang == "fr"
    gs, mins = _path_stats(pth, lang)
    lis = "".join(f'<li data-lesson="{g.id}"><a href="{g.url(lang)}">{esc(g.nav(lang))}</a></li>' for g in gs)
    more = ""
    return (f'<article class="c-path" data-trade="{pth[1]}" data-level="{pth[2]}" data-path="{pth[0]}" data-lessons="{",".join(g.id for g in gs)}">'
            f'<div class="c-path-top"><span class="c-path-ico c-t-{pth[1]}">{C.ICONS[pth[1]]}</span>'
            f'<span class="c-path-trade">{esc(C.TRADES[pth[1]][0 if fr else 1])}</span><span class="c-lvl c-lvl-{pth[2]}">{_lv(pth[2], lang)}</span></div>'
            f'<h3><a href="{C.path_url(pth, lang)}">{esc(pth[5] if fr else pth[6])}</a></h3>'
            f'<p class="c-path-d">{esc(pth[7] if fr else pth[8])}</p>'
            f'<p class="c-path-m">{len(gs)} {l["lessons"]} · {_fmt_dur(mins, lang)}</p>'
            f'<details class="c-path-x"><summary>{"Voir les leçons" if fr else "Show lessons"}</summary><ol class="c-path-l">{lis}{more}</ol></details>'
            f'<div class="c-path-prog" hidden><span class="c-bar"><span></span></span><span class="c-path-pt"></span></div>'
            f'<a class="btn c-path-go" href="{C.path_url(pth, lang)}">{l["start"]} →</a></article>')


def index_page(lang):
    t, p = T[lang], SITE_PATHS[lang]
    l = L[lang]
    fr = lang == "fr"
    reg = G.registry()
    crumbs = G.breadcrumbs(lang, [(t["home"], p["home"]), (t["guides"], None)])
    hubs_html = []
    for h in HUB_ORDER:
        gs = sorted([g for g in reg if g.hub == h], key=lambda g: (g.order, g.title(lang).lower()))
        if not gs:
            continue
        hubs_html.append(f"""
<section class="hub-sec" id="{HUBS[h][0] if fr else HUBS[h][1]}" data-hub-sec="{h}">
  <div class="hub-sec-head"><h2><a href="{hub_path(h, lang)}">{esc(HUBS[h][2 if fr else 3])}</a></h2><p>{esc(HUBS[h][4 if fr else 5])}</p></div>
  <div class="gcards" data-pager="24">{''.join(G.card(g, lang) for g in gs)}</div>
</section>""")
    chips = f'<button type="button" class="chip" aria-pressed="true" data-filter="all">{"Tout" if fr else "All"} ({len(reg)})</button>' + "".join(
        f'<button type="button" class="chip" aria-pressed="false" data-filter="{h}">{esc(HUBS[h][2 if fr else 3].split(" ")[0] if h != "software" else ("Logiciels" if fr else "Software"))} ({sum(1 for g in reg if g.hub == h)})</button>'
        for h in HUB_ORDER)
    trade_chips = (f'<button type="button" class="chip" aria-pressed="true" data-pfilter="all">{l["trade_all"]}</button>'
                   + "".join(f'<button type="button" class="chip" aria-pressed="false" data-pfilter="{k}">{esc(C.TRADES[k][0 if fr else 1])}</button>' for k in C.TRADE_ORDER))
    level_blocks = []
    for lvl in ("debutant", "intermediaire", "avance"):
        ps = [x for x in C.PATHS if x[2] == lvl]
        if not ps:
            continue
        level_blocks.append(f'<div class="c-level" data-level-block="{lvl}"><h3 class="c-level-h"><span class="c-lvl c-lvl-{lvl}">{_lv(lvl, lang)}</span>'
                            f'<span>{len(ps)} {"parcours" if fr else ("path" if len(ps) == 1 else "paths")}</span></h3>'
                            f'<div class="c-paths">{"".join(_path_card(x, lang) for x in ps)}</div></div>')
    n_lessons = len({i for x in C.PATHS for i in x[9]})
    n_quiz = sum(1 for g in reg if (C.get(g.id) or {}).get(lang, {}).get("quiz"))
    intro = ("Des cours d’atelier, pas des brochures. Chaque guide est découpé en modules, avec objectifs, astuces de plancher, exemples résolus, "
             "un quiz pour vérifier vos acquis et les sources officielles. Écrit du point de vue d’un machiniste ou d’un mécanicien d’atelier."
             if fr else
             "Shop courses, not brochures. Every guide is split into modules, with objectives, floor tips, worked examples, a quiz to check yourself "
             "and the official sources. Written from a machinist’s or shop mechanic’s point of view.")
    paths_ld = {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "item": {"@type": "Course", "name": x[5] if fr else x[6], "description": x[7] if fr else x[8],
                                                          "url": SITE + C.path_url(x, lang), "provider": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/"}}}
        for i, x in enumerate(C.PATHS)]}
    from .layout import ASSET_V
    fg = G.by_id().get("efficient-machinist")
    feat = (f'<a class="c-feat" href="{fg.url(lang)}"><span class="c-card-h">{"Nouveau cours" if fr else "New course"}</span><strong>{esc(fg.title(lang))}</strong>'
            f'<span class="c-feat-d">{esc(fg.desc(lang))}</span><span>{"Commencer" if fr else "Start"} →</span></a>') if fg else ""
    return f"""
<link rel="stylesheet" href="/css/course.css?v={ASSET_V}"><script src="/js/course.js?v={ASSET_V}" defer></script>
<div class="c-hub-hero">
  <div class="c-hero-in c-hub-in">
    <div>
      {crumbs}
      <p class="kicker">{t['guides']} · {'Apprendre le métier' if fr else 'Learn the trade'}</p>
      <h1>{'Apprendre le métier, un module à la fois' if fr else 'Learn the trade, one module at a time'}</h1>
      <p class="guide-lede">{intro}</p>
      <ul class="c-stats">
        <li><strong>{len(reg)}</strong> {'guides FR + EN' if fr else 'guides, FR + EN'}</li>
        <li><strong>{len(C.PATHS)}</strong> {'parcours' if fr else 'learning paths'}</li>
        <li><strong>{n_quiz}</strong> {'quiz' if fr else 'quizzes'}</li>
        <li><strong>3</strong> {'niveaux' if fr else 'levels'}</li>
      </ul>
      <div class="inline-search">
        <label class="vh" for="guide-filter">{t['search']}</label>
        <input type="search" id="guide-filter" placeholder="{esc(t['search_ph'])}" autocomplete="off">
      </div>
    </div>
    <div class="c-hub-side"><aside class="c-resume" data-resume hidden><p class="c-card-h">{l['resume']}</p><a href="#" class="c-resume-a"><strong></strong><span></span></a></aside>
    {feat}</div>
  </div>
</div>
<div class="page c-hub">
<section class="paths c-learning" aria-labelledby="parcours">
  <div class="c-sec-head"><h2 class="sec-h" id="parcours">{'Parcours d’apprentissage' if fr else 'Learning paths'}</h2>
  <p>{'Suivez un parcours dans l’ordre, ou piquez la leçon dont vous avez besoin. Votre progression reste sur votre appareil.' if fr else 'Follow a path in order, or grab the lesson you need. Your progress stays on your device.'}</p></div>
  <div class="chips c-pchips" role="group" aria-label="{'Filtrer par métier' if fr else 'Filter by trade'}">{trade_chips}</div>
  {''.join(level_blocks)}
</section>
<section class="c-lib" aria-labelledby="bibliotheque">
  <div class="c-sec-head"><h2 class="sec-h" id="bibliotheque">{'Toute la bibliothèque' if fr else 'The whole library'}</h2>
  <p>{n_lessons} {'leçons dans les parcours, et toutes les autres, par section.' if fr else 'lessons in the paths, plus all the others, by section.'}</p></div>
  <div class="chips" role="group" aria-label="{'Filtrer par section' if fr else 'Filter by section'}">{chips}</div>
  <p class="filter-empty" hidden>{t['no_results']}</p>
  {''.join(hubs_html)}
</section>
</div>
<script type="application/ld+json">{json.dumps(paths_ld, ensure_ascii=False)}</script>
"""


def path_page(pth, lang):
    t, p = T[lang], SITE_PATHS[lang]
    l = L[lang]
    fr = lang == "fr"
    gs, mins = _path_stats(pth, lang)
    title = pth[5] if fr else pth[6]
    desc = pth[7] if fr else pth[8]
    crumbs = G.breadcrumbs(lang, [(t["home"], p["home"]), (t["guides"], p["guides"]), (title, None)])
    rows = []
    for i, g in enumerate(gs, 1):
        cl = (C.get(g.id) or {}).get(lang)
        _, toc = render(g.body[lang], lang)
        mods = [txt for lvl, hid, txt in toc if lvl == 2 and not hid.startswith(APPENDIX)]
        learn = cl["learn"] if cl and cl["learn"] else mods[:4]
        q = len(cl["quiz"]) if cl else 0
        rows.append(f'<li class="c-syl" data-lesson="{g.id}"><div class="c-syl-n"><span>{i}</span></div><div class="c-syl-b">'
                    f'<p class="c-syl-k">{l["lesson"]} {i} · {_lv(g.level, lang)} · {_fmt_dur(minutes(g, lang), lang)} · {len(mods)} {l["modules"]}'
                    + (f' · {l["quiz_short"]}' if q else "") + '</p>'
                    f'<h3><a href="{g.url(lang)}">{esc(g.title(lang))}</a></h3><p>{esc(g.desc(lang))}</p>'
                    f'<details><summary>{l["learn"]}</summary><ul>{"".join(f"<li>{inline(x)}</li>" for x in learn)}</ul></details></div></li>')
    skills = []
    for g in gs:
        for s in g.tags[:3]:
            if s not in skills:
                skills.append(s)
    others = "".join(f'<a class="chip" href="{C.path_url(x, lang)}">{esc(x[5] if fr else x[6])}</a>' for x in C.PATHS if x is not pth)
    ld = {"@context": "https://schema.org", "@type": "Course", "name": title, "description": desc, "inLanguage": "fr-CA" if fr else "en-CA",
          "url": SITE + C.path_url(pth, lang), "educationalLevel": _lv(pth[2], lang), "isAccessibleForFree": True,
          "provider": {"@type": "Organization", "name": "CoupeFab", "url": SITE + "/"},
          "offers": {"@type": "Offer", "category": "Free", "price": 0, "priceCurrency": "CAD"},
          "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "Online", "courseWorkload": f"PT{mins}M"},
          "syllabusSections": [{"@type": "Syllabus", "name": g.title(lang), "url": SITE + g.url(lang)} for g in gs],
          "teaches": skills[:12]}
    from .layout import ASSET_V
    first = gs[0].url(lang) if gs else p["guides"]
    return f"""
<link rel="stylesheet" href="/css/course.css?v={ASSET_V}"><script src="/js/course.js?v={ASSET_V}" defer></script>
<div class="c-hub-hero c-path-hero" data-path-page="{pth[0]}" data-lessons="{",".join(g.id for g in gs)}">
  <div class="c-hero-in c-hub-in">
    <div>
      {crumbs}
      <p class="kicker"><span class="c-path-ico c-t-{pth[1]}">{C.ICONS[pth[1]]}</span> {esc(C.TRADES[pth[1]][0 if fr else 1])} · {l['path']}</p>
      <h1>{esc(title)}</h1>
      <p class="guide-lede">{esc(desc)}</p>
      <ul class="c-meta"><li class="c-lvl c-lvl-{pth[2]}">{_lv(pth[2], lang)}</li><li>{len(gs)} {l['lessons']}</li><li>{_fmt_dur(mins, lang)}</li><li>{'Gratuit · FR + EN' if fr else 'Free · FR + EN'}</li></ul>
      <p class="c-path-cta"><a class="btn" href="{first}" data-path-go>{l['start']} →</a></p>
      <div class="c-path-prog" hidden><span class="c-bar"><span></span></span><span class="c-path-pt"></span></div>
    </div>
    <aside class="c-hero-card"><p class="c-card-h">{l['skills']}</p><ul class="c-skills">{''.join(f'<li>{esc(s)}</li>' for s in skills[:14])}</ul></aside>
  </div>
</div>
<div class="page">
  <h2 class="sec-h">{l['syllabus']}</h2>
  <ol class="c-syllabus">{''.join(rows)}</ol>
  <h2 class="sec-h" style="margin-top:2.5rem">{l['all_paths']}</h2>
  <nav class="chips other-hubs" aria-label="{l['all_paths']}">{others}</nav>
</div>
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
"""


def path_entries():
    out = []
    for pth in C.PATHS:
        for lang in ("fr", "en"):
            other = "en" if lang == "fr" else "fr"
            title = pth[5] if lang == "fr" else pth[6]
            suffix = " — Parcours CoupeFab" if lang == "fr" else " — CoupeFab learning path"
            out.append((C.path_url(pth, lang), C.path_url(pth, other), lang, title + suffix, pth[7] if lang == "fr" else pth[8],
                        path_page(pth, lang), False, False))
    return out
