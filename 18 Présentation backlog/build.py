"""Présentation animée du backlog à la classe (séance 04, 17/12/2026).

Site d'une seule page, en HTML/CSS/JS sans dépendance, généré à partir des données de « 16 Backlog/build.py » :
rien n'est ressaisi à la main, donc si le backlog change, relancer ce script suffit.

Usage : python build.py  →  index.html (double-clic pour l'ouvrir)
                          + « Présentation backlog IKEA.pdf » (secours, une slide par page, sans animation)

Pendant l'oral : molette ou flèches pour passer d'une slide à l'autre, F plein écran, N notes,
clic sur une fonctionnalité pour ouvrir sa fiche (Échap pour fermer, ← → pour passer à la suivante).
"""
import base64
import html
import importlib.util
import json
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
NOM = "Présentation backlog IKEA"
PDF_BACKLOG = "https://github.com/eliotthaudiquert-ctrl/ikeastre/blob/main/16%20Backlog/Backlog%20IKEA.pdf"

spec = importlib.util.spec_from_file_location("backlog", RACINE / "16 Backlog" / "build.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

e = html.escape
LOGO = "data:image/png;base64," + base64.b64encode((RACINE / "assets" / "ikea-logo.png").read_bytes()).decode()
PRIOS = ["Must", "Should", "Could"]
PAR_PRIO = {p: [f for f in B.F if f["prio"] == p] for p in PRIOS}
NB_US = sum(len(f["us"]) for f in B.F)
REF_NOMS = {r: n for r, n, _ in B.REFS}
POUR = ["Perceptible", "Utilisable", "Compréhensible", "Robuste"]


# ---------- mise en forme des textes du backlog ----------

def afin(us):
    """« … afin de vérifier que … » → « vérifier que … »"""
    m = re.search(r"afin (?:de |d')(.+?)\.?$", us)
    return m.group(1).replace(" et de ", " et ") if m else us


def gherkin(ca):
    m = re.match(r"Étant donné (?:que |qu')(.+?), quand (.+?), alors (.+)$", ca)
    return list(m.groups()) if m else None


def us_html(us):
    us = e(us)
    for k in ("En tant que", "je veux", "afin de", "afin d'"):
        k2 = e(k)
        if k2 in us:
            us = us.replace(k2, f"<b>{k2}</b>", 1)
    return us


def a11y_html(t):
    t = e(t)
    for p in POUR:
        t = t.replace(p + " :", f"<b>{p} :</b>")
    return t


def gk_html(ca, base=0):
    g = gherkin(ca)
    if not g:
        return f'<p class="gk-brut">{e(ca)}</p>'
    lignes = zip(("Étant donné que", "Quand", "Alors"), g)
    return '<div class="gk">' + "".join(
        f'<div class="gk-l r r-l" style="--d:{base + 180 * k}ms"><b>{m}</b><span>{e(t)}</span></div>'
        for k, (m, t) in enumerate(lignes)) + "</div>"


def donnees_js():
    """Les fonctionnalités, prêtes à afficher dans la fiche latérale."""
    out = []
    for f in B.F:
        out.append(dict(
            id=f["id"], nom=f["nom"], prio=f["prio"], refs=f["refs"], valeur=f["valeur"], effort=f["effort"],
            refsNoms=[f"{r} · {REF_NOMS[r]}" for r in (x.strip() for x in f["refs"].split("·")) if r in REF_NOMS],
            us=[dict(us=us_html(u), g=gherkin(c), brut=c) for u, c in f["us"]],
            a11y=a11y_html(f["a11y"]), why=f["why"], manque=f["manque"]))
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\/")


# ---------- briques de page ----------

def sec(ident, label, contenu, cls="", notes=""):
    n = f'<p class="notes">{e(notes)}</p>' if notes else ""
    return (f'<section class="s {cls}" id="{ident}" data-label="{e(label)}" aria-label="{e(label)}">'
            f'<div class="wrap">{contenu}</div>{n}</section>')


def titre(num, sur, h, base=0):
    return (f'<p class="sur r" style="--d:{base}ms"><span class="num">{num}</span>{e(sur)}</p>'
            f'<h2 class="h r" style="--d:{base + 90}ms">{h}</h2>')


def tag(p):
    return f'<span class="tag {p}">{p}</span>'


SVG_PLUS = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5h2v6h6v2h-6v6h-2v-6H5v-2h6z"/></svg>'
SVG_FLECHE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.3 5.3 19 11l.7.7-.7.7-5.7 5.6-1.4-1.4 3.3-3.3H5v-2h10.2L12 8.1z"/></svg>'
SVG_LOUPE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3a7 7 0 0 1 5.6 11.2l5.1 5.1-1.4 1.4-5.1-5.1A7 7 0 1 1 10 3zm0 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10z"/></svg>'
SVG_ECRAN = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6v2H6v4H4zm10 0h6v6h-2V6h-4zM4 14h2v4h4v2H4zm14 0h2v6h-6v-2h4z"/></svg>'


def carte(f, k):
    return (f'<button class="card r r-s {f["prio"]}" style="--d:{120 + 45 * k}ms" data-id="{f["id"]}" data-prio="{f["prio"]}" '
            f'data-txt="{e((f["id"] + " " + f["nom"] + " " + f["refs"] + " " + " ".join(u for u, _ in f["us"])).lower())}" '
            f'aria-label="{e(f["id"] + " " + f["nom"] + ", " + f["prio"])} : ouvrir la fiche">'
            f'<span class="card-top"><span class="card-id">{f["id"]}</span>{tag(f["prio"])}</span>'
            f'<span class="card-bas"><span class="card-nom">{e(f["nom"])}</span>'
            f'<span class="card-meta"><span>Valeur {f["valeur"].lower()} · effort {f["effort"].lower()}</span>'
            f'<span class="rond">{SVG_PLUS}</span></span></span></button>')


def zoom(fid, num, notes):
    f = next(x for x in B.F if x["id"] == fid)
    blocs = ""
    d = 300
    for k, (u, c) in enumerate(f["us"], 1):
        blocs += (f'<div class="usb"><p class="usl r" style="--d:{d}ms"><span class="usid">US {fid}.{k}</span>{us_html(u)}</p>'
                  f'{gk_html(c, d + 200)}</div>')
        d += 700
    cote = (f'<div class="info r r-r" style="--d:350ms"><h5>Pourquoi {f["prio"]}</h5><p>{e(f["why"])}</p></div>'
            f'<div class="info r r-r" style="--d:500ms"><h5>Accessibilité · POUR</h5><p>{a11y_html(f["a11y"])}</p></div>'
            f'<div class="info rouge r r-r" style="--d:650ms"><h5>À vérifier</h5><p>{e(f["manque"])}</p></div>'
            f'<p class="refs r" style="--d:800ms">Répond à : {e(f["refs"])}</p>')
    return sec(f"zoom-{fid.lower()}", f"Zoom {fid}",
               titre(num, "Zoom sur une fonctionnalité", f'{fid} · {e(f["nom"])} {tag(f["prio"])}')
               + f'<div class="zoom"><div>{blocs}</div><aside class="cote">{cote}</aside></div>', "zm", notes)


# ---------- les slides ----------

def sections():
    s = []

    # 1. Ouverture
    mots = "Le backlog fonctionnel du pilote 2028".split()
    h1 = "".join(f'<span class="m"><span style="--d:{250 + 70 * k}ms">{e(w)}</span></span> ' for k, w in enumerate(mots))
    s.append(f'''<section class="s hero" id="ouverture" data-label="Ouverture" aria-label="Ouverture">
<div class="ovale" aria-hidden="true"></div>
<div class="wrap">
<p class="pill-jaune r" style="--d:100ms">Cadrage stratégique &amp; roadmap · Séance 04</p>
<h1>{h1}</h1>
<p class="lead r" style="--d:900ms">Trois IKEA Compact (Limoges, Le Mans, Angers) et une cible, « Premier chez-moi » : les 18-25 ans qui s'installent.</p>
<div class="hero-bas r" style="--d:1100ms"><span><b>Équipe IKÉASTRE</b> · Loris · Tobias · Eliott</span><span>B3 Chef de projet digital &amp; IA · Ynov · 17/12/2026</span></div>
</div>
<button class="scroll-hint" data-go="next" aria-label="Slide suivante"><span></span></button>
</section>''')

    # 2. Chiffres
    chiffres = [(len(B.F), "fonctionnalités"), (NB_US, "user stories"), (NB_US, "critères d'acceptation"), (len(B.WONT), "éléments écartés")]
    kpis = "".join(f'<div class="kpi r" style="--d:{250 + 110 * k}ms"><b data-count="{n}">{n}</b><span>{e(t)}</span></div>'
                   for k, (n, t) in enumerate(chiffres))
    barre = "".join(f'<div class="seg {p}" style="--f:{len(PAR_PRIO[p])};--d:{700 + 150 * k}ms"><b>{len(PAR_PRIO[p])}</b>{p}</div>'
                    for k, p in enumerate(PRIOS))
    s.append(sec("chiffres", "Le backlog en chiffres",
                 titre("00", "Vue d'ensemble", "Le backlog en quatre chiffres")
                 + f'<div class="kpis">{kpis}</div><div class="barre r" style="--d:650ms">{barre}</div>'
                 + '<p class="note r" style="--d:1200ms">Chaque fonctionnalité renvoie à un besoin ou un objectif de la note de cadrage V1. '
                   "Chaque user story a au moins un critère « Étant donné que… Quand… Alors… » et des critères d'accessibilité.</p>",
                 notes="On part de la note de cadrage, on n'ajoute rien qui n'y soit pas."))

    # 3. Point de départ
    def refs(prefix, base):
        items = [(r, n) for r, n, _ in B.REFS if r.startswith(prefix)]
        return "".join(f'<li class="r r-l" style="--d:{base + 90 * k}ms"><span class="rid">{r}</span>{e(n)}</li>'
                       for k, (r, n) in enumerate(items))
    s.append(sec("depart", "Le point de départ",
                 titre("01", "Le point de départ", "On part de la note de cadrage")
                 + '<div class="deux">'
                 f'<div class="colonne"><h3 class="r" style="--d:200ms">4 besoins de la cible</h3><ul class="refl">{refs("B", 300)}</ul></div>'
                 f'<div class="colonne"><h3 class="r" style="--d:350ms">4 objectifs du pilote</h3><ul class="refl">{refs("O", 450)}</ul>'
                 f'<h3 class="rouge r" style="--d:850ms">1 condition du commanditaire</h3><ul class="refl">{refs("C", 950)}</ul></div></div>',
                 notes="Les codes B, O et C servent à la traçabilité : on les retrouve sur chaque fonctionnalité."))

    # 4. Méthode
    etapes = [("Fonctionnalité", "Ce que le pilote doit offrir, rattachée à un besoin (B) ou un objectif (O)."),
              ("User story", "En tant que… je veux… afin de…"),
              ("Critère d'acceptation", "Étant donné que… Quand… Alors…, au moins un par user story."),
              ("Accessibilité", "Principes POUR, critères WCAG 2.2 et RGAA."),
              ("Priorité", "MoSCoW, croisé avec la valeur et l'effort.")]
    et = "".join(f'<div class="et r" style="--d:{350 + 160 * k}ms"><span class="et-n">{k}</span><b>{e(t)}</b><p>{e(d)}</p></div>'
                 for k, (t, d) in enumerate(etapes, 1))
    s.append(sec("methode", "La méthode",
                 titre("02", "La méthode", "Comment on l'a construit")
                 + f'<div class="etapes"><div class="ligne" aria-hidden="true"></div>{et}</div>'
                 + '<div class="regles">' + "".join(
                     f'<div class="rg r" style="--d:{1200 + 120 * k}ms"><span class="tag {p.replace(chr(39), "")}">{p}</span><p>{e(B.PRIO[p])}</p></div>'
                     for k, p in enumerate(PRIOS + ["Won't"])) + "</div>",
                 notes="Les priorités ne retirent rien au pilote 2028 : elles fixent l'ordre de conception."))

    # 5. Explorateur
    puces = ['<button class="chip-f on" data-f="tous" aria-pressed="true">Tout <span>15</span></button>'] + [
        f'<button class="chip-f" data-f="{p}" aria-pressed="false">{p} <span>{len(PAR_PRIO[p])}</span></button>' for p in PRIOS]
    s.append(sec("backlog", "Le backlog",
                 titre("03", "Le backlog", "15 fonctionnalités, classées par priorité")
                 + '<div class="outils r" style="--d:200ms">'
                 f'<label class="recherche">{SVG_LOUPE}<input type="search" id="q" placeholder="Rechercher une fonctionnalité, un besoin (B1), un objectif (O2)…" aria-label="Rechercher dans le backlog"></label>'
                 f'<div class="chips" role="group" aria-label="Filtrer par priorité">{"".join(puces)}</div></div>'
                 + '<div class="cards" id="cards">' + "".join(carte(f, k) for k, f in enumerate(B.F)) + "</div>"
                 + '<p class="vide" id="vide" hidden>Aucune fonctionnalité ne correspond.</p>',
                 "explorer", "Cliquer sur une carte pour ouvrir sa fiche complète : user stories, critères, accessibilité, justification."))

    # 6-7. Zooms
    s.append(zoom("F01", "04", "Le cœur de la proposition : c'est la brique digitale validée le 14/12."))
    s.append(zoom("F10", "05", "Sans ce code, on ne peut pas mesurer l'objectif marketing de 25 %."))

    # 8. Valeur / effort
    efforts = ["Faible", "Moyen", "Fort"]
    g = '<div class="mat"><div></div>' + "".join(
        f'<div class="ax r" style="--d:{200 + 80 * k}ms">Effort {x.lower()}</div>' for k, x in enumerate(efforts))
    n = 0
    for v in ["Forte", "Moyenne"]:
        g += f'<div class="ax v r r-l" style="--d:300ms">Valeur {v.lower()}</div>'
        for x in efforts:
            fs = [f for f in B.F if f["valeur"] == v and f["effort"] == x]
            g += '<div class="case">'
            for f in fs:
                g += (f'<button class="mchip {f["prio"]} r r-s" style="--d:{400 + 70 * n}ms" data-open="{f["id"]}">'
                      f'<b>{f["id"]}</b><small>{e(f["nom"])}</small></button>')
                n += 1
            g += "</div>"
    g += "</div>"
    s.append(sec("valeur-effort", "Valeur et effort",
                 titre("06", "La priorisation", "Valeur et effort : presque tous les Must sont rapides à faire") + g
                 + '<p class="legende r" style="--d:1500ms">' + "".join(tag(p) for p in PRIOS) + "<span>Cliquer sur une fonctionnalité pour l'ouvrir</span></p>",
                 "mt"))

    # 9. Won't
    s.append(sec("wont", "Won't",
                 titre("07", "La priorisation", "Won't : ce qu'on a écarté, et pourquoi")
                 + '<div class="wont">' + "".join(
                     f'<div class="w r" style="--d:{250 + 130 * k}ms"><h4><span>{e(a)}</span></h4><p>{e(b)}</p></div>'
                     for k, (a, b) in enumerate(B.WONT)) + "</div>",
                 notes="Tout vient d'arbitrages de la note de cadrage, aucun choix nouveau ici."))

    # 10. Accessibilité
    pour = {m: [] for m in POUR}
    for f in B.F:
        morceaux = re.split(r"(Perceptible|Utilisable|Compréhensible|Robuste) : ", f["a11y"])
        for m, txt in zip(morceaux[1::2], morceaux[2::2]):
            pour[m].append((f["id"], txt.strip().rstrip(";").strip()))
    blocs = ""
    for k, (m, ex) in enumerate(pour.items()):
        if not ex:
            continue
        ex.sort(key=lambda x: len(x[1]))
        fid, txt = next((x for x in ex if len(x[1]) > 60), ex[0])
        blocs += (f'<div class="pour-c r" style="--d:{250 + 150 * k}ms"><span class="lettre" style="--d:{350 + 150 * k}ms">{m[0]}</span>'
                  f'<h4>{m}</h4><p>{e(txt[0].upper() + txt[1:])}</p>'
                  f'<p class="refs">Exemple : {fid} · présent sur {len(ex)} fonctionnalité{"s" if len(ex) > 1 else ""}</p></div>')
    s.append(sec("accessibilite", "Accessibilité",
                 titre("08", "Accessibilité", "L'accessibilité est écrite dans chaque fonctionnalité")
                 + f'<div class="pour">{blocs}</div>'
                 + "<p class=\"note r\" style=\"--d:1000ms\">Référentiels : WCAG 2.2 (W3C) et RGAA 4.1.2. Chaque critère cite le numéro WCAG qu'il vérifie. "
                   "Cette présentation elle-même coupe ses animations si l'ordinateur demande moins de mouvement.</p>"))

    # 11. Traçabilité
    cols = [r for r, _, _ in B.REFS]
    t = '<table class="tr r" style="--d:200ms"><thead><tr><th class="l" scope="col">Fonctionnalité</th>' + "".join(
        f'<th scope="col" data-c="{c}"><span class="tip">{e(REF_NOMS[c])}</span>{c}</th>' for c in cols) + "</tr></thead><tbody>"
    for i, f in enumerate(B.F):
        rs = [x.strip() for x in f["refs"].split("·")]
        t += (f'<tr data-open="{f["id"]}"><th class="l" scope="row">{tag(f["prio"])}<b>{f["id"]}</b> {e(f["nom"])}</th>'
              + "".join(f'<td data-c="{c}">' + (f'<i style="--d:{350 + 40 * i}ms" aria-label="oui"></i>' if c in rs else "") + "</td>"
                        for c in cols) + "</tr>")
    t += "</tbody></table>"
    s.append(sec("tracabilite", "Traçabilité",
                 titre("09", "Traçabilité", "Chaque besoin et chaque objectif est couvert") + t, "trs",
                 "Pas de colonne vide : aucun besoin ni objectif de la note n'est oublié. Survoler un code pour voir son intitulé."))

    # 12. Hypothèses
    hyp = [x for k, x in B.HYPOTHESES if k == "Hypothèse"]
    man = [x for k, x in B.HYPOTHESES if k != "Hypothèse"]
    s.append(sec("hypotheses", "Hypothèses",
                 titre("10", "Hypothèses", "Ce qu'il reste à vérifier")
                 + '<div class="deux"><div class="colonne"><h3 class="r" style="--d:200ms">Hypothèses à tester en 2027</h3><ul class="hl">'
                 + "".join(f'<li class="r r-l" style="--d:{300 + 100 * k}ms">{e(x)}</li>' for k, x in enumerate(hyp))
                 + '</ul></div><div class="colonne"><h3 class="rouge r" style="--d:250ms">Informations manquantes</h3><ul class="hl man">'
                 + "".join(f'<li class="r r-r" style="--d:{350 + 100 * k}ms">{e(x)}</li>' for k, x in enumerate(man))
                 + "</ul></div></div>"))

    # 13. Fin
    s.append(f'''<section class="s hero fin" id="fin" data-label="Questions" aria-label="Questions">
<div class="ovale" aria-hidden="true"></div>
<div class="wrap">
<h1><span class="m"><span style="--d:150ms">Merci.</span></span><br><span class="m"><span style="--d:300ms">Des questions ?</span></span></h1>
<p class="lead r" style="--d:600ms">Prochaine étape : valider les priorités à trois, puis la matrice de traçabilité (séance 05).</p>
<div class="boutons r" style="--d:800ms">
<button class="btn jaune" data-go="#backlog">Revoir le backlog {SVG_FLECHE}</button>
<a class="btn contour" href="{PDF_BACKLOG}" target="_blank" rel="noopener">Backlog complet (PDF)</a>
</div>
<p class="mention r" style="--d:1000ms">Concept académique indépendant, non affilié à IKEA. Usage de l'IA : présentation générée avec Claude à partir du backlog de l'équipe ;
contenu, priorités et relecture par l'équipe.</p>
</div></section>''')
    return s


# ---------- style ----------

CSS = r"""
:root{
  --bleu:#0058a3;--bleu-f:#004f93;--jaune:#ffda1a;--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;
  --rouge:#cc0008;--bleuc:#dbe8f5;--ease:cubic-bezier(.2,.8,.2,1);--ease-ikea:cubic-bezier(.4,0,.4,1);--hd:4.2rem}
*{box-sizing:border-box;margin:0;padding:0}
html{font-size:calc(min(1.25vw,2.2222vh));scroll-snap-type:y mandatory;scroll-behavior:smooth;overflow-y:scroll;scrollbar-width:none}
html::-webkit-scrollbar{display:none}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#fff;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
:focus-visible{outline:.18rem solid var(--bleu);outline-offset:.18rem;border-radius:.3rem}

/* ----- en-tête façon site IKEA ----- */
.hd{position:fixed;inset:0 0 auto 0;height:var(--hd);z-index:50;display:flex;align-items:center;gap:2.2rem;padding:0 3.5rem;
  background:rgba(255,255,255,.92);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid transparent;transition:border-color .3s,background .3s,transform .5s var(--ease)}
.hd.trait{border-color:var(--filet)}
.hd.cache{transform:translateY(-100%)}
.hd img{height:1.9rem;display:block}
.hd nav{display:flex;gap:1.6rem;font-size:.85rem;font-weight:700}
.hd nav a{color:var(--noir);text-decoration:none;position:relative;padding:.3rem 0;opacity:.75;transition:opacity .2s}
.hd nav a::after{content:"";position:absolute;left:0;right:0;bottom:0;height:.14rem;background:var(--noir);transform:scaleX(0);transform-origin:left;transition:transform .35s var(--ease)}
.hd nav a:hover,.hd nav a.on{opacity:1}.hd nav a:hover::after,.hd nav a.on::after{transform:scaleX(1)}
.hd .eq{margin-left:auto;font-size:.8rem;color:var(--doux);font-weight:600}
.ico{width:2.6rem;height:2.6rem;border-radius:50%;display:grid;place-items:center;transition:background .2s,transform .2s}
.ico:hover{background:var(--fond)}.ico:active{transform:scale(.92)}.ico svg{width:1.3rem;fill:currentColor}
#prog{position:fixed;left:0;top:0;height:.22rem;background:var(--jaune);z-index:60;width:0;transition:width .5s var(--ease)}

/* ----- points de navigation ----- */
.dots{position:fixed;right:1.4rem;top:50%;transform:translateY(-50%);z-index:40;display:flex;flex-direction:column;gap:.55rem}
.dots button{width:.6rem;height:.6rem;border-radius:1rem;background:#c4c4c4;position:relative;transition:height .4s var(--ease),background .3s}
.dots button.on{height:1.8rem;background:var(--noir)}
.dots button span{position:absolute;right:1.4rem;top:50%;transform:translate(.5rem,-50%);opacity:0;pointer-events:none;white-space:nowrap;
  background:var(--noir);color:#fff;font-size:.72rem;font-weight:700;padding:.3rem .65rem;border-radius:1rem;transition:opacity .2s,transform .3s var(--ease)}
.dots button:hover span{opacity:1;transform:translate(0,-50%)}
body.sombre .dots button{background:rgba(255,255,255,.45)}body.sombre .dots button.on{background:#fff}

/* ----- sections ----- */
.s{height:100vh;height:100dvh;scroll-snap-align:start;scroll-snap-stop:always;position:relative;overflow:hidden;display:flex;align-items:center}
.wrap{width:100%;max-width:80rem;margin:0 auto;padding:calc(var(--hd) + 1.2rem) 4.5rem 2.4rem;height:100%;display:flex;flex-direction:column}
.sur{display:flex;align-items:center;gap:.8rem;font-size:.95rem;font-weight:700;color:var(--doux)}
.num{font-size:.75rem;font-weight:800;background:var(--noir);color:#fff;border-radius:1rem;padding:.15rem .6rem}
.h{font-size:2.5rem;font-weight:700;letter-spacing:-.06rem;line-height:1.12;margin:.45rem 0 1.6rem;display:flex;align-items:center;gap:1rem;flex-wrap:wrap}
h3{font-size:1.2rem;font-weight:700;margin-bottom:.7rem}h3.rouge{color:var(--rouge);margin-top:1.4rem}
.lead{font-size:1.35rem;line-height:1.45;max-width:48rem}
.note{margin-top:auto;font-size:.95rem;color:var(--gris);line-height:1.5;border-left:.25rem solid var(--jaune);padding-left:1rem;max-width:62rem}
.refs{font-size:.8rem;color:var(--doux);font-weight:700}
.tag{display:inline-block;font-size:.75rem;font-weight:800;padding:.18rem .55rem;line-height:1.3;background:#e8e8e8;color:var(--noir);letter-spacing:.01rem}
.tag.Must{background:var(--jaune)}.tag.Should{background:var(--bleu);color:#fff}.tag.Could{background:#e8e8e8}.tag.Wont{background:var(--rouge);color:#fff}
.h .tag{font-size:1rem;padding:.25rem .7rem}
.notes{display:none}
body.np .s .notes{display:block;position:absolute;left:4.5rem;right:4.5rem;bottom:1rem;z-index:5;font-size:.85rem;background:#fff7c2;padding:.5rem .9rem;border-radius:.4rem;box-shadow:0 .3rem 1rem rgba(0,0,0,.12)}

/* ----- apparitions ----- */
.r{opacity:0;transform:translateY(1.6rem);transition:opacity .8s var(--ease) var(--d,0ms),transform .8s var(--ease) var(--d,0ms)}
.r-l{transform:translateX(-2rem)}.r-r{transform:translateX(2rem)}.r-s{transform:translateY(1.2rem) scale(.94)}
.s.in .r{opacity:1;transform:none}

/* ----- ouverture et fin ----- */
.hero{background:var(--bleu);color:#fff}
.hero .wrap{justify-content:center;padding-top:var(--hd)}
.hero h1{font-size:5rem;line-height:1.02;font-weight:800;letter-spacing:-.18rem;max-width:62rem;margin:1.3rem 0 .4rem;position:relative}
.m{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}
.m>span{display:inline-block;transform:translateY(105%);transition:transform 1s var(--ease) var(--d)}
.s.in .m>span{transform:none}
.pill-jaune{display:inline-block;align-self:flex-start;background:var(--jaune);color:var(--noir);font-weight:800;font-size:.95rem;padding:.45rem 1.1rem;border-radius:2rem}
.hero .lead{color:#d9e6f2;margin-top:1rem;position:relative}
.hero-bas{margin-top:3.2rem;padding-top:1rem;border-top:.18rem solid var(--jaune);display:flex;justify-content:space-between;font-size:1rem;color:#d9e6f2;max-width:62rem;position:relative}
.hero-bas b{color:#fff}
.ovale{position:absolute;width:40rem;height:24rem;border-radius:50%;background:var(--jaune);right:-17rem;top:-9rem;
  transform:scale(.3) rotate(-14deg);opacity:0;transition:transform 1.6s var(--ease) .2s,opacity 1s .2s}
.s.in .ovale{transform:scale(1) rotate(-14deg);opacity:1;animation:flotte 9s ease-in-out 2s infinite}
@keyframes flotte{50%{transform:scale(1.04) rotate(-11deg) translateY(-1rem)}}
.scroll-hint{position:absolute;left:50%;bottom:2rem;width:2.8rem;height:2.8rem;margin-left:-1.4rem;border-radius:50%;border:.15rem solid rgba(255,255,255,.6);display:grid;place-items:center;transition:background .25s,transform .25s}
.scroll-hint:hover{background:rgba(255,255,255,.15);transform:scale(1.08)}
.scroll-hint span{width:.7rem;height:.7rem;border-right:.18rem solid #fff;border-bottom:.18rem solid #fff;transform:rotate(45deg) translate(-.15rem,-.15rem);animation:rebond 1.8s var(--ease-ikea) infinite}
@keyframes rebond{50%{transform:rotate(45deg) translate(.15rem,.15rem)}}
.fin h1{font-size:6rem}
.boutons{display:flex;gap:1rem;margin-top:2.2rem;position:relative}
.btn{display:inline-flex;align-items:center;gap:.6rem;height:3.4rem;padding:0 1.8rem;border-radius:2rem;font-weight:800;font-size:1rem;text-decoration:none;
  transition:transform .2s var(--ease-ikea),background .2s,box-shadow .2s}
.btn svg{width:1.2rem;fill:currentColor;transition:transform .3s var(--ease)}
.btn:hover svg{transform:translateX(.3rem)}.btn:active{transform:scale(.96)}
.btn.jaune{background:var(--jaune);color:var(--noir)}.btn.jaune:hover{background:#fff}
.btn.contour{color:#fff;box-shadow:inset 0 0 0 .12rem rgba(255,255,255,.7)}.btn.contour:hover{box-shadow:inset 0 0 0 .18rem #fff;background:rgba(255,255,255,.08)}
.mention{margin-top:auto;font-size:.8rem;color:#a9c4de;max-width:52rem;line-height:1.5;position:relative}
.fin .wrap{padding-bottom:2.2rem}.fin h1{margin-top:auto}

/* ----- chiffres ----- */
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2rem}
.kpi{background:var(--fond);padding:1.4rem 1.5rem 1.6rem;border-radius:.5rem;position:relative;overflow:hidden}
.kpi::before{content:"";position:absolute;left:0;top:0;height:.35rem;width:100%;background:var(--bleu);transform:scaleX(0);transform-origin:left;transition:transform 1s var(--ease) calc(var(--d) + 200ms)}
.s.in .kpi::before{transform:none}
.kpi b{display:block;font-size:5rem;font-weight:800;line-height:1;letter-spacing:-.2rem;color:var(--bleu);font-variant-numeric:tabular-nums}
.kpi span{font-size:1.1rem;font-weight:700;color:var(--gris)}
.barre{display:flex;gap:.3rem;margin-top:1.6rem;height:3.6rem}
.seg{flex:var(--f);display:flex;align-items:center;justify-content:center;gap:.5rem;font-weight:700;font-size:1.1rem;border-radius:.4rem;
  transform:scaleX(0);transform-origin:left;transition:transform 1s var(--ease) var(--d)}
.s.in .seg{transform:none}
.seg b{font-size:1.6rem}.seg.Must{background:var(--jaune)}.seg.Should{background:var(--bleu);color:#fff}.seg.Could{background:#e8e8e8}

/* ----- point de départ ----- */
.deux{display:grid;grid-template-columns:1fr 1fr;gap:3.5rem}
.refl,.hl{list-style:none}
.refl li{display:flex;gap:1rem;align-items:baseline;font-size:1.12rem;line-height:1.4;padding:.7rem 0;border-bottom:1px solid var(--filet)}
.rid{flex:none;font-size:.8rem;font-weight:800;background:var(--noir);color:#fff;border-radius:1rem;padding:.12rem .55rem;min-width:2.4rem;text-align:center;transform:translateY(-.1rem)}
.colonne h3.rouge+ul .rid{background:var(--rouge)}

/* ----- méthode ----- */
.etapes{display:grid;grid-template-columns:repeat(5,1fr);gap:1rem;position:relative}
.ligne{position:absolute;left:2.6rem;right:calc(20% - 1.2rem);top:1.25rem;height:.18rem;background:var(--noir);transform:scaleX(0);transform-origin:left;transition:transform 1.4s var(--ease) .4s}
.s.in .ligne{transform:none}
.et{position:relative}
.et-n{display:grid;place-items:center;width:2.6rem;height:2.6rem;border-radius:50%;background:var(--jaune);font-weight:800;font-size:1.1rem;margin-bottom:.9rem;
  box-shadow:0 0 0 .35rem #fff;transform:scale(0);transition:transform .6s cubic-bezier(.3,1.6,.5,1) var(--d)}
.s.in .et-n{transform:none}
.et b{display:block;font-size:1.15rem;margin-bottom:.35rem}.et p{font-size:.92rem;color:var(--gris);line-height:1.45}
.regles{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem;margin-top:2.2rem}
.rg{background:var(--fond);border-radius:.5rem;padding:1rem 1.1rem}.rg p{font-size:.85rem;color:var(--gris);margin-top:.6rem;line-height:1.45}

/* ----- explorateur (cartes produit) ----- */
.outils{display:flex;gap:1rem;align-items:center;margin:-.6rem 0 1rem}
.recherche{flex:1;display:flex;align-items:center;gap:.7rem;height:2.9rem;background:var(--fond);border-radius:2rem;padding:0 1.2rem;transition:box-shadow .2s,background .2s}
.recherche:hover{background:#ececec}.recherche:focus-within{box-shadow:inset 0 0 0 .12rem var(--bleu);background:#fff}
.recherche svg{width:1.2rem;fill:var(--gris);flex:none}
.recherche input{flex:1;border:0;background:none;font:inherit;font-size:.9rem;outline:none;color:var(--noir)}
.chips{display:flex;gap:.5rem}
.chip-f{height:2.9rem;padding:0 1.1rem;border-radius:2rem;font-weight:700;font-size:.88rem;box-shadow:inset 0 0 0 1px var(--filet);transition:background .25s,color .25s,box-shadow .25s,transform .15s}
.chip-f span{font-size:.75rem;color:var(--doux);margin-left:.2rem}
.chip-f:hover{box-shadow:inset 0 0 0 1px var(--noir)}.chip-f:active{transform:scale(.95)}
.chip-f.on{background:var(--noir);color:#fff;box-shadow:none}.chip-f.on span{color:#bbb}
.cards{display:grid;grid-template-columns:repeat(5,1fr);gap:.8rem;align-content:start}
.card{display:flex;flex-direction:column;text-align:left;border-radius:.4rem;overflow:hidden;background:#fff;box-shadow:inset 0 0 0 1px var(--filet);
  transition:opacity .8s var(--ease) var(--d),transform .8s var(--ease) var(--d),box-shadow .25s}
.card-top{display:flex;justify-content:space-between;align-items:center;padding:.5rem .8rem;height:3rem;background:var(--fond);transition:background .3s}
.card-id{font-size:1.6rem;font-weight:800;letter-spacing:-.08rem;line-height:1;transition:transform .35s var(--ease)}
.card.Must .card-top{background:#fff6c7}.card.Should .card-top{background:var(--bleuc)}.card.Should .card-id{color:var(--bleu)}
.card-bas{padding:.5rem .8rem .55rem;min-height:4.9rem;display:flex;flex-direction:column;gap:.3rem;flex:1}
.card-nom{font-size:.85rem;font-weight:700;line-height:1.28}
.card-afin{font-size:.72rem;color:var(--gris);line-height:1.35}
.card-meta{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:.65rem;color:var(--doux);font-weight:700;padding-top:.2rem}
.rond{width:1.9rem;height:1.9rem;border-radius:50%;background:var(--bleu);display:grid;place-items:center;flex:none;transition:transform .35s var(--ease),background .2s}
.rond svg{width:1.1rem;fill:#fff}
.card:hover{box-shadow:inset 0 0 0 1px var(--noir),0 .6rem 1.4rem rgba(0,0,0,.1)}
.s.in .card.vu:hover{transform:translateY(-.25rem)}
.card.vu{transition:opacity .35s var(--ease),transform .45s var(--ease),box-shadow .25s}
.card:hover .card-id{transform:scale(1.08) translateX(.1rem)}
.card:hover .rond{transform:rotate(90deg);background:var(--bleu-f)}
.card:hover .card-nom{text-decoration:underline;text-underline-offset:.15rem}
.card.cache{display:none}
.vide{font-size:1rem;color:var(--doux);padding:2rem 0}

/* ----- fiche latérale ----- */
.voile{position:fixed;inset:0;background:rgba(17,17,17,.45);z-index:80;opacity:0;pointer-events:none;transition:opacity .4s var(--ease-ikea)}
.fiche{position:fixed;top:0;right:0;bottom:0;width:min(44rem,92vw);background:#fff;z-index:90;transform:translateX(102%);transition:transform .55s var(--ease);
  display:flex;flex-direction:column;box-shadow:-1rem 0 3rem rgba(0,0,0,.15);visibility:hidden}
body.fiche-on .voile{opacity:1;pointer-events:auto}body.fiche-on .fiche{transform:none;visibility:visible}
.fiche-hd{display:flex;align-items:center;gap:.8rem;padding:1.1rem 1.6rem;border-bottom:1px solid var(--filet);font-size:1rem}
.fiche-hd .t{display:flex;align-items:center;gap:.6rem}
.fiche-hd .ico{margin-left:auto;background:var(--fond)}.fiche-hd .ico:hover{background:#e6e6e6}
.fiche-corps{flex:1;overflow-y:auto;padding:1.4rem 1.8rem 1.8rem;overscroll-behavior:contain}
.fiche-corps>*{animation:entre .6s var(--ease) both}
.fiche-corps>*:nth-child(2){animation-delay:.05s}.fiche-corps>*:nth-child(3){animation-delay:.1s}.fiche-corps>*:nth-child(4){animation-delay:.15s}
.fiche-corps>*:nth-child(5){animation-delay:.2s}.fiche-corps>*:nth-child(n+6){animation-delay:.25s}
@keyframes entre{from{opacity:0;transform:translateY(1rem)}}
.fiche h3{font-size:1.75rem;line-height:1.15;letter-spacing:-.04rem;margin:.1rem 0 .5rem}
.fiche .ve{font-size:.85rem;color:var(--gris);margin-bottom:.4rem}
.fiche .refs-l{display:flex;flex-wrap:wrap;gap:.4rem;margin:.6rem 0 .6rem}
.fiche .refs-l span{font-size:.72rem;background:var(--fond);border-radius:1rem;padding:.25rem .7rem;font-weight:600}
.fiche h5{font-size:.72rem;text-transform:uppercase;letter-spacing:.06rem;color:var(--doux);margin:1.2rem 0 .5rem}
.fiche .info h5{color:var(--bleu);margin-top:0}.fiche .info.rouge h5{color:var(--rouge)}
.fiche .usl{font-size:.95rem}
.fiche-pied{display:flex;justify-content:space-between;padding:1rem 1.6rem;border-top:1px solid var(--filet)}
.btn-s{display:inline-flex;align-items:center;gap:.5rem;height:2.7rem;padding:0 1.2rem;border-radius:2rem;font-weight:700;font-size:.85rem;box-shadow:inset 0 0 0 1px var(--doux);transition:box-shadow .2s,transform .15s,background .2s}
.btn-s:hover{box-shadow:inset 0 0 0 .12rem var(--noir)}.btn-s:active{transform:scale(.96)}
.btn-s svg{width:1rem;fill:currentColor;transition:transform .3s var(--ease)}.btn-s.prec svg{transform:scaleX(-1)}
.btn-s.suiv:hover svg{transform:translateX(.25rem)}.btn-s.prec:hover svg{transform:scaleX(-1) translateX(.25rem)}
.btn-s.noir{background:var(--noir);color:#fff;box-shadow:none}.btn-s.noir:hover{background:#333}

/* ----- zoom (user stories) ----- */
.zm .h{font-size:2.1rem;margin-bottom:1.1rem}
.zoom{display:grid;grid-template-columns:1.5fr 1fr;gap:2.4rem;flex:1;min-height:0}
.usb{margin-bottom:1.1rem}
.usl{font-size:1.02rem;line-height:1.5;margin-bottom:.55rem}.usl b{color:var(--bleu)}
.usid{display:inline-block;background:var(--noir);color:#fff;font-size:.7rem;font-weight:800;padding:.12rem .5rem;border-radius:1rem;margin-right:.55rem;vertical-align:.1rem}
.gk{border-radius:.5rem;background:var(--fond);padding:.55rem .9rem .55rem 1.15rem;position:relative;overflow:hidden}
.gk::before{content:"";position:absolute;left:0;top:0;bottom:0;width:.25rem;background:var(--jaune)}
.gk-l{display:grid;grid-template-columns:8.6rem 1fr;gap:.8rem;font-size:.92rem;line-height:1.42;padding:.28rem 0}
.gk-l b{color:var(--bleu)}
.gk-brut{font-size:.9rem;background:var(--fond);padding:.7rem;border-radius:.5rem}
.cote{display:flex;flex-direction:column;gap:1rem}
.info{border-left:.25rem solid var(--bleu);padding:.1rem 0 .1rem 1rem}
.info.rouge{border-color:var(--rouge)}
.info h5{font-size:.75rem;text-transform:uppercase;letter-spacing:.06rem;color:var(--bleu);margin-bottom:.3rem}.info.rouge h5{color:var(--rouge)}
.info p{font-size:.86rem;line-height:1.5;color:var(--gris)}.info p b{color:var(--noir)}

/* ----- matrice ----- */
.mt .h{font-size:2.2rem}
.mat{display:grid;grid-template-columns:8rem repeat(3,1fr);gap:.6rem}
.ax{font-weight:800;font-size:.95rem;color:var(--gris);display:flex;align-items:center;justify-content:center}.ax.v{justify-content:flex-start}
.case{background:var(--fond);border-radius:.5rem;padding:.6rem;display:flex;flex-wrap:wrap;align-content:flex-start;gap:.45rem;min-height:6rem}
.mchip{display:inline-flex;flex-direction:column;text-align:left;border-radius:.35rem;padding:.35rem .6rem;background:#e2e2e2;max-width:100%;
  transition:opacity .7s var(--ease) var(--d),transform .7s var(--ease) var(--d),box-shadow .2s}
.mchip.vu{transition:opacity .3s,transform .25s var(--ease),box-shadow .2s}
.mchip b{font-size:.9rem}.mchip small{font-size:.72rem;font-weight:600;line-height:1.25}
.mchip.Must{background:var(--jaune)}.mchip.Should{background:var(--bleu);color:#fff}
.s.in .mchip.vu:hover{transform:translateY(-.15rem);box-shadow:0 .4rem 1rem rgba(0,0,0,.15)}
.legende{display:flex;gap:.6rem;align-items:center;margin-top:.9rem}.legende span:last-child{font-size:.8rem;color:var(--doux);margin-left:.6rem}

/* ----- won't ----- */
.wont{display:grid;grid-template-columns:repeat(3,1fr);gap:1rem}
.w{background:var(--fond);border-radius:.5rem;padding:1.2rem 1.3rem}
.w h4{font-size:1.15rem;line-height:1.3;margin-bottom:.55rem}
.w h4 span{background:linear-gradient(var(--rouge),var(--rouge)) no-repeat 0 55%/0 .14rem;transition:background-size .8s var(--ease) calc(var(--d) + 500ms)}
.s.in .w h4 span{background-size:100% .14rem}
.w p{font-size:.92rem;color:var(--gris);line-height:1.5}

/* ----- POUR ----- */
.pour{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
.pour-c{background:var(--fond);border-radius:.5rem;padding:1.3rem;perspective:30rem}
.lettre{display:grid;place-items:center;width:3.6rem;height:3.6rem;border-radius:50%;background:var(--bleu);color:#fff;font-size:1.9rem;font-weight:800;margin-bottom:.9rem;
  transform:rotateY(90deg);transition:transform .8s var(--ease) var(--d)}
.s.in .lettre{transform:none}
.pour-c:nth-child(2) .lettre{background:var(--jaune);color:var(--noir)}.pour-c:nth-child(3) .lettre{background:var(--noir)}.pour-c:nth-child(4) .lettre{background:#e2e2e2;color:var(--noir)}
.pour-c h4{font-size:1.25rem;margin-bottom:.5rem}
.pour-c p{font-size:.9rem;line-height:1.5;color:var(--gris);margin-bottom:.6rem}

/* ----- traçabilité ----- */
.trs .h{font-size:2rem;margin-bottom:.8rem}
.tr{border-collapse:collapse;width:100%;font-size:.85rem}
.tr thead th{background:var(--noir);color:#fff;padding:.42rem .3rem;font-size:.8rem;position:relative;cursor:default;transition:background .2s}
.tr thead th:first-child{border-radius:.4rem 0 0 0}.tr thead th:last-child{border-radius:0 .4rem 0 0}
.tr th.l,.tr td.l{text-align:left;padding-left:.6rem}
.tr tbody th{font-weight:400;padding:.26rem .6rem;border-bottom:1px solid var(--filet);white-space:nowrap}
.tr tbody th .tag{font-size:.6rem;padding:.08rem .35rem;margin-right:.45rem;min-width:3.2rem;text-align:center}
.tr tbody th b{margin-right:.3rem}
.tr td{border-bottom:1px solid var(--filet);text-align:center;width:3.4rem;transition:background .2s}
.tr i{display:inline-block;width:.7rem;height:.7rem;border-radius:50%;background:var(--bleu);transform:scale(0);transition:transform .5s cubic-bezier(.3,1.6,.5,1) var(--d)}
.s.in .tr i{transform:none}
.tr tbody tr{cursor:pointer;transition:background .2s}.tr tbody tr:hover{background:#fff8d6}
.tr .hl-c{background:var(--bleuc)}.tr thead th.hl-c{background:var(--bleu)}
.tip{position:absolute;top:calc(100% + .5rem);left:50%;transform:translate(-50%,-.4rem);background:var(--bleu);color:#fff;font-weight:600;font-size:.75rem;
  white-space:nowrap;padding:.35rem .7rem;border-radius:.3rem;opacity:0;pointer-events:none;transition:opacity .2s,transform .3s var(--ease);z-index:3}
.tr thead th:hover .tip{opacity:1;transform:translate(-50%,0)}
.tr thead th:nth-last-child(-n+3) .tip{left:auto;right:0;transform:translate(0,-.4rem)}.tr thead th:nth-last-child(-n+3):hover .tip{transform:none}

/* ----- hypothèses ----- */
.hl li{font-size:1.02rem;line-height:1.45;padding:.65rem 0 .65rem 2.1rem;border-bottom:1px solid var(--filet);position:relative}
.hl li::before{content:"?";position:absolute;left:0;top:.62rem;width:1.4rem;height:1.4rem;border-radius:50%;background:var(--bleu);color:#fff;font-size:.8rem;font-weight:800;display:grid;place-items:center}
.hl.man li::before{content:"!";background:var(--rouge)}

/* ----- écrans en hauteur (téléphone) ----- */
@media (max-aspect-ratio:1/1){
  html{font-size:2.6vw;scroll-snap-type:y proximity}
  .s{height:auto;min-height:100vh}.wrap{padding:calc(var(--hd) + 1rem) 1.6rem 2rem}
  .hd nav,.hd .eq,.dots{display:none}
  .kpis,.cards,.pour,.regles{grid-template-columns:1fr 1fr}.deux,.zoom,.wont,.etapes{grid-template-columns:1fr}.ligne{display:none}
  .outils{flex-direction:column;align-items:stretch}.mat{grid-template-columns:5rem repeat(3,1fr)}.tr{font-size:.7rem}
}

/* ----- moins de mouvement ----- */
@media (prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  *,*::before,*::after{animation:none!important;transition-duration:.01ms!important;transition-delay:0ms!important}
}

/* ----- impression / PDF ----- */
@media print{
  @page{size:1280px 720px;margin:0}
  html{font-size:16px;scroll-snap-type:none}
  .hd,#prog,.dots,.voile,.fiche,.scroll-hint,.outils,.notes,.legende span:last-child{display:none!important}
  .s{height:720px;width:1280px;break-after:page;page-break-after:always}
  *,*::before,*::after{transition:none!important;animation:none!important}
  .r,.m>span,.seg,.ligne,.et-n,.lettre,.tr i,.kpi::before{opacity:1!important;transform:none!important}
  .ovale{opacity:1!important;transform:rotate(-14deg)!important}
  .w h4 span{background-size:100% .14rem}
  .wrap{padding-top:2.4rem}
}
"""

# ---------- comportement ----------

JS = r"""
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const S=$$('.s'),hd=$('.hd'),prog=$('#prog'),reduit=matchMedia('(prefers-reduced-motion: reduce)').matches;
const F=JSON.parse($('#data').textContent);let cur=0;

/* navigation : points + liens d'en-tête */
const dots=$('.dots');
S.forEach((s,i)=>{const b=document.createElement('button');b.setAttribute('aria-label',s.dataset.label);
  b.innerHTML='<span>'+s.dataset.label+'</span>';b.onclick=()=>go(i);dots.appendChild(b)});
const go=i=>{i=Math.max(0,Math.min(S.length-1,i));S[i].scrollIntoView({behavior:reduit?'auto':'smooth'})};

/* compteur animé */
function compte(el){const n=+el.dataset.count;if(reduit){el.textContent=n;return}
  const t0=performance.now()+350,dur=1100;el.textContent='0';
  const pas=t=>{const k=Math.max(0,Math.min(1,(t-t0)/dur)),v=1-Math.pow(1-k,3);el.textContent=Math.round(n*v);if(k<1)requestAnimationFrame(pas)};
  requestAnimationFrame(pas)}

/* apparition des sections + section active */
const io=new IntersectionObserver(es=>es.forEach(en=>{
  if(!en.isIntersecting)return;const s=en.target,i=S.indexOf(s);
  if(!s.classList.contains('in')){s.classList.add('in');$$('[data-count]',s).forEach(compte);
    setTimeout(()=>$$('.card,.mchip',s).forEach(c=>c.classList.add('vu')),2000)}
  cur=i;prog.style.width=(100*(i+1)/S.length)+'%';
  $$('.dots button').forEach((b,k)=>b.classList.toggle('on',k===i));
  document.body.classList.toggle('sombre',s.classList.contains('hero'));
  hd.classList.toggle('cache',s.classList.contains('hero'));
  hd.classList.toggle('trait',i>0);
  $$('.hd nav a').forEach(a=>a.classList.toggle('on',a.dataset.s===s.id||(a.dataset.g||'').split(' ').includes(s.id)));
  history.replaceState(null,'','#'+s.id)}),{threshold:.55});
S.forEach(s=>io.observe(s));

/* liens et boutons « aller à », ouverture des fiches */
document.addEventListener('click',ev=>{
  const g=ev.target.closest('[data-go]');if(g){ev.preventDefault();const v=g.dataset.go;
    if(v==='next')go(cur+1);else go(S.indexOf($(v)));return}
  const a=ev.target.closest('.hd nav a');if(a){ev.preventDefault();go(S.indexOf($('#'+a.dataset.s)));return}
  const o=ev.target.closest('[data-open]');if(o){ouvre(o.dataset.open);return}
  const c=ev.target.closest('.card');if(c)ouvre(c.dataset.id)});

/* clavier */
addEventListener('keydown',ev=>{
  if(ev.target.matches('input'))return;
  const k=ev.key,on=document.body.classList.contains('fiche-on');
  if(on){if(k==='Escape')ferme();else if(k==='ArrowRight'){ev.preventDefault();voisin(1)}else if(k==='ArrowLeft'){ev.preventDefault();voisin(-1)}return}
  if(['ArrowDown','ArrowRight','PageDown',' '].includes(k)){if(k===' '&&ev.target.matches('button'))return;ev.preventDefault();go(cur+1)}
  else if(['ArrowUp','ArrowLeft','PageUp'].includes(k)){ev.preventDefault();go(cur-1)}
  else if(k==='Home'){ev.preventDefault();go(0)}else if(k==='End'){ev.preventDefault();go(S.length-1)}
  else if(k==='f'||k==='F')plein();else if(k==='n'||k==='N')document.body.classList.toggle('np')});
function plein(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
$('#plein').onclick=plein;

/* filtres et recherche, avec animation des positions (FLIP) */
const cards=$$('.card'),q=$('#q');let filtre='tous';
function applique(){
  const avant=new Map(cards.map(c=>[c,c.getBoundingClientRect()]));
  const t=q.value.trim().toLowerCase();let n=0;
  cards.forEach(c=>{const ok=(filtre==='tous'||c.dataset.prio===filtre)&&(!t||c.dataset.txt.includes(t));
    c.classList.toggle('cache',!ok);if(ok)n++;c.classList.add('vu')});
  $('#vide').hidden=n>0;
  if(reduit)return;
  cards.forEach(c=>{if(c.classList.contains('cache'))return;const a=avant.get(c),b=c.getBoundingClientRect();
    const neuf=a.width===0,dx=a.left-b.left,dy=a.top-b.top;
    c.animate(neuf?[{opacity:0,transform:'scale(.85)'},{opacity:1,transform:'none'}]:[{transform:`translate(${dx}px,${dy}px)`},{transform:'none'}],
      {duration:500,easing:'cubic-bezier(.2,.8,.2,1)'})})}
$$('.chip-f').forEach(b=>b.onclick=()=>{filtre=b.dataset.f;
  $$('.chip-f').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});applique()});
q.addEventListener('input',applique);

/* fiche latérale */
const fiche=$('.fiche'),corps=$('.fiche-corps');let fid=null,retour=null;
const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function ouvre(id){
  const f=F.find(x=>x.id===id);if(!f)return;fid=id;if(!document.body.classList.contains('fiche-on'))retour=document.activeElement;
  $('.fiche-hd .t').innerHTML=`<span class="tag ${f.prio}">${f.prio}</span><b>${f.id}</b>`;
  let h=`<h3>${esc(f.nom)}</h3><p class="ve">Valeur ${f.valeur.toLowerCase()} · effort ${f.effort.toLowerCase()}</p>
    <div class="refs-l">${f.refsNoms.map(r=>`<span>${esc(r)}</span>`).join('')}</div>`;
  f.us.forEach((u,k)=>{h+=`<div class="usb"><h5>User story ${k+1}</h5><p class="usl"><span class="usid">US ${f.id}.${k+1}</span>${u.us}</p>`+
    (u.g?`<div class="gk">${['Étant donné que','Quand','Alors'].map((m,j)=>`<div class="gk-l"><b>${m}</b><span>${esc(u.g[j])}</span></div>`).join('')}</div>`
        :`<p class="gk-brut">${esc(u.brut)}</p>`)+`</div>`});
  h+=`<div class="info" style="margin-top:1.4rem"><h5>Pourquoi ${f.prio}</h5><p>${esc(f.why)}</p></div>
      <div class="info" style="margin-top:1rem"><h5>Accessibilité · POUR</h5><p>${f.a11y}</p></div>
      <div class="info rouge" style="margin-top:1rem"><h5>À vérifier</h5><p>${esc(f.manque)}</p></div>`;
  corps.innerHTML=h;corps.scrollTop=0;
  const i=F.indexOf(f);$('.prec').style.visibility=i===0?'hidden':'';$('.suiv').style.visibility=i===F.length-1?'hidden':'';
  document.body.classList.add('fiche-on');fiche.setAttribute('aria-hidden','false');$('.fiche-hd .ico').focus({preventScroll:true})}
function ferme(){document.body.classList.remove('fiche-on');fiche.setAttribute('aria-hidden','true');if(retour)retour.focus({preventScroll:true})}
function voisin(d){const i=F.findIndex(x=>x.id===fid)+d;if(F[i])ouvre(F[i].id)}
$('.voile').onclick=ferme;$('.fiche-hd .ico').onclick=ferme;$('.prec').onclick=()=>voisin(-1);$('.suiv').onclick=()=>voisin(1);
fiche.addEventListener('keydown',ev=>{if(ev.key!=='Tab')return;const f=$$('button',fiche).filter(x=>x.style.visibility!=='hidden');
  if(!f.length)return;const a=f[0],z=f[f.length-1];
  if(ev.shiftKey&&document.activeElement===a){ev.preventDefault();z.focus()}else if(!ev.shiftKey&&document.activeElement===z){ev.preventDefault();a.focus()}});

/* traçabilité : surligner une colonne au survol */
$$('.tr [data-c]').forEach(c=>{const k=c.dataset.c;
  c.addEventListener('mouseenter',()=>$$(`.tr [data-c="${k}"]`).forEach(x=>x.classList.add('hl-c')));
  c.addEventListener('mouseleave',()=>$$(`.tr [data-c="${k}"]`).forEach(x=>x.classList.remove('hl-c')))});

/* arrivée directe sur une slide (#ancre) */
if(location.hash&&$(location.hash))setTimeout(()=>scrollTo({top:$(location.hash).offsetTop,behavior:'instant'}),30);
"""


def page():
    nav = [("depart", "Point de départ", "chiffres"), ("methode", "Méthode", ""), ("backlog", "Backlog", "zoom-f01 zoom-f10"),
           ("valeur-effort", "Priorisation", "wont"), ("accessibilite", "Accessibilité", ""), ("tracabilite", "Traçabilité", "hypotheses")]
    liens = "".join(f'<a href="#{i}" data-s="{i}" data-g="{g}">{e(t)}</a>' for i, t, g in nav)
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#0058a3">
<title>IKÉASTRE · Backlog fonctionnel</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div id="prog"></div>
<header class="hd"><img src="{LOGO}" alt="IKEA"><nav aria-label="Parties">{liens}</nav>
<span class="eq">IKÉASTRE · Backlog fonctionnel</span>
<button class="ico" id="plein" aria-label="Plein écran (F)" title="Plein écran (F)">{SVG_ECRAN}</button></header>
<div class="dots" aria-label="Slides"></div>
<main>{''.join(sections())}</main>
<div class="voile"></div>
<aside class="fiche" role="dialog" aria-modal="true" aria-label="Fiche de la fonctionnalité" aria-hidden="true">
<div class="fiche-hd"><span class="t"></span><button class="ico" aria-label="Fermer (Échap)">
<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 10.6 5.3-5.3 1.4 1.4-5.3 5.3 5.3 5.3-1.4 1.4-5.3-5.3-5.3 5.3-1.4-1.4 5.3-5.3-5.3-5.3 1.4-1.4z"/></svg></button></div>
<div class="fiche-corps"></div>
<div class="fiche-pied"><button class="btn-s prec">{SVG_FLECHE} Précédente</button><button class="btn-s noir suiv">Suivante {SVG_FLECHE}</button></div>
</aside>
<script type="application/json" id="data">{donnees_js()}</script>
<script>{JS}</script></body></html>"""


if __name__ == "__main__":
    h = ICI / "index.html"
    h.write_text(page(), encoding="utf-8")
    print("Site :", h.name)
    print("PDF :", B.pdf(h, ICI / f"{NOM}.pdf").name)
