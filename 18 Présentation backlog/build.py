"""Slides de présentation du backlog à la classe (séance 04, 17/12/2026).

Site d'une seule page, généré à partir des données de « 16 Backlog/build.py » : rien n'est ressaisi à la main,
donc si le backlog change, relancer ce script suffit.
Usage : python build.py  →  index.html (s'ouvre dans le navigateur, flèches ← → pour avancer)
                          + « Présentation backlog IKEA.pdf » (secours, une slide par page)
"""
import base64
import html
import importlib.util
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
NOM = "Présentation backlog IKEA"

spec = importlib.util.spec_from_file_location("backlog", RACINE / "16 Backlog" / "build.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

e = html.escape
LOGO = "data:image/png;base64," + base64.b64encode((RACINE / "assets" / "ikea-logo.png").read_bytes()).decode()
PRIOS = ["Must", "Should", "Could"]
PAR_PRIO = {p: [f for f in B.F if f["prio"] == p] for p in PRIOS}
NB_US = sum(len(f["us"]) for f in B.F)
REF_NOMS = {r: n for r, n, _ in B.REFS}


def afin(us):
    """« … afin de vérifier que … » → « vérifier que … »"""
    m = re.search(r"afin (?:de |d')(.+?)\.?$", us)
    return m.group(1).replace(" et de ", " et ") if m else us


def gherkin(ca):
    """Découpe le critère en trois lignes Étant donné que / Quand / Alors."""
    m = re.match(r"(Étant donné (?:que |qu'))(.+?), (quand )(.+?), (alors )(.+)$", ca)
    if not m:
        return f"<p>{e(ca)}</p>"
    _, given, _, when, _, then = m.groups()
    return (f'<div class="g"><b>Étant donné que</b><span>{e(given)}</span></div>'
            f'<div class="g"><b>Quand</b><span>{e(when)}</span></div>'
            f'<div class="g"><b>Alors</b><span>{e(then)}</span></div>')


def us_html(us):
    us = e(us)
    for k in ("En tant que", "je veux", "afin de"):
        us = us.replace(k, f"<b>{k}</b>", 1)
    return us


def entete(rubrique):
    return (f'<header><img src="{LOGO}" alt="IKEA"><span>{e(rubrique)}</span>'
            f'<span class="eq">IKÉASTRE · Backlog fonctionnel</span></header>')


def slide(contenu, rubrique="", cls="", notes=""):
    h = entete(rubrique) if rubrique else ""
    n = f'<aside class="notes">{e(notes)}</aside>' if notes else ""
    return f'<section class="slide {cls}">{h}<div class="corps">{contenu}</div>{n}</section>'


def carte(f, detail=True):
    us = f["us"][0][0]
    plus = f' <i>+{len(f["us"]) - 1} US</i>' if len(f["us"]) > 1 else ""
    d = f'<p class="afin">Pour {e(afin(us))}</p>' if detail else ""
    return (f'<div class="carte {f["prio"]}"><div class="ct"><span class="id">{f["id"]}</span>'
            f'<span class="ve">Valeur {f["valeur"].lower()} · effort {f["effort"].lower()}</span></div>'
            f'<h4>{e(f["nom"])}</h4>{d}<p class="refs">{e(f["refs"])}{plus}</p></div>')


def zoom(fid, notes):
    f = next(x for x in B.F if x["id"] == fid)
    blocs = "".join(f'<div class="usbloc"><p class="usl"><span class="tag">US {fid}.{k}</span>{us_html(u)}</p>'
                    f'<div class="gk">{gherkin(c)}</div></div>' for k, (u, c) in enumerate(f["us"], 1))
    a11y = e(f["a11y"])
    for p in ("Perceptible", "Utilisable", "Compréhensible", "Robuste"):
        a11y = a11y.replace(p + " :", f"<b>{p} :</b>")
    return slide(f'<p class="sur">Zoom sur une fonctionnalité <span class="p {f["prio"]}">{f["prio"]}</span></p>'
                 f'<h2>{f["id"]} · {e(f["nom"])}</h2>'
                 f'<div class="zoom"><div>{blocs}</div><div class="cote">'
                 f'<div class="enc"><h5>Pourquoi {f["prio"]}</h5><p>{e(f["why"])}</p></div>'
                 f'<div class="enc"><h5>Accessibilité (POUR)</h5><p>{a11y}</p></div>'
                 f'<div class="enc rouge"><h5>À vérifier</h5><p>{e(f["manque"])}</p></div>'
                 f'<p class="refs">Répond à : {e(f["refs"])}</p></div></div>',
                 "03 · Le détail", "zm", notes)


def slides():
    s = []
    # 1. Titre
    s.append(f'<section class="slide titre"><img src="{LOGO}" alt="IKEA" class="logo">'
             f'<div><p class="sur">Cadrage stratégique & roadmap · Séance 04</p>'
             f'<h1>Le backlog fonctionnel<br>du pilote 2028</h1>'
             f'<p class="lead">Trois IKEA Compact (Limoges, Le Mans, Angers), cible « Premier chez-moi » : les 18-25 ans qui s\'installent.</p></div>'
             f'<div class="bas"><b>Équipe IKÉASTRE</b> · Loris · Tobias · Eliott<br>B3 Chef de projet digital & IA, Ynov · 17/12/2026</div></section>')

    # 2. Chiffres clés
    chiffres = [(len(B.F), "fonctionnalités"), (NB_US, "user stories"), (NB_US, "critères d'acceptation"), (len(B.WONT), "éléments écartés (Won't)")]
    s.append(slide('<h2>Le backlog en quatre chiffres</h2><div class="kpis">'
                   + "".join(f'<div class="kpi"><b>{n}</b><span>{e(t)}</span></div>' for n, t in chiffres)
                   + '</div><div class="barre">'
                   + "".join(f'<div class="{p}" style="flex:{len(PAR_PRIO[p])}"><b>{len(PAR_PRIO[p])}</b> {p}</div>' for p in PRIOS)
                   + '</div><p class="note">Chaque fonctionnalité renvoie à un besoin ou un objectif de la note de cadrage V1. '
                     'Chaque user story a au moins un critère « Étant donné que… Quand… Alors… » et des critères d\'accessibilité.</p>',
                   "00 · Vue d'ensemble", notes="On part de la note de cadrage, on ne rajoute rien qui n'y soit pas."))

    # 3. D'où on part : besoins et objectifs
    def refs(prefix):
        return "".join(f'<li><span class="rid">{r}</span>{e(n)}</li>' for r, n, _ in B.REFS if r.startswith(prefix))
    s.append(slide('<h2>On part de la note de cadrage</h2><div class="deux">'
                   f'<div><h3>4 besoins de la cible</h3><ul class="refl">{refs("B")}</ul></div>'
                   f'<div><h3>4 objectifs du pilote</h3><ul class="refl">{refs("O")}</ul>'
                   f'<h3 class="c">1 condition du commanditaire</h3><ul class="refl">{refs("C")}</ul></div></div>',
                   "01 · Le point de départ",
                   notes="Les codes B, O et C servent à la traçabilité : on les retrouve sur chaque fonctionnalité."))

    # 4. Méthode
    etapes = [("Fonctionnalité", "Ce que le pilote doit offrir, rattachée à un besoin (B) ou un objectif (O)."),
              ("User story", "En tant que… je veux… afin de…"),
              ("Critère d'acceptation", "Étant donné que… Quand… Alors… (au moins un par US)"),
              ("Accessibilité", "Principes POUR, critères WCAG 2.2 / RGAA"),
              ("Priorité", "MoSCoW, croisé avec valeur / effort")]
    s.append(slide('<h2>Comment on l\'a construit</h2><div class="etapes">'
                   + "".join(f'<div class="et"><span>{k}</span><b>{e(t)}</b><p>{e(d)}</p></div>' for k, (t, d) in enumerate(etapes, 1))
                   + '</div><div class="regles">'
                   + "".join(f'<div class="rg"><span class="p {p}">{p}</span><p>{e(B.PRIO[p])}</p></div>' for p in PRIOS + ["Won't"])
                   + '</div>', "02 · La méthode",
                   notes="Les priorités ne retirent rien au pilote 2028 : elles fixent l'ordre de conception."))

    # 5-7. Must / Should / Could
    titres = {"Must": "Must : sans elles, le pilote ne prouve rien",
              "Should": "Should : forte valeur, mais un repli existe",
              "Could": "Could : inspiration et notoriété, à tester en 2027"}
    for p in PRIOS:
        s.append(slide(f'<h2>{titres[p]}</h2><div class="cartes n{len(PAR_PRIO[p])}">'
                       + "".join(carte(f) for f in PAR_PRIO[p]) + "</div>", "03 · Le backlog", cls=f"pr {p}"))

    # 8-9. Zooms
    s.append(zoom("F01", "Le cœur de la proposition : c'est la brique digitale validée le 14/12."))
    s.append(zoom("F10", "Sans ce code, on ne peut pas mesurer l'objectif marketing de 25 %."))

    # 10. Valeur / effort
    efforts = ["Faible", "Moyen", "Fort"]
    grille = '<div class="mat"><div></div>' + "".join(f'<div class="ax">Effort {x.lower()}</div>' for x in efforts)
    for v in ["Forte", "Moyenne"]:
        grille += f'<div class="ax v">Valeur {v.lower()}</div>'
        for x in efforts:
            fs = [f for f in B.F if f["valeur"] == v and f["effort"] == x]
            grille += '<div class="case">' + "".join(
                f'<span class="chip {f["prio"]}" title="{e(f["nom"])}">{f["id"]} <small>{e(f["nom"])}</small></span>' for f in fs) + "</div>"
    grille += "</div>"
    s.append(slide('<h2>Valeur et effort : les Must sont presque tous rapides à faire</h2>' + grille
                   + '<p class="leg">' + "".join(f'<span class="chip {p}">{p}</span>' for p in PRIOS) + "</p>",
                   "04 · La priorisation"))

    # 11. Won't
    s.append(slide('<h2>Won\'t : ce qu\'on a écarté, et pourquoi</h2><div class="wont">'
                   + "".join(f'<div><h4>{e(a)}</h4><p>{e(b)}</p></div>' for a, b in B.WONT) + "</div>",
                   "04 · La priorisation", notes="Tout vient d'arbitrages de la note de cadrage, aucun choix nouveau ici."))

    # 12. Accessibilité
    mots = ["Perceptible", "Utilisable", "Compréhensible", "Robuste"]
    pour = {m: [] for m in mots}
    for f in B.F:
        morceaux = re.split(r"(Perceptible|Utilisable|Compréhensible|Robuste) : ", f["a11y"])
        for m, txt in zip(morceaux[1::2], morceaux[2::2]):
            pour[m].append((f["id"], txt.strip().rstrip(";").strip()))
    pour = [(m, sorted(ex, key=lambda x: len(x[1]))) for m, ex in pour.items()]
    blocs = ""
    for p, ex in pour:
        if not ex:
            continue
        fid, txt = next((x for x in ex if len(x[1]) > 60), ex[0])
        txt = txt[0].upper() + txt[1:]
        blocs += (f'<div class="pr4"><h4>{p[0]}<span>{p[1:]}</span></h4><p>{e(txt)}</p>'
                  f'<p class="refs">Exemple : {fid} · présent sur {len(ex)} fonctionnalité{"s" if len(ex) > 1 else ""}</p></div>')
    s.append(slide('<h2>L\'accessibilité est écrite dans chaque fonctionnalité</h2>'
                   f'<div class="pour n{blocs.count("pr4")}">{blocs}</div>'
                   '<p class="note">Référentiels : WCAG 2.2 (W3C) et RGAA 4.1.2. Chaque critère cite le numéro WCAG qu\'il vérifie.</p>',
                   "05 · Accessibilité"))

    # 13. Traçabilité
    cols = [r for r, _, _ in B.REFS]
    t = '<table class="tr"><thead><tr><th class="l">Fonctionnalité</th>' + "".join(
        f'<th title="{e(REF_NOMS[c])}">{c}</th>' for c in cols) + "</tr></thead><tbody>"
    for f in B.F:
        rs = [x.strip() for x in f["refs"].split("·")]
        t += (f'<tr><td class="l"><span class="p {f["prio"]}">{f["prio"][0]}</span> <b>{f["id"]}</b> {e(f["nom"])}</td>'
              + "".join(f'<td>{"●" if c in rs else ""}</td>' for c in cols) + "</tr>")
    t += "</tbody></table>"
    s.append(slide('<h2>Traçabilité : chaque besoin et chaque objectif est couvert</h2>' + t, "06 · Traçabilité", "trs",
                   "Pas de colonne vide : aucun besoin ni objectif de la note n'est oublié."))

    # 14. Hypothèses
    hyp = [x for k, x in B.HYPOTHESES if k == "Hypothèse"]
    man = [x for k, x in B.HYPOTHESES if k != "Hypothèse"]
    s.append(slide('<h2>Ce qu\'il reste à vérifier</h2><div class="deux">'
                   '<div><h3>Hypothèses à tester en 2027</h3><ul class="hl">' + "".join(f"<li>{e(x)}</li>" for x in hyp) + "</ul></div>"
                   '<div><h3 class="c">Informations manquantes</h3><ul class="hl r">' + "".join(f"<li>{e(x)}</li>" for x in man) + "</ul></div></div>",
                   "07 · Hypothèses"))

    # 15. Fin
    s.append('<section class="slide titre fin"><img src="' + LOGO + '" alt="IKEA" class="logo"><div>'
             '<h1>Merci.<br>Des questions ?</h1>'
             '<p class="lead">Prochaine étape : valider les priorités à trois, puis la matrice de traçabilité (séance 05).</p></div>'
             '<div class="bas">Backlog complet (Excel et PDF) : dossier « 16 Backlog » du dépôt.<br>'
             'Concept académique indépendant, non affilié à IKEA. Usage de l\'IA : slides générées avec Claude à partir du backlog de l\'équipe ; '
             'contenu, priorités et relecture par l\'équipe.</div></section>')
    return s


CSS = """
:root{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;--bleu:#0058a3;--jaune:#ffda1a;--rouge:#c8102e;--bleuc:#d6e6f5}
*{box-sizing:border-box;margin:0;padding:0}
html,body{height:100%;background:#1b1b1b;overflow:hidden}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);-webkit-print-color-adjust:exact;print-color-adjust:exact}
#deck{position:absolute;left:50%;top:50%;width:1280px;height:720px;transform-origin:center center}
.slide{position:absolute;inset:0;background:#fff;display:none;flex-direction:column;overflow:hidden}
.slide.on{display:flex}
header{display:flex;align-items:center;gap:18px;padding:22px 56px 0;font-size:14px;color:var(--doux);font-weight:600}
header img{height:26px}header .eq{margin-left:auto;font-size:13px}
.corps{flex:1;padding:18px 56px 64px;display:flex;flex-direction:column}
h1{font-size:68px;line-height:1.04;font-weight:800;letter-spacing:-2px}
h2{font-size:36px;font-weight:800;letter-spacing:-.8px;line-height:1.15;margin-bottom:26px}
h3{font-size:19px;font-weight:800;color:var(--bleu);margin-bottom:12px}h3.c{color:var(--rouge);margin-top:22px}h3.c:first-child{margin-top:0}
.sur{color:var(--bleu);font-weight:700;font-size:18px;margin-bottom:10px;display:flex;align-items:center;gap:12px}
.lead{font-size:22px;color:var(--gris);margin-top:20px;max-width:820px;line-height:1.4}
.note{margin-top:auto;font-size:16px;color:var(--gris);line-height:1.45;border-left:4px solid var(--jaune);padding-left:14px}
.refs{font-size:13px;color:var(--doux);font-weight:600}
.p{display:inline-block;font-weight:800;font-size:14px;padding:3px 10px;border-radius:4px;background:#eee;color:var(--noir)}
.p.Must{background:var(--jaune)}.p.Should{background:var(--bleuc);color:var(--bleu)}.p.Wont,.p.Won\\'t{background:#f4d6d6;color:var(--rouge)}
/* titre */
.titre{background:var(--bleu);color:#fff;padding:60px 72px;justify-content:space-between}
.titre .logo{height:44px;align-self:flex-start}
.titre .sur{color:var(--jaune)}.titre .lead{color:#dbe7f3}
.titre .bas{font-size:16px;color:#dbe7f3;line-height:1.5;border-top:3px solid var(--jaune);padding-top:16px}.titre .bas b{color:#fff}
.fin .bas{font-size:14px}
/* kpis */
.kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.kpi{border-top:6px solid var(--bleu);background:var(--fond);padding:22px 22px 26px;border-radius:0 0 8px 8px}
.kpi b{display:block;font-size:76px;font-weight:800;line-height:1;color:var(--bleu);letter-spacing:-2px}
.kpi span{font-size:19px;font-weight:600;color:var(--gris)}
.barre{display:flex;margin-top:30px;height:58px;border-radius:8px;overflow:hidden;font-size:19px}
.barre div{display:flex;align-items:center;justify-content:center;gap:8px;font-weight:600}
.barre b{font-size:26px}.barre .Must{background:var(--jaune)}.barre .Should{background:var(--bleuc);color:var(--bleu)}.barre .Could{background:#e6e6e6}
/* listes de refs */
.deux{display:grid;grid-template-columns:1fr 1fr;gap:48px}
.refl{list-style:none}.refl li{display:flex;gap:14px;align-items:baseline;font-size:18px;line-height:1.35;padding:9px 0;border-bottom:1px solid var(--filet)}
.rid{flex:none;width:42px;font-weight:800;color:var(--bleu);font-size:17px}
/* méthode */
.etapes{display:grid;grid-template-columns:repeat(5,1fr);gap:12px}
.et{background:var(--fond);border-radius:8px;padding:16px 16px 18px;position:relative}
.et span{display:inline-flex;width:34px;height:34px;border-radius:50%;background:var(--bleu);color:#fff;font-weight:800;align-items:center;justify-content:center;font-size:17px}
.et b{display:block;font-size:18px;margin:12px 0 6px}.et p{font-size:15px;color:var(--gris);line-height:1.4}
.regles{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;margin-top:22px}
.rg{border:1px solid var(--filet);border-radius:8px;padding:14px 16px}.rg p{font-size:14px;color:var(--gris);margin-top:8px;line-height:1.42}
/* cartes */
.pr h2{display:inline-block}
.cartes{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.cartes.n3{grid-template-columns:repeat(3,1fr)}
.carte{border-radius:10px;padding:16px 18px;display:flex;flex-direction:column;gap:8px;border-top:6px solid #ccc;background:var(--fond)}
.carte.Must{border-color:var(--jaune)}.carte.Should{border-color:var(--bleu)}.carte.Could{border-color:#999}
.n3 .carte{padding:24px 24px;min-height:240px}.n3 .carte h4{font-size:24px}.n3 .afin{font-size:18px}
.ct{display:flex;justify-content:space-between;align-items:center}
.id{font-weight:800;font-size:15px;color:var(--bleu)}.ve{font-size:12.5px;color:var(--doux);font-weight:600}
.carte h4{font-size:19px;line-height:1.22}
.afin{font-size:15px;color:var(--gris);line-height:1.4}
.carte .refs{margin-top:auto}.carte i{font-style:normal;color:var(--bleu)}
.pr.Must .corps h2{box-shadow:inset 0 -12px 0 var(--jaune)}
.pr.Should .corps h2{box-shadow:inset 0 -12px 0 var(--bleuc)}
.pr.Could .corps h2{box-shadow:inset 0 -12px 0 #e6e6e6}
/* zoom */
.zm h2{font-size:30px;margin-bottom:18px}
.zoom{display:grid;grid-template-columns:1.45fr 1fr;gap:28px;flex:1}
.usbloc{margin-bottom:16px}
.usl{font-size:16px;line-height:1.45;margin-bottom:8px}.usl b{color:var(--bleu)}
.tag{display:inline-block;background:var(--noir);color:#fff;font-size:12px;font-weight:800;padding:2px 8px;border-radius:3px;margin-right:8px;vertical-align:2px}
.gk{background:var(--fond);border-radius:8px;padding:10px 14px}
.g{display:grid;grid-template-columns:138px 1fr;gap:10px;font-size:14.5px;line-height:1.4;padding:4px 0}
.g b{color:var(--bleu)}
.cote{display:flex;flex-direction:column;gap:12px}
.enc{border-left:4px solid var(--bleu);padding:2px 0 2px 14px}.enc.rouge{border-color:var(--rouge)}
.enc h5{font-size:14px;text-transform:uppercase;letter-spacing:.5px;color:var(--bleu);margin-bottom:4px}.enc.rouge h5{color:var(--rouge)}
.enc p{font-size:13.5px;line-height:1.45;color:var(--gris)}.enc p b{color:var(--noir)}
/* matrice */
.mat{display:grid;grid-template-columns:130px repeat(3,1fr);grid-template-rows:auto auto auto;gap:8px}
.ax{font-weight:800;font-size:16px;color:var(--gris);display:flex;align-items:center;justify-content:center}
.ax.v{justify-content:flex-start}
.case{background:var(--fond);border-radius:8px;padding:9px;display:flex;flex-wrap:wrap;align-content:flex-start;gap:6px}
.chip{display:inline-flex;flex-direction:column;font-weight:800;font-size:13.5px;padding:4px 9px;border-radius:6px;background:#e6e6e6;max-width:100%}
.chip small{font-weight:600;font-size:11.5px;line-height:1.25}
.chip.Must{background:var(--jaune)}.chip.Should{background:var(--bleuc);color:var(--bleu)}
.leg{display:flex;gap:10px;margin-top:10px}.leg .chip{font-size:13px;padding:3px 10px}
/* won't */
.wont{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.wont div{border-top:5px solid var(--rouge);background:#fbf3f3;border-radius:0 0 8px 8px;padding:16px 18px}
.wont h4{font-size:19px;line-height:1.25;margin-bottom:8px}.wont p{font-size:15px;color:var(--gris);line-height:1.42}
/* POUR */
.pour{display:grid;grid-template-columns:repeat(4,1fr);gap:16px}.pour.n3{grid-template-columns:repeat(3,1fr)}
.pr4{background:var(--fond);border-radius:8px;padding:18px}
.pr4 h4{font-size:22px;margin-bottom:10px;color:var(--gris)}.pr4 h4{font-weight:700}
.pr4 h4:first-letter{color:var(--bleu);font-size:42px;font-weight:800}
.pr4 p{font-size:15px;line-height:1.45;color:var(--gris);margin-bottom:10px}
/* traçabilité */
.trs .corps{padding-top:8px}.trs h2{font-size:28px;margin-bottom:10px}
.tr{border-collapse:collapse;width:100%;font-size:13.5px}
.tr th{background:var(--bleu);color:#fff;padding:5px 6px;font-size:13px}
.tr td{border-bottom:1px solid var(--filet);padding:3.5px 6px;text-align:center;color:var(--bleu);font-size:14px}
.tr td.l,.tr th.l{text-align:left}.tr td.l{color:var(--noir)}
.tr .p{font-size:11px;padding:1px 6px;width:24px;text-align:center}
/* hypothèses */
.hl{list-style:none}.hl li{font-size:17px;line-height:1.4;padding:10px 0 10px 26px;border-bottom:1px solid var(--filet);position:relative}
.hl li::before{content:"?";position:absolute;left:0;top:10px;font-weight:800;color:var(--bleu)}
.hl.r li::before{content:"!";color:var(--rouge)}
/* navigation */
#ui{position:fixed;left:0;right:0;bottom:0;height:4px;background:#333}#prog{height:100%;background:var(--jaune);transition:width .25s}
#num{position:fixed;right:16px;bottom:12px;color:#aaa;font:600 13px 'Noto Sans',Arial,sans-serif}
.notes{display:none}
body.np .slide.on .notes{display:block;position:absolute;left:56px;right:56px;bottom:14px;font-size:14px;background:#fff8cc;padding:6px 12px;border-radius:6px}
#aide{position:fixed;left:16px;bottom:12px;color:#777;font:13px 'Noto Sans',Arial,sans-serif}
@media print{
  @page{size:1280px 720px;margin:0}
  html,body{background:#fff;overflow:visible;height:auto}
  #deck{position:static;transform:none!important;width:1280px;height:auto}
  .slide{position:relative;display:flex!important;width:1280px;height:720px;break-after:page}
  #ui,#num,#aide{display:none}
}
"""

JS = """
const S=[...document.querySelectorAll('.slide')],deck=document.getElementById('deck');let i=0;
function fit(){const k=Math.min(innerWidth/1280,innerHeight/720);deck.style.transform=`translate(-50%,-50%) scale(${k})`}
function go(n){i=Math.max(0,Math.min(S.length-1,n));S.forEach((s,k)=>s.classList.toggle('on',k===i));
 document.getElementById('prog').style.width=(100*(i+1)/S.length)+'%';document.getElementById('num').textContent=(i+1)+' / '+S.length;history.replaceState(null,'','#'+(i+1))}
addEventListener('keydown',ev=>{const k=ev.key;
 if(['ArrowRight','ArrowDown','PageDown',' ','Enter'].includes(k)){ev.preventDefault();go(i+1)}
 else if(['ArrowLeft','ArrowUp','PageUp','Backspace'].includes(k)){ev.preventDefault();go(i-1)}
 else if(k==='Home')go(0);else if(k==='End')go(S.length-1);
 else if(k==='f'||k==='F'){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
 else if(k==='n'||k==='N')document.body.classList.toggle('np')});
addEventListener('click',ev=>{if(ev.target.closest('a'))return;go(ev.clientX>innerWidth/3?i+1:i-1)});
let tx=null;addEventListener('touchstart',ev=>tx=ev.touches[0].clientX);
addEventListener('touchend',ev=>{if(tx===null)return;const d=ev.changedTouches[0].clientX-tx;if(Math.abs(d)>40)go(d<0?i+1:i-1);tx=null});
addEventListener('resize',fit);fit();go((parseInt(location.hash.slice(1))||1)-1);
"""


def page():
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow">
<title>IKÉASTRE · Backlog fonctionnel</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<main id="deck">{''.join(slides())}</main>
<div id="ui"><div id="prog"></div></div><div id="num"></div>
<div id="aide">← → pour naviguer · F plein écran · N notes</div>
<script>{JS}</script></body></html>"""


if __name__ == "__main__":
    h = ICI / "index.html"
    h.write_text(page(), encoding="utf-8")
    print("Site :", h.name)
    print("PDF :", B.pdf(h, ICI / f"{NOM}.pdf").name)
