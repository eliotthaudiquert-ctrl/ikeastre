"""Dossier final IKÉASTRE (cours Cadrage stratégique & roadmap, dépôt du 19/01/2027).

Assemble en un seul PDF A4 le plan du dossier final (fiche « Détail livrable – évaluations », Moodle) :
couverture, sommaire, synthèse de cadrage en introduction, parties 01 à 07, annexes.
Pages écrites ici : couverture, sommaire, synthèse, parties 01 et 02, intercalaires des parties 03 à 07 et des annexes.
Pages reprises telles quelles : PDF des dossiers 13, 15, 16, 17, 20, 21, 22, 23 (régénérés par leur propre build.py).
Rien de nouveau n'est décidé ici : tout vient des livrables de l'équipe.
Usage : python build.py  →  « Dossier final IKÉASTRE.pdf »
"""
import html
import platform
import subprocess
import tempfile
from pathlib import Path

import pymupdf

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
SORTIE = ICI / "Dossier final IKÉASTRE.pdf"
VERSION = "Version du 18/12/2026"

# --------------------------------------------------------------------------- morceaux du dossier
# (clé, source) : source = "html" pour une page écrite ici, sinon (chemin PDF, liste de pages 0-based ou None = toutes)
PDF = {
    "pp": ("13 Parties prenantes/Parties prenantes IKEA.pdf", None),
    "note": ("15 Note de cadrage/Note de cadrage IKEA.pdf", [0, 1, 2]),
    "backlog": ("16 Backlog/Backlog IKEA.pdf", None),
    "matrices": ("20 Matrices/Matrices IKEA.pdf", None),
    "faisa": ("21 Faisabilité et risques/Faisabilité et risques IKEA.pdf", None),
    "eco": ("22 Écologie, inclusion et droits/Écologie, inclusion et droits IKEA.pdf", None),
    "roadmap": ("23 Roadmap et rétroplanning/Roadmap et rétroplanning IKEA.pdf", None),
    "journal": ("15 Note de cadrage/Note de cadrage IKEA.pdf", [3]),
    "repart": ("17 Répartition des tâches/Répartition des tâches IKEA.pdf", None),
}
ORDRE = ["cover", "sommaire", "synthese", "p01", "p02", "pp", "i03", "note", "i04", "backlog", "matrices",
         "i05", "faisa", "i06", "eco", "i07", "roadmap", "iann", "journal", "repart"]


def nb_pages(cle):
    if cle not in PDF:
        return 1
    chemin, pages = PDF[cle]
    return len(pages) if pages else len(pymupdf.open(RACINE / chemin))


DEBUT = {}
_n = 1
for _c in ORDRE:
    DEBUT[_c] = _n
    _n += nb_pages(_c)
TOTAL = _n - 1


def p(cle, k=1):
    """Numéro de page (dans le dossier) de la k-ième page d'un morceau."""
    return DEBUT[cle] + k - 1


def pp_(cle, a, b=None):
    return f"p. {p(cle, a)}" + (f"-{p(cle, b)}" if b and b != a else "")


def e(s):
    return html.escape(s, quote=False)


def R(*n):
    return '<span class="ref">' + "".join(f"[{k}]" for k in n) + "</span>"


# --------------------------------------------------------------------------- style commun
CSS = """
:root{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:297mm;height:210mm}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#fff;font-size:9.4px;line-height:1.36;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 landscape;margin:0}
.pg{width:297mm;height:210mm;padding:0 0 0;position:relative;overflow:hidden}
.topbar{height:22px;background:var(--noir);color:#fff;font-size:9px;display:flex;align-items:center;justify-content:space-between;padding:0 10mm}
.topbar .ctr::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--jaune);margin-right:6px}
.in{padding:5mm 10mm 0}
.nav{display:flex;align-items:center;gap:14px;margin-bottom:4px}.nav img{height:20px}.crumbs{font-size:10px;color:var(--gris)}.crumbs b{color:var(--noir)}
.eyebrow{color:var(--bleu);font-weight:700;font-size:10.5px}
h1{font-size:19px;font-weight:800;letter-spacing:-.4px;margin:1px 0 3px;line-height:1.15}
.lead{font-size:10.2px;color:var(--gris);max-width:250mm;margin-bottom:6px}
h2{font-size:11px;font-weight:800;color:var(--bleu);margin:0 0 4px;display:flex;align-items:center;gap:6px}
h2 .n{background:var(--noir);color:#fff;font-size:8.5px;width:16px;height:16px;border-radius:50%;display:inline-flex;align-items:center;justify-content:center}
.ref{color:var(--bleu);font-weight:700;font-size:7.8px}
.box{border:1px solid var(--filet);border-top:3px solid var(--bleu);padding:6px 8px;background:#fff}
.box b{font-weight:800}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.tag{display:inline-block;font-size:7.6px;font-weight:800;padding:0 5px;border-radius:2px;background:#fff1a8;color:#5c4b00;vertical-align:1px}
table{width:100%;border-collapse:collapse}
th{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.8px}
td{border-bottom:1px solid var(--filet);padding:3px 5px;vertical-align:top}
td.f{font-weight:700}
ul.l{list-style:none}ul.l li{padding:1.6px 0 1.6px 10px;position:relative}
ul.l li::before{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;background:var(--bleu);border-radius:50%}
.src{font-size:7.8px;color:var(--gris);margin-top:5px}.src b{color:var(--bleu)}
.foot{position:absolute;left:10mm;right:10mm;bottom:6mm;display:flex;justify-content:space-between;font-size:8px;color:var(--doux);border-top:1px solid var(--filet);padding-top:3px}
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'
LOGO = (RACINE / "assets" / "ikea-logo.png").as_uri()
TOP = ('<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span>'
       '<span>Dossier final · Cadrage stratégique &amp; roadmap</span></div>')


def doc(corps, extra_css=""):
    return f"<!doctype html><html lang='fr'><head><meta charset='utf-8'>{FONTS}<style>{CSS}{extra_css}</style></head><body>{corps}</body></html>"


def nav(crumb):
    return f'<div class="nav"><img src="{LOGO}" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Dossier final › <b>{crumb}</b></span></div>'


# --------------------------------------------------------------------------- couverture
def cover():
    css = """
.cv{height:210mm;display:grid;grid-template-columns:1.25fr 1fr}
.cl{background:var(--bleu);color:#fff;padding:16mm 14mm;display:flex;flex-direction:column;justify-content:space-between}
.cl img{height:34px;align-self:flex-start;background:#fff;padding:5px 7px;border-radius:3px}
.cl .k{display:inline-block;background:var(--jaune);color:var(--noir);font-weight:800;font-size:11px;padding:3px 9px;border-radius:2px;margin-bottom:12px}
.cl h1{font-size:36px;line-height:1.08;letter-spacing:-1px;color:#fff;max-width:150mm}
.cl p{font-size:13px;opacity:.92;margin-top:10px;max-width:140mm}
.cr{padding:16mm 12mm;display:flex;flex-direction:column;justify-content:space-between;background:#f5f5f5}
.cr dl{display:grid;grid-template-columns:34mm 1fr;gap:6px 8px;font-size:11px}
.cr dt{color:var(--doux);font-weight:600}.cr dd{font-weight:700}
.cr .ia{font-size:9px;color:var(--gris);border-top:2px solid var(--noir);padding-top:7px}
"""
    corps = f"""<div class="cv"><div class="cl"><img src="{LOGO}" alt="IKEA">
<div><span class="k">DOSSIER FINAL · BRAND EXPERIENCE 2030</span>
<h1>Faire des IKEA Compact le réflexe des 18-25 ans qui s'installent.</h1>
<p>Projet IKÉASTRE : cadrage, spécifications, faisabilité et roadmap d'un pilote dans les IKEA Compact de Limoges, Le Mans et Angers (2027-2031).</p></div>
<p style="font-size:11px">Projet fil rouge · B3 Chef de projet digital &amp; IA · Ynov</p></div>
<div class="cr"><dl>
<dt>Marque attribuée</dt><dd>IKEA</dd>
<dt>Module</dt><dd>Cadrage stratégique &amp; roadmap</dd>
<dt>Formatrice</dt><dd>Mathilde Touren</dd>
<dt>Équipe</dt><dd>Loris Demeaux<br>Tobias Ringot<br>Eliott Haudiquert</dd>
<dt>Dépôt</dt><dd>19/01/2027 (Moodle, par chaque membre)</dd>
<dt>Version</dt><dd>{VERSION[11:]} · {TOTAL} pages</dd>
</dl>
<div class="ia">Concept académique indépendant, non affilié à IKEA. Visuels de campagne : maquettes de l'équipe, noms et prix fictifs.<br>
Usage de l'IA : recherche de sources, rédaction et mise en page faites avec Claude à partir de nos décisions ; chiffres sourcés et datés dans chaque partie ; relecture par l'équipe.</div></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- sommaire
def sommaire():
    lignes = [
        ("", "Synthèse de cadrage", "Besoin, objectifs, périmètre, arbitrages, risques et trajectoire retenue", p("synthese")),
        ("01", "Contexte et reformulation", "La marque et son contexte, vision en 3 phrases, demande, problème et besoin", p("p01")),
        ("02", "Enjeux et objectifs", "Enjeux, publics, 4 objectifs SMART et KPI, parties prenantes", p("p02")),
        ("03", "Cadrage du projet", "Note de cadrage : périmètre, hypothèses, contraintes, arbitrages", p("i03")),
        ("04", "Spécifications fonctionnelles", "Backlog de 16 fonctionnalités, matrice complète, matrice de traçabilité", p("i04")),
        ("05", "Faisabilité et risques", "Matrice de faisabilité, registre des risques, ajustements de périmètre", p("i05")),
        ("06", "Écologie, inclusion, accessibilité, droits", "Mesures par enjeu, droits des contenus, conformité", p("i06")),
        ("07", "Roadmap et rétroplanning", "Phases, jalons et livrables, Gantt, méthode, RACI, fiches des profils", p("i07")),
        ("A-B", "Annexes", "Journal simulé des échanges avec le commanditaire ; répartition du travail dans l'équipe", p("iann")),
    ]
    rows = "".join(f'<div class="sl"><span class="sn">{n or "◆"}</span><div><b>{e(t)}</b><i>{e(d)}</i></div><span class="sp">{pg}</span></div>' for n, t, d, pg in lignes)
    css = """
.sl{display:grid;grid-template-columns:20mm 1fr 18mm;align-items:center;border-bottom:1px solid var(--filet);padding:9px 0}
.sn{font-size:22px;font-weight:800;color:var(--bleu)}
.sl b{display:block;font-size:14px;font-weight:800}.sl i{display:block;font-style:normal;color:var(--gris);font-size:10px}
.sp{font-size:15px;font-weight:800;text-align:right}
"""
    corps = f"""<div class="pg">{TOP}<div class="in">{nav("Sommaire")}
<div class="eyebrow">Sommaire</div><h1>Un seul dossier, enrichi à chaque séance.</h1>
<p class="lead">Ordre du plan du dossier final. Les parties 03 à 07 reprennent nos livrables tels quels ; chaque intercalaire indique où se trouve chaque élément attendu. Les sources sont citées et datées dans chaque partie.</p>
{rows}</div>
<div class="foot"><span>Équipe IKÉASTRE · Loris, Tobias, Eliott</span><span>{VERSION}</span></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- synthèse de cadrage
def synthese():
    css = ".in{zoom:1.2}.sy{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}.sy .box{min-height:58mm}.sy h3{font-size:11.5px;font-weight:800;margin-bottom:3px}.sy h3 span{color:var(--bleu);margin-right:4px}.sy p,.sy li{font-size:9.4px}.k{font-weight:800;color:var(--bleu)}"
    corps = f"""<div class="pg">{TOP}<div class="in">{nav("Synthèse de cadrage")}
<div class="eyebrow">Introduction · synthèse de cadrage</div>
<h1>L'accès s'ajoute au prix : rapprocher les IKEA Compact des 18-25 ans.</h1>
<p class="lead">Ce que le dossier établit, en une page. Chaque bloc renvoie à la partie qui le détaille.</p>
<div class="sy">
<div class="box"><h3><span>1</span>Besoin</h3><p>Demande initiale : rapprocher IKEA de la génération Z, notamment par l'humour. Problème : l'accès s'ajoute au prix (29 % des 18-26 ans sans permis, Compact en zone commerciale). <b>Besoin réel</b> : s'équiper vite, sans voiture, en étant sûr de son choix. Cible : « Premier chez-moi », persona Léa, 23 ans.</p><p class="k" style="margin-top:4px">→ Parties 01 et 02, {pp_("p01", 1)}-{p("p02")}</p></div>
<div class="box"><h3><span>2</span>Objectifs au 31/12/2031</h3><ul class="l"><li><b>×2</b> nouveaux clients 18-25 ans par Compact et par an (business)</li><li><b>25 %</b> de ces nouveaux clients venus par la campagne (marketing)</li><li><b>85 %</b> de 18-25 ans satisfaits (expérience)</li><li><b>2 contenus sur 3</b> publiés par d'autres qu'IKEA (notoriété)</li></ul><p>Départ des KPI mesuré en 2027.</p><p class="k" style="margin-top:4px">→ Partie 02, {pp_("p02", 1)}</p></div>
<div class="box"><h3><span>3</span>Périmètre</h3><p><b>Inclus</b> (pilote 2028, 3 Compact) : pièce projetée au sol, prix livré chez soi, reprise immédiate, kit premier appart et avantage étudiant, venir et repartir sans voiture, campagne décalée ; café coworking à Angers ; DJ sets et ateliers chaque trimestre. <b>Exclu</b> : grands IKEA, refonte de l'appli, vélo cargo. <b>Différé</b> : coworking à Limoges et au Mans.</p><p class="k" style="margin-top:4px">→ Parties 03 et 04, {pp_("note", 2)} et {pp_("backlog", 1, 4)}</p></div>
<div class="box"><h3><span>4</span>Arbitrages</h3><ul class="l"><li>Les <b>IKEA Compact</b> desservis en bus ou tram, plutôt que les grands IKEA.</li><li>La <b>pièce projetée en magasin</b>, plutôt que la réalité augmentée seule sur téléphone.</li><li>Un <b>pilote de 6 mois</b> avant d'ouvrir de nouveaux Compact.</li><li>Après faisabilité : vélo cargo abandonné, café à Angers seulement, soirées trimestrielles.</li></ul><p class="k" style="margin-top:4px">→ Parties 03 et 05, {pp_("note", 2)} et {pp_("faisa", 4)}</p></div>
<div class="box"><h3><span>5</span>Risques principaux</h3><ul class="l"><li>IKEA ne partage pas ses données : accord à signer au 31/03/2027.</li><li>La pièce projetée sert peu ou ne marche pas : prototype testé en 2027.</li><li>L'humour est mal reçu : 2 groupes tests.</li><li>La boucle de contenus ne démarre pas : micro-influenceurs à chaque lancement.</li></ul><p>12 risques et 4 opportunités au registre.</p><p class="k" style="margin-top:4px">→ Partie 05, {pp_("faisa", 3)}</p></div>
<div class="box"><h3><span>6</span>Trajectoire retenue</h3><p><b>2027</b> études et prototype · <b>2028</b> pilote de juin à novembre dans les 3 Compact, bilan remis le <b>15/12/2028</b> (date cible) · <b>2029-2030</b> généraliser · <b>2030-2031</b> ouvrir en villes étudiantes. Budget études + pilote : <b>292 552 à 322 552 € HT</b>. Méthode hybride : jalons fixes, sprints de 2 semaines.</p><p class="k" style="margin-top:4px">→ Partie 07, {pp_("roadmap", 1, 4)}</p></div>
</div></div>
<div class="foot"><span>Sources des chiffres : note de cadrage (partie 03) et parties 05 à 07</span><span>{VERSION}</span></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- partie 01
SRC01 = [
    "Ingka, Choose France, 01/06/2026 : 35 M€ sur 2026-2030, « 10 additional locations » — ingka.com",
    "Ingka Group, rapport annuel FY25 : « store visitation growing by 1.3% » — ingka.com",
    "Presse-citron, 02/09/2026 : baisse de prix sur 450 références, de −16 à −25 % — presse-citron.net (repris du dossier de Loris, R3)",
    "Trustpilot, avis IKEA, consultés le 23/11/2026 : 1,4/5 sur 31 411 avis — fr.trustpilot.com (repris du dossier de Loris, R10)",
    "Reuters via Boursorama, 06/05/2019 : « Nous voulons servir les clients qui nous apprécient mais qui pensent qu'Ikea est trop loin » — boursorama.com",
    "Harris Interactive / Institut Montaigne, « Les jeunes et le permis de conduire », mars 2022, 1 010 jeunes de 18 à 26 ans — tolunacorporate.com",
    "Arthur D. Little / Ecomaison, 06/06/2023 : « 50% des 17-28 ans ont récemment adopté la seconde-main » — ecomaison.com",
    "OpinionWay pour Orisha, CB News, 21/04/2026, 1 604 jeunes de 15 à 25 ans — cbnews.fr",
    "Insee Première n° 2073, 30/09/2025 (mobilité résidentielle) ; Insee Références « Formations et emploi », 12/02/2025 (retours chez les parents) — insee.fr",
    "Adresses ikea.com/fr/fr/stores (15/12/2026) ; distances à vol d'oiseau estimées avec OpenStreetMap : 6,2 à 7,9 km de la mairie",
]


def p01():
    css = ".in{zoom:1.2}.c3{display:grid;grid-template-columns:1.05fr 1fr;gap:9px}.ctx td{font-size:9.2px}.ctx td:first-child{font-weight:800;color:var(--bleu);white-space:nowrap;width:22mm}.v3 .box{margin-bottom:5px}.v3 .box b{color:var(--bleu)}"
    ctx = [
        ("10 Compact", f"IKEA mise sur des petits magasins : 3 IKEA Compact ouverts (Limoges, Le Mans, Angers), 10 de plus prévus d'ici 2030, 35 M€ investis sur 2026-2030 {R(1)}."),
        ("+1,3 %", f"Les visites du groupe IKEA n'ont progressé que de 1,3 % en 2025 {R(2)}."),
        ("450 prix", f"IKEA a déjà baissé le prix de 450 références en 2026 {R(3)} : une remise de plus n'est pas un levier différenciant."),
        ("1,4/5", f"Avis clients sur Trustpilot (31 411 avis) : la livraison et le montage reviennent dans les avis négatifs {R(4)}."),
        ("« trop loin »", f"IKEA reconnaît que des clients jugent ses magasins trop loin {R(5)} ; les 3 Compact sont à 6-8 km de la mairie, en zone commerciale {R(10)}."),
        ("29 %", f"des 18-26 ans n'ont pas le permis {R(6)} ; la moitié des 17-28 ans s'est mise à l'occasion {R(7)} ; 59 % des 15-25 ans s'appuient sur les réseaux sociaux pour acheter {R(8)}."),
    ]
    ctx_rows = "".join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a, b in ctx)
    src = "".join(f"<b>[{k}]</b> {e(s)} " for k, s in enumerate(SRC01, 1))
    corps = f"""<div class="pg">{TOP}<div class="in">{nav("Partie 01 · Contexte et reformulation")}
<div class="eyebrow">Partie 01 · Contexte et reformulation</div>
<h1>Une demande sur l'humour, un besoin d'accès.</h1>
<p class="lead">La marque et son contexte à partir de sources datées, notre vision en trois phrases, puis la demande reformulée. Le journal simulé des échanges qui a permis cette reformulation est en annexe A ({pp_("journal", 1)}).</p>
<div class="c3"><div>
<h2><span class="n">1</span>La marque et son contexte</h2>
<table class="ctx">{ctx_rows}</table>
<h2 style="margin-top:7px"><span class="n">2</span>Travaux préalables de l'équipe</h2>
<p style="font-size:9.2px;color:var(--gris)">Segmentation Gen Z et personas Léa, Noah, Inès (dossiers 02, 03, 08), veille stratégique sur les magasins compacts (17 informations sourcées, dossier 09), hypothèses tirées d'avis en ligne (dossier 10, aucune validée : à tester en 2027), positionnement « À ta mesure, pas au prix du sur-mesure » (dossier 11).</p>
</div><div class="v3">
<h2><span class="n">3</span>Vision en trois phrases</h2>
<div class="box"><b>Expérience souhaitée.</b> Se projeter chez soi avant d'acheter et s'équiper simplement, sans voiture, dans un magasin où l'on vient aussi pour travailler, créer et se retrouver.</div>
<div class="box"><b>Cible prioritaire.</b> Les 18-25 ans qui s'installent pour la première fois (segment « Premier chez-moi », persona Léa, 23 ans, studio de 24 m², 700 € pour s'installer).</div>
<div class="box"><b>Ambition.</b> Devenir le réflexe des 18-25 ans à chaque emménagement, en commençant par les IKEA Compact.</div>
<h2 style="margin-top:6px"><span class="n">4</span>Demande, problème, besoin</h2>
<table><tr><td class="f" style="width:24mm">Demande initiale</td><td>Rapprocher IKEA de la génération Z, par l'humour mais aussi des rencontres : DJ sets, coffee shop coworking, ateliers, communication décalée.</td></tr>
<tr><td class="f">Problème rencontré <span class="tag">À VÉRIFIER</span></td><td>L'accès s'ajoute au prix : pas de voiture, magasin loin, livraison et montage. Aucune étude ne compare accès et prix pour les meubles : les entretiens 2027 trancheront.</td></tr>
<tr><td class="f">Besoin réel</td><td>S'équiper vite, sans voiture, en étant sûr de son choix. Un besoin qui revient : on déménage le plus vers 25 ans, et 4 jeunes sur 10 partis de chez leurs parents y reviennent au moins une fois {R(9)}.</td></tr></table>
</div></div>
<p class="src">{src}</p></div>
<div class="foot"><span>Partie 01 · Contexte et reformulation</span><span>{VERSION}</span></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- partie 02
def p02():
    css = ".in{zoom:1.22}.c2{display:grid;grid-template-columns:1fr 1.55fr;gap:9px}.ob td{font-size:8.9px}.ob td.c{font-weight:800;color:var(--bleu);white-space:nowrap}"
    obj = [
        ("Business", "Doubler le nombre de nouveaux clients de 18 à 25 ans par IKEA Compact et par an.", "Premiers achats de 18-25 ans dans un Compact ÷ Compact ouverts (comptes IKEA, trimestriel)", "À mesurer en 2027", "×2 (choix d'équipe)"),
        ("Marketing", "Un nouveau client de 18 à 25 ans sur quatre arrive par la campagne.", "Nouveaux clients 18-25 ans avec un code de campagne ÷ nouveaux clients 18-25 ans (caisse, mensuel)", "0 (campagne inexistante)", "25 %"),
        ("Expérience (UX)", "85 % des 18-25 ans satisfaits après leur passage dans un Compact.", "Notes de 4 ou 5 sur 5 ÷ réponses de 18-25 ans (questionnaire dans l'appli, mensuel)", "À mesurer en 2027", "85 %"),
        ("Notoriété", "2 contenus sur 3 sur les Compact publiés par d'autres qu'IKEA.", "Contenus non publiés par IKEA ÷ total des contenus sur les Compact (écoute sociale, mensuel)", "À mesurer en 2027", "2 sur 3 (choix d'équipe)"),
    ]
    ob = "".join(f'<tr><td class="f">{a}</td><td>{b}</td><td>{c}</td><td>{d}</td><td class="c">{f}</td></tr>' for a, b, c, d, f in obj)
    corps = f"""<div class="pg">{TOP}<div class="in">{nav("Partie 02 · Enjeux et objectifs")}
<div class="eyebrow">Partie 02 · Enjeux et objectifs</div>
<h1>Faire venir les 18-25 ans au Compact, et le prouver en chiffres.</h1>
<p class="lead">Les enjeux, les publics, les 4 objectifs SMART et leurs KPI. La carte complète des 17 parties prenantes suit ({pp_("pp", 1, nb_pages("pp"))}).</p>
<div class="c2"><div>
<h2><span class="n">1</span>Enjeux</h2>
<div class="box" style="margin-bottom:5px"><b>Business.</b> Attirer une clientèle jeune dans les Compact, le format sur lequel IKEA investit d'ici 2030.</div>
<div class="box" style="margin-bottom:5px"><b>Marketing.</b> Être cité par les jeunes eux-mêmes : les 15-25 ans font plus confiance aux avis d'utilisateurs (82 %) qu'aux influenceurs (62 %) (OpinionWay pour Orisha, CB News, 27/10/2026).</div>
<div class="box"><b>Expérience (UX).</b> Se projeter, connaître le prix livré, venir et repartir sans voiture : lever les freins avant, pendant et après l'achat.</div>
<h2 style="margin-top:7px"><span class="n">2</span>Publics concernés</h2>
<ul class="l"><li><b>Cible prioritaire</b> : les 18-25 ans qui s'installent pour la première fois (Léa, 23 ans).</li><li><b>Publics proches</b> : Noah, 19 ans, en colocation ; Inès, 27 ans, première maison (hors cible prioritaire). Profils de travail, pas issus d'entretiens.</li><li><b>Publics internes</b> : équipes des Compact, équipes digitales IKEA.</li></ul>
<h2 style="margin-top:7px"><span class="n">3</span>Parties prenantes principales</h2>
<p style="font-size:9.2px">Ingka (IKEA France) : influence et intérêt forts, commanditaire. Équipes digitales (appli, Kreativ) : influence forte. Directions et salariés des Compact, centres commerciaux, fournisseur de projection, mairies et réseaux de transport. Niveaux = estimation d'équipe.</p>
</div><div>
<h2><span class="n">4</span>Objectifs SMART et KPI · échéance 31/12/2031</h2>
<table class="ob"><tr><th style="width:15%">Enjeu</th><th style="width:27%">Objectif</th><th>KPI (formule, source, fréquence)</th><th style="width:15%">Départ</th><th style="width:13%">Cible</th></tr>{ob}</table>
<p style="font-size:8.8px;color:var(--gris);margin-top:5px"><b>SMART</b> : spécifique (18-25 ans, Compact), mesurable (KPI et formule), atteignable (départ mesuré en 2027, repère pour chaque cible), réaliste (pilote avant généralisation), temporel (jalons fin 2027 et fin 2028, décision en 2030, cibles au 31/12/2031). Repères et sources de chaque cible : note de cadrage, {pp_("note", 1)}. Indicateurs de suivi reliés aux jalons : partie 07, {pp_("roadmap", 1)}.</p>
<p style="font-size:8.8px;color:var(--gris);margin-top:4px">Le tableau de la séance 02 (dossier 14, 3 objectifs à 2030) a été remplacé par ces 4 objectifs à 2031 dans la note de cadrage du 15/12.</p>
</div></div></div>
<div class="foot"><span>Partie 02 · Enjeux et objectifs</span><span>{VERSION}</span></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- intercalaires
INTER = {
    "i03": ("03", "Cadrage du projet", "La note de cadrage du 15/12, ajustée le 18/12 après la faisabilité.",
            [("Périmètre inclus, exclu et différé, justifié", "note", 2),
             ("Hypothèses, contraintes, dépendances, questions ouvertes", "note", 2),
             ("Au moins 2 arbitrages argumentés (3 : Compact, projection en magasin, pilote avant ouverture)", "note", 2),
             ("Risques, trajectoire et budget résumés, 34 sources datées", "note", 3)],
            ["La note de cadrage sert aussi de synthèse : elle reprend besoin et objectifs (parties 01 et 02).",
             "Le journal simulé qui l'accompagne est en annexe A."]),
    "i04": ("04", "Spécifications fonctionnelles", "Le backlog (séance 04) et ses matrices (séance 05).",
            [("User stories et fonctionnalités : 16 fonctionnalités, 23 user stories", "backlog", 1),
             ("Priorités MoSCoW : 6 Must, 7 Should, 3 Could, Won't justifiés", "backlog", 1),
             ("Critères d'acceptation vérifiables (Étant donné / Quand / Alors)", "backlog", 1),
             ("Critères d'accessibilité (WCAG 2.2 / RGAA)", "backlog", 1),
             ("Matrice complète : dimensions à vérifier et conclusion par fonctionnalité", "matrices", 1),
             ("Matrice de traçabilité : besoin → objectif → fonctionnalité → critère", "matrices", 2)],
            ["Périmètre ajusté le 18/12 reporté dans le backlog (F08 Angers, F09 trimestriel) et les matrices.",
             "F16 « obtenir de l'aide », proposée en séance 05, ajoutée au backlog le 18/12."]),
    "i05": ("05", "Faisabilité et risques", "L'analyse de faisabilité de la séance 06.",
            [("Faisabilité technique, budgétaire, temporelle ; ressources et compétences", "faisa", 1),
             ("Matrice de faisabilité : 8 fonctionnalités (4 demandées)", "faisa", 2),
             ("Registre : 12 risques et 4 opportunités, prévention et responsable (3 demandés)", "faisa", 3),
             ("3 ajustements de périmètre justifiés (2 demandés)", "faisa", 4)],
            ["Budget études + pilote ramené de 403 720-493 720 € à 292 552-322 552 € HT.",
             "Chaque case de la matrice : une phrase ou « à vérifier », jamais de valeur inventée."]),
    "i06": ("06", "Écologie, inclusion, accessibilité, droits et autorisations", "Les points sensibles repérés, et qui les vérifie.",
            [("Sobriété numérique, inclusion et accessibilité, par fonctionnalité", "eco", 1),
             ("Droits des images, vidéos, sons et textes utilisés : sources et vérifications", "eco", 2),
             ("Points de conformité : RGPD, AI Act, accessibilité, son, hygiène", "eco", 1)],
            ["On repère, on ne certifie pas : la vérification revient au DPO, au juridique et aux magasins.",
             "Points encore ouverts : licence de chaque clip Mixkit, photos de départ des faux produits."]),
    "i07": ("07", "Roadmap et rétroplanning", "La planification, à partir de la date cible du 15/12/2028.",
            [("Initiatives priorisées en 4 phases ; jalons ◆ et livrables ■ distingués", "roadmap", 1),
             ("Indicateurs de suivi et de réussite reliés aux objectifs", "roadmap", 1),
             ("Rétroplanning type Gantt construit depuis la date cible, dépendances, responsables", "roadmap", 2),
             ("Méthode de gestion de projet (hybride) et critères de passage aux jalons", "roadmap", 3),
             ("Matrice RACI", "roadmap", 3),
             ("Fiches des 9 profils", "roadmap", 4)],
            ["Dates et durées = choix d'équipe, à confirmer avec IKEA.",
             "Chemin critique : l'accord sur les données (J1, 31/03/2027)."]),
    "iann": ("A-B", "Annexes", "Ce qui documente notre démarche.",
             [("A · Journal simulé des échanges avec le commanditaire (demande questionnée puis reformulée)", "journal", 1),
              ("B · Répartition du travail dans l'équipe (backlog, points d'effort)", "repart", 1)],
             ["Le commanditaire est un rôle simulé : aucun contact réel avec IKEA.",
              "Les fiches de contribution individuelles sont déposées à part par chaque membre."]),
}


def inter(cle):
    num, titre, sous, attendus, retenir = INTER[cle]
    css = """
.iw{display:grid;grid-template-columns:95mm 1fr;height:calc(210mm - 22px)}
.il{background:var(--bleu);color:#fff;padding:14mm 10mm;display:flex;flex-direction:column;justify-content:space-between}
.il .nb{font-size:80px;font-weight:800;line-height:1;color:var(--jaune);letter-spacing:-3px}
.il h1{color:#fff;font-size:25px;line-height:1.12;margin-top:6px}
.il p{opacity:.9;font-size:11px;margin-top:6px}
.ir{padding:14mm 12mm}
.ir h2{font-size:12px;margin-bottom:6px}
.at{display:grid;grid-template-columns:7mm 1fr 18mm;align-items:center;border-bottom:1px solid var(--filet);padding:6px 0;font-size:11px}
.at .ok{width:15px;height:15px;border-radius:50%;background:var(--bleu);color:#fff;font-size:10px;display:inline-flex;align-items:center;justify-content:center;font-weight:800}
.at .pg2{text-align:right;font-weight:800;color:var(--bleu)}
.rt{margin-top:12px;background:#f5f5f5;border-left:4px solid var(--jaune);padding:7px 10px;font-size:10.5px}
.rt li{margin:2px 0 2px 14px}
"""
    at = "".join(f'<div class="at"><span class="ok">✓</span><span>{e(t)}</span><span class="pg2">p. {p(c, k)}</span></div>' for t, c, k in attendus)
    rt = "".join(f"<li>{e(x)}</li>" for x in retenir)
    corps = f"""{TOP}<div class="iw"><div class="il"><div><div class="nb">{num}</div><h1>{e(titre)}</h1><p>{e(sous)}</p></div>
<img src="{LOGO}" alt="IKEA" style="height:24px;align-self:flex-start;background:#fff;padding:4px 6px;border-radius:3px"></div>
<div class="ir"><h2>Ce que le plan du dossier demande, et où le trouver</h2>{at}
<div class="rt"><b>À retenir</b><ul>{rt}</ul></div></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- assemblage
def chrome():
    if platform.system() == "Darwin":
        for app in ("Google Chrome", "Brave Browser"):
            pa = Path(f"/Applications/{app}.app/Contents/MacOS/{app}")
            if pa.exists():
                return str(pa)
    return r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def rendu(html_txt, tmp, nom):
    h = Path(tmp) / f"{nom}.html"
    h.write_text(html_txt, encoding="utf-8")
    out = Path(tmp) / f"{nom}.pdf"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", h.as_uri()], check=True, capture_output=True)
    d = pymupdf.open(out)
    assert len(d) == 1, f"{nom} fait {len(d)} pages au lieu d'une"
    return d


PAGES = {"cover": cover, "sommaire": sommaire, "synthese": synthese, "p01": p01, "p02": p02}

if __name__ == "__main__":
    final = pymupdf.open()
    with tempfile.TemporaryDirectory() as tmp:
        for cle in ORDRE:
            if cle in PAGES:
                final.insert_pdf(rendu(PAGES[cle](), tmp, cle))
            elif cle in INTER:
                final.insert_pdf(rendu(inter(cle), tmp, cle))
            else:
                chemin, pages = PDF[cle]
                src = pymupdf.open(RACINE / chemin)
                for k in (pages or range(len(src))):
                    final.insert_pdf(src, from_page=k, to_page=k)
            assert len(final) == DEBUT[cle] + nb_pages(cle) - 1, cle
    # numéros de page (sauf couverture), dans la marge basse
    for i, page in enumerate(final):
        if i == 0:
            continue
        r = page.rect
        txt = f"IKÉASTRE · dossier final · {i + 1} / {TOTAL}"
        w = pymupdf.get_text_length(txt, fontname="helv", fontsize=6.5)
        page.insert_text((r.width - w - 8 * 2.835, r.height - 1.6 * 2.835), txt, fontname="helv", fontsize=6.5, color=(0.46, 0.46, 0.46))
    final.set_metadata({"title": "Dossier final IKÉASTRE · IKEA × génération Z", "author": "Loris Demeaux, Tobias Ringot, Eliott Haudiquert",
                        "subject": "Cadrage stratégique & roadmap · Brand Experience 2030"})
    final.save(SORTIE, garbage=3, deflate=True)
    print(f"PDF : {SORTIE.name} · {TOTAL} pages")
