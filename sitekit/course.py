"""Course layer for the guides: per-guide voice, objectives, takeaways and quiz
(content/course/<guide-id>.md) plus learning paths (Débutant / Intermédiaire / Avancé, by trade).

File format (content/course/<id>.md):

    voice: machinist | mechanic
    prereq: gcode, work-offsets          (guide ids, optional)
    === fr
    intro: one first-person paragraph, shop-floor voice.
    learn:
    - objective
    key:
    - key takeaway
    tips:
    - "on the floor" tip
    quiz:
    ? Question
    - wrong answer
    + right answer
    = why (shown after checking)
    === en
    (same keys)
"""
import json
import re
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIR = ROOT / "content" / "course"

VOICES = {
    "machinist": ("machiniste", "machinist", "Le mot du machiniste", "From the machinist"),
    "mechanic": ("mécanicien d’atelier", "shop mechanic", "Le mot du mécanicien", "From the shop mechanic"),
}


def _parse_lang(block):
    d = {"intro": "", "learn": [], "key": [], "tips": [], "quiz": []}
    cur = None
    for raw in block.split("\n"):
        line = raw.rstrip()
        if not line.strip():
            continue
        m = re.match(r"^(intro|learn|key|tips|quiz):\s*(.*)$", line)
        if m:
            cur = m.group(1)
            if cur == "intro":
                d["intro"] = m.group(2).strip()
            continue
        s = line.strip()
        if cur == "intro":
            d["intro"] += " " + s
        elif cur in ("learn", "key", "tips"):
            if s.startswith("- "):
                d[cur].append(s[2:].strip())
            elif d[cur]:
                d[cur][-1] += " " + s
        elif cur == "quiz":
            if s.startswith("? "):
                d["quiz"].append({"q": s[2:].strip(), "opts": [], "why": ""})
            elif s.startswith(("- ", "+ ")) and d["quiz"]:
                d["quiz"][-1]["opts"].append((s[2:].strip(), s[0] == "+"))
            elif s.startswith("= ") and d["quiz"]:
                d["quiz"][-1]["why"] = s[2:].strip()
    for q in d["quiz"]:
        if sum(1 for _, ok in q["opts"] if ok) != 1 or len(q["opts"]) < 2:
            raise ValueError(f"quiz question needs exactly one + answer: {q['q']}")
    return d


@lru_cache(maxsize=None)
def get(gid):
    f = DIR / f"{gid}.md"
    if not f.exists():
        return None
    raw = f.read_text(encoding="utf-8")
    head, *rest = re.split(r"^=== (fr|en)\s*$", raw, flags=re.M)
    meta = {}
    for line in head.split("\n"):
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    out = {"voice": meta.get("voice", "machinist"),
           "prereq": [x.strip() for x in meta.get("prereq", "").split(",") if x.strip()]}
    for i in range(0, len(rest), 2):
        out[rest[i]] = _parse_lang(rest[i + 1])
    if out["voice"] not in VOICES:
        raise ValueError(f"{f}: unknown voice {out['voice']}")
    return out


def words(gid, lang):
    c = get(gid)
    if not c or lang not in c:
        return 0
    d = c[lang]
    txt = " ".join([d["intro"]] + d["learn"] + d["key"] + d["tips"] + [q["q"] + " " + q["why"] for q in d["quiz"]])
    return len(re.findall(r"\w+", txt))


# ---------- learning paths ----------
TRADES = {
    "usinage": ("Usinage", "Machining"),
    "decoupe": ("Plasma et découpe", "Plasma and cutting"),
    "tolerie": ("Tôlerie et pliage", "Sheet metal and bending"),
    "cao": ("CAO / FAO", "CAD / CAM"),
    "atelier": ("Atelier et maintenance", "Shop and maintenance"),
}
TRADE_ORDER = ["usinage", "decoupe", "tolerie", "cao", "atelier"]

ICONS = {
    "usinage": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M9 2h6v4l-1 2v6l-2 3-2-3V8L9 6z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M10 10l4-1.5M10 13l4-1.5" stroke="currentColor" stroke-width="1.5"/><path d="M4 21h16" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>',
    "decoupe": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 2h4v7l-2 3-2-3z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/><path d="M12 13v3" stroke="currentColor" stroke-width="2" stroke-linecap="round"/><path d="M3 20h7m4 0h7" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M12 17l-1.2 3h2.4z" fill="currentColor"/></svg>',
    "tolerie": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 17h8l8-8" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/><path d="M8 4l4 6 4-6" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M3 21h18" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"/></svg>',
    "cao": '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="4" width="18" height="12" rx="1.5" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M7 12l3-4 3 3 4-5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/><path d="M9 20h6M12 16v4" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "atelier": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.5 5.5a4 4 0 0 0-5 5L4 16l4 4 5.5-5.5a4 4 0 0 0 5-5l-2.5 2.5-2.5-.5-.5-2.5z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
}

# (id, trade, level, fr_slug, en_slug, fr_title, en_title, fr_desc, en_desc, [guide ids in order])
PATHS = [
    ("usinage-1", "usinage", "debutant", "machiniste-les-bases", "machinist-fundamentals",
     "Machiniste : les bases", "Machinist fundamentals",
     "Sécurité, maths d’atelier, lecture de plans, mesure, matières, perçage et taraudage, puis vos premiers programmes CNC avec les bons décalages.",
     "Safety, shop math, print reading, measuring, materials, drilling and tapping, then your first CNC programs with the right offsets.",
     ["safety", "shop-math", "reading-drawings-gdt", "measuring-inspection", "materials-grades", "manual-machining", "drilling-reaming", "cnc-mill", "gcode", "work-offsets"]),
    ("usinage-2", "usinage", "intermediaire", "programmer-regler-cnc", "program-and-set-up-cnc",
     "Programmer et régler une CNC", "Programming and setting up a CNC",
     "Avances et vitesses, choix des outils, montage, cycles, filetage, palpage, tournage, état de surface, tolérances, usure d’outil et dépannage. Et finir en machiniste efficace.",
     "Feeds and speeds, tool selection, workholding, canned cycles, threading, probing, turning, surface finish, tolerances, tool wear and troubleshooting. Then work like an efficient machinist.",
     ["feeds-speeds", "cutting-tools", "fixturing", "printed-fixtures", "canned-cycles", "threading", "probing", "cnc-lathe", "surface-finish", "tolerances", "tool-life", "milling-troubleshooting", "lathe-finish-chatter", "efficient-machinist"]),
    ("usinage-3", "usinage", "avance", "production-matieres-difficiles", "production-and-tough-materials",
     "Production et matières difficiles", "Production and tough materials",
     "5 axes, tour à poupée mobile, post-processeurs, traitements thermiques, inox, Inconel, 17-4 PH, électroérosion et soumissions.",
     "5-axis, Swiss-type turning, post processors, heat treatment, stainless, Inconel, 17-4 PH, EDM and quoting.",
     ["five-axis", "swiss-turn-mill", "post-processors", "mastercam-posts-lathe", "heat-treatment", "stainless-steel", "alloy-4140-4340", "ph-17-4", "inconel", "edm", "quoting"]),
    ("decoupe-1", "decoupe", "debutant", "demarrer-plasma-cnc", "start-cnc-plasma",
     "Démarrer en plasma CNC", "Getting started with CNC plasma",
     "De la sécurité au premier bon morceau : principe du plasma, DXF propre, SheetCam, consommables, entrées et perçage, kerf et chartes de coupe.",
     "From safety to the first good part: how plasma works, clean DXF, SheetCam, consumables, lead-ins and pierces, kerf and cut charts.",
     ["safety", "plasma-cutting", "dxf-best-practices", "sheetcam", "consumables", "lead-ins-pierce", "kerf", "cut-charts"]),
    ("decoupe-2", "decoupe", "intermediaire", "qualite-coupe-depannage", "cut-quality-troubleshooting",
     "Qualité de coupe et dépannage", "Cut quality and troubleshooting",
     "Scories, biseau, THC qui oscille, imbrication, laser fibre, oxycoupage et jet d’eau : diagnostiquer et choisir le bon procédé.",
     "Dross, bevel, THC hunting, nesting, fiber laser, oxyfuel and waterjet: diagnose and pick the right process.",
     ["plasma-troubleshooting", "thc-hunting", "nesting", "fiber-laser", "laser-troubleshooting", "oxyfuel", "waterjet", "plasma-bevel"]),
    ("tolerie-1", "tolerie", "debutant", "concevoir-plier-tole", "design-and-bend-sheet-metal",
     "Concevoir et plier la tôle", "Designing and bending sheet metal",
     "Calibres, règles de conception, déduction de pli et facteur K, tôlerie SOLIDWORKS, presse plieuse, tolérances, ébavurage et préparation au soudage.",
     "Gauges, design rules, bend deduction and K-factor, SOLIDWORKS sheet metal, press brake, tolerances, deburring and weld prep.",
     ["sheet-gauges", "sheet-metal-design", "bend-allowance", "solidworks-sheet-metal", "press-brake", "tolerances", "deburring", "weld-prep"]),
    ("cao-1", "cao", "debutant", "du-dessin-au-gcode", "from-drawing-to-gcode",
     "Du dessin au G-code", "From drawing to G-code",
     "BricsCAD et AutoCAD pour des DXF propres, puis Fusion, Mastercam et les post-processeurs : la chaîne complète jusqu’à la machine.",
     "BricsCAD and AutoCAD for clean DXFs, then Fusion, Mastercam and post processors: the whole chain to the machine.",
     ["bricscad", "autocad-dxf", "dxf-best-practices", "fusion-cam", "mastercam-2d", "solidworks-drawings-cam", "post-processors"]),
    ("routeur-1", "cao", "debutant", "routeur-cnc-bois-plastiques", "cnc-router-wood-plastics",
     "Routeur CNC : bois et plastiques", "CNC router: wood and plastics",
     "Le routeur, VCarve/Aspire, Grbl et UGS, avances et vitesses en charge de copeau, et comment éviter l’arrachement.",
     "The router, VCarve/Aspire, Grbl and UGS, feeds and speeds by chip load, and how to stop tear-out.",
     ["cnc-router", "vectric", "ugs-grbl", "feeds-speeds", "router-tearout"]),
    ("atelier-1", "atelier", "intermediaire", "gerer-entretenir-atelier", "run-and-maintain-a-shop",
     "Gérer et entretenir l’atelier", "Running and maintaining the shop",
     "Cadenassage, entretien préventif, réaction après une collision, achat de machine, taux horaires, soumissions, formation au Québec et méthodes de travail efficaces.",
     "Lockout, preventive maintenance, what to do after a crash, buying a machine, shop rates, quoting, training in Quebec and efficient work habits.",
     ["lockout-cadenassage", "preventive-maintenance", "alarm-crash-response", "efficient-machinist", "printed-fixtures", "buying-cnc-canada", "shop-rates-quebec", "quoting", "careers-quebec"]),
]


def path_url(p, lang):
    return f"/guides/parcours/{p[3]}/" if lang == "fr" else f"/en/guides/paths/{p[4]}/"


def paths_for(gid):
    return [p for p in PATHS if gid in p[9]]
