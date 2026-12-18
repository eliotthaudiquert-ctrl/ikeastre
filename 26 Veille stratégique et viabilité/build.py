"""Dossier PFR « Veille stratégique, viabilité & choix stratégiques » (Phase 4, Bloc 1).

Cours Veille stratégique, business model & arbitrages budgétaires (B3CPD, 2026-27).
Dépôt Moodle par groupe : dimanche 20/12/2026, 18 h. Format demandé : PDF de 10 à 12 pages hors annexes.
Plan imposé par le brief PFR MARKET (phase 4) : 1 veille, 2 synthèse décisionnelle, 3 business model,
4 budget prévisionnel (minimal viable + ambitieux), 5 arbitrages, 6 recommandations.

Rien n'est inventé ici : la veille vient de ../09 Veille stratégique/veille.json (session 1, sources contrôlées),
le budget et les arbitrages viennent de la note de cadrage (15), de la faisabilité (21) et de l'écologie/droits (22).
Choix d'Eliott du 18/12/2026 : minimal viable = pilote ajusté ; ambitieux = périmètre complet d'avant les ajustements.
Usage : python build.py  →  « Veille stratégique et viabilité IKEA.pdf »
"""
import html
import json
import platform
import subprocess
import tempfile
from pathlib import Path

import pymupdf

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
SORTIE = ICI / "Veille stratégique et viabilité IKEA.pdf"
VERSION = "Version du 18/12/2026"
VEILLE = json.loads((RACINE / "09 Veille stratégique" / "veille.json").read_text(encoding="utf-8"))
L = VEILLE["lignes"]


def e(s):
    return html.escape(s, quote=False)


def V(*n):
    return '<span class="ref">' + "".join(f"[V{k}]" for k in n) + "</span>"


def R(*n):
    return '<span class="ref">' + "".join(f"[{k}]" for k in n) + "</span>"


def eur(x):
    return f"{x:,.0f}".replace(",", " ") + " €"


# --------------------------------------------------------------------------- sources hors veille
SOURCES = {
    1: "Harris Interactive / Institut Montaigne, « Les jeunes et le permis de conduire », mars 2022, 1 010 jeunes de 18 à 26 ans — tolunacorporate.com",
    2: "Arthur D. Little / Ecomaison, 06/06/2023 : « 50% des 17-28 ans ont récemment adopté la seconde-main » — ecomaison.com",
    3: "Ingka, Choose France, 01/06/2026 : 35 M€ sur 2026-2030, « 10 additional locations » — ingka.com",
    4: "OpinionWay pour Orisha, CB News, 21/04/2026, 1 604 jeunes de 15 à 25 ans — cbnews.fr/node/100417",
    5: "Baymard Institute, 15/05/2024 : « 87% of users largely avoid AR features when furniture shopping » — baymard.com",
    6: "DFS × Vertebrae, communiqué du 07/12/2020 : « 112% conversion lift » (chiffre du prestataire) — prweb.com",
    7: "IKEA France, service de reprise, consulté le 15/12/2026 : « Nous les rachetons contre un bon d'achat » — ikea.com/fr",
    8: "IKEA France, Espace seconde vie, consulté le 15/12/2026 : « des modèles d'exposition » « à prix réduit » — ikea.com/fr/fr/second-hand",
    9: "IntoTheMinds, « Combien coûte une étude de marché », 12/04/2026 — intotheminds.com",
    10: "ActiveFloor via EyeClick, prix relevés en juin 2026 (page d'un concurrent) — eyeclick.com",
    11: "Académie de Normandie, « Socle numérique de base », tarifs constatés en janvier 2021 : pose d'un vidéoprojecteur courte focale 400 à 500 € TTC, soit 417 € HT — ac-normandie.fr",
    12: "Square, budget d'ouverture d'un café, 28/10/2024 — squareup.com",
    13: "Urssaf, simulateur mon-entreprise.urssaf.fr, calcul du 18/12/2026 (entreprise de plus de 250 salariés) : CDD au SMIC, 2 402 € par mois ; cadre à 53 000 € brut, 6 355 € par mois — mon-entreprise.urssaf.fr",
    14: "Éditions Tissot, 20/10/2026, SMIC au 01/06/2026 — editions-tissot.fr",
    15: "Funbooker, DJ pour 100 personnes à 1 350 € HT ; atelier de personnalisation à partir de 2 000 € — funbooker.com",
    16: "Grille Sacem 2025-2026 des séances occasionnelles relayée par PlaySafe (vérifiée le 07/10/2026) : 178 € par DJ set, montant à confirmer sur devis Sacem — playsafe.fm",
    17: "Matriochka Influences via CB News, 07/09/2026 : prix médian de 3 000 € (10 000 à 49 999 abonnés) — cbnews.fr",
    18: "Adintime, 17/06/2026 : CPM TikTok en France « between 3 and 8 euros » (blog d'agence) — adintime.com",
    19: "APEC, « Les rémunérations des cadres », décembre 2025, gestion de projet marketing : 53 k€ brut — apec.fr",
    20: "Code du travail, art. L3121-64 : forfait de 218 jours travaillés par an au plus (Éditions Tissot, guide « Forfait jours ») — editions-tissot.fr",
    21: "Règlement (UE) 2016/679 (RGPD), art. 6 (licéité du traitement), art. 7 (consentement) et art. 35 (analyse d'impact) — eur-lex.europa.eu",
    22: "Règlement (UE) 2024/1689 sur l'IA, article 50 (transparence), applicable depuis le 02/08/2026 (Morgan Lewis, 08/2026)",
    23: "DGCCRF : exigences d'accessibilité applicables depuis le 28/06/2025 (directive (UE) 2019/882, loi n° 2023-171) ; W3C WCAG 2.2 ; DINUM RGAA 4.1.2 — economie.gouv.fr, accessibilite.numerique.gouv.fr",
    24: "Arcep et Arcom, Référentiel général de l'écoconception des services numériques (RGESN), version 2024, 78 critères — arcep.fr",
    25: "IKEA, « How do I scan a room on IKEA Kreativ? », consulté le 18/12/2026 : « By default, Wide-Angle Photo Scanning will be used » — ikea.com",
    26: "Adresses ikea.com/fr/fr/stores (15/12/2026) ; distances à vol d'oiseau estimées avec OpenStreetMap : Limoges 7,9 km, Le Mans (Ruaudin) 7,8 km, Angers (Beaucouzé) 6,2 km de la mairie ; horaires Irigo, Setram, Limoges Métropole sur transport.data.gouv.fr",
    27: "Kantar, « Time to get serious about humour in advertising », 15/08/2024 — kantar.com",
}

# --------------------------------------------------------------------------- style (DA IKÉASTRE, comme les dossiers 15 à 24)
CSS = """
:root{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a;--vert:#0a8a4a;--rouge:#c8102e;--orange:#b35c00}
*{box-sizing:border-box;margin:0;padding:0}
html,body{width:297mm;height:210mm}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#fff;font-size:9.4px;line-height:1.36;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 landscape;margin:0}
.pg{width:297mm;height:210mm;position:relative;overflow:hidden}
.topbar{height:22px;background:var(--noir);color:#fff;font-size:9px;display:flex;align-items:center;justify-content:space-between;padding:0 10mm}
.topbar .ctr::before{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--jaune);margin-right:6px}
.in{padding:5mm 10mm 0}
.nav{display:flex;align-items:center;gap:14px;margin-bottom:4px}.nav img{height:20px}.crumbs{font-size:10px;color:var(--gris)}.crumbs b{color:var(--noir)}
.eyebrow{color:var(--bleu);font-weight:700;font-size:10.5px}
h1{font-size:19px;font-weight:800;letter-spacing:-.4px;margin:1px 0 3px;line-height:1.15}
.lead{font-size:10.2px;color:var(--gris);max-width:262mm;margin-bottom:6px}
h2{font-size:11px;font-weight:800;color:var(--bleu);margin:0 0 4px;display:flex;align-items:center;gap:6px}
h3{font-size:10.4px;font-weight:800;margin-bottom:3px}
.ref{color:var(--bleu);font-weight:700;font-size:7.6px}
.box{border:1px solid var(--filet);border-top:3px solid var(--bleu);padding:6px 8px;background:#fff}
.box.j{border-top-color:var(--jaune)}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:8px}
.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
table{width:100%;border-collapse:collapse}
th{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.6px}
td{border-bottom:1px solid var(--filet);padding:3px 5px;vertical-align:top}
td.f{font-weight:700}td.r{text-align:right;white-space:nowrap}
tr.tot td{font-weight:800;border-top:2px solid var(--noir);background:#f5f5f5}
ul.l{list-style:none}ul.l li{padding:1.5px 0 1.5px 10px;position:relative}
ul.l li::before{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;background:var(--bleu);border-radius:50%}
.d{display:inline-block;font-size:7.8px;font-weight:800;padding:1px 6px;border-radius:9px;color:#fff;white-space:nowrap}
.d.ret{background:var(--vert)}.d.sur{background:var(--orange)}.d.eca{background:var(--rouge)}
.n{display:inline-block;font-size:7.6px;font-weight:800;padding:0 5px;border-radius:2px;background:#fff1a8;color:#5c4b00;white-space:nowrap}
.n.sf{background:#e6eefa;color:var(--bleu)}.n.ob{background:#fde3e3;color:#8a0e1e}
.src{font-size:7.6px;color:var(--gris);margin-top:4px}
.k{font-weight:800;color:var(--bleu)}
.foot{position:absolute;left:10mm;right:10mm;bottom:6mm;display:flex;justify-content:space-between;font-size:8px;color:var(--doux);border-top:1px solid var(--filet);padding-top:3px}
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'
LOGO = (RACINE / "assets" / "ikea-logo.png").as_uri()
TOP = ('<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span>'
       '<span>Dossier PFR · Veille stratégique, viabilité &amp; choix stratégiques</span></div>')


def doc(corps, extra_css=""):
    return f"<!doctype html><html lang='fr'><head><meta charset='utf-8'>{FONTS}<style>{CSS}{extra_css}</style></head><body>{corps}</body></html>"


def nav(crumb):
    return f'<div class="nav"><img src="{LOGO}" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Veille &amp; viabilité › <b>{crumb}</b></span></div>'


AJUSTE = """<script>
// Agrandit le contenu tant qu'il tient au-dessus du pied de page (plafond zmax) ; marque la page si elle déborde déjà.
document.fonts.ready.then(function(){const i=document.querySelector('.in'),f=document.querySelector('.foot');
const ok=()=>i.getBoundingClientRect().bottom<=f.getBoundingClientRect().top-10;
if(!ok()){document.body.insertAdjacentHTML('beforeend','<p style="font-size:2px">##DEBORDE##</p>');return;}
let z=1;while(z<ZMAX){i.style.zoom=(z+0.01).toFixed(2);if(!ok()){break;}z+=0.01;}i.style.zoom=z.toFixed(2);});
</script>"""


def page(crumb, eyebrow, titre, lead, corps, pied, css="", zmax=1.3):
    return doc(f"""<div class="pg">{TOP}<div class="in">{nav(crumb)}
<div class="eyebrow">{eyebrow}</div><h1>{titre}</h1><p class="lead">{lead}</p>
{corps}</div><div class="foot"><span>{pied}</span><span>Équipe IKÉASTRE · Loris, Tobias, Eliott · {VERSION}</span></div></div>{AJUSTE.replace("ZMAX", str(zmax))}""", css)


# --------------------------------------------------------------------------- 1. couverture
def cover():
    css = """
.cv{height:210mm;display:grid;grid-template-columns:1.25fr 1fr}
.cl{background:var(--bleu);color:#fff;padding:16mm 14mm;display:flex;flex-direction:column;justify-content:space-between}
.cl img{height:34px;align-self:flex-start;background:#fff;padding:5px 7px;border-radius:3px}
.cl .kk{display:inline-block;background:var(--jaune);color:var(--noir);font-weight:800;font-size:11px;padding:3px 9px;border-radius:2px;margin-bottom:12px}
.cl h1{font-size:34px;line-height:1.08;letter-spacing:-1px;color:#fff;max-width:155mm}
.cl p{font-size:13px;opacity:.92;margin-top:10px;max-width:140mm}
.cr{padding:16mm 12mm;display:flex;flex-direction:column;justify-content:space-between;background:#f5f5f5}
.cr dl{display:grid;grid-template-columns:34mm 1fr;gap:6px 8px;font-size:11px}
.cr dt{color:var(--doux);font-weight:600}.cr dd{font-weight:700}
.cr .ia{font-size:9px;color:var(--gris);border-top:2px solid var(--noir);padding-top:7px}
"""
    corps = f"""<div class="cv"><div class="cl"><img src="{LOGO}" alt="IKEA">
<div><span class="kk">DOSSIER PFR · BLOC 1 · PHASE 4</span>
<h1>Veille stratégique, viabilité &amp; choix stratégiques.</h1>
<p>Le projet IKÉASTRE (faire des IKEA Compact le réflexe des 18-25 ans qui s'installent) tient-il dans son environnement économique, technologique et sociétal ? Ce qu'on retient, ce qu'on écarte, ce que ça coûte, et ce qu'on recommande.</p></div>
<p style="font-size:11px">Projet fil rouge · B3 Chef de projet digital &amp; IA · Ynov</p></div>
<div class="cr"><dl>
<dt>Marque attribuée</dt><dd>IKEA</dd>
<dt>Module</dt><dd>Veille stratégique, business model &amp; arbitrages budgétaires</dd>
<dt>Équipe</dt><dd>Loris Demeaux<br>Tobias Ringot<br>Eliott Haudiquert</dd>
<dt>Dépôt</dt><dd>Moodle, par groupe · 20/12/2026</dd>
<dt>Version</dt><dd>{VERSION[11:]} · 12 pages + annexe</dd>
</dl>
<div class="ia">Concept académique indépendant, non affilié à IKEA. Le commanditaire « Direction marketing IKEA France » est simulé : aucun contact réel avec IKEA.<br>
Usage de l'IA : recherche et contrôle des sources, rédaction et mise en page faites avec Claude à partir de nos décisions ; chiffres sourcés et datés, liste complète en annexe ; relecture par l'équipe.</div></div></div>"""
    return doc(corps, css)


# --------------------------------------------------------------------------- 2. synthèse
def synthese():
    css = ".sy{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}.sy .box{min-height:0}.sy h3 span{color:var(--bleu);margin-right:4px}.sy p,.sy li{font-size:9.6px}.pl{display:flex;gap:6px;margin-top:7px}.pl div{flex:1;background:#f5f5f5;border-left:3px solid var(--jaune);padding:4px 6px;font-size:8.8px}.pl b{color:var(--bleu)}"
    corps = f"""<div class="sy">
<div class="box"><h3><span>1</span>Quelles tendances justifient le projet ?</h3><p>Les 18-25 ans déménagent souvent (79 % des ménages de moins de 30 ans sont dans leur logement depuis moins de 4 ans) {V(1)}, plus d'un tiers des ménages de moins de 30 ans n'ont pas de voiture {V(11)}, et l'occasion pèse déjà un meuble sur quatre {V(3)}. Le besoin revient à chaque emménagement, mais l'accès s'ajoute au prix.</p></div>
<div class="box"><h3><span>2</span>Pourquoi certaines retenues, d'autres écartées ?</h3><p>16 évolutions passées au crible <b>impact × probabilité × urgence × pertinence</b> : <span class="d ret">10 retenues</span> <span class="d sur">4 à surveiller</span> <span class="d eca">2 écartées</span>. On écarte la réalité augmentée seule sur téléphone (87 % des acheteurs de meubles l'évitent {R(5)}) et les agents IA d'achat, pas encore disponibles en France {V(16)}.</p></div>
<div class="box"><h3><span>3</span>Comment le projet crée-t-il de la valeur ?</h3><p>Pour le jeune : voir ses meubles dans sa pièce, connaître le prix livré chez lui et repartir sans voiture, en une visite. Pour IKEA : de nouveaux clients 18-25 ans et un réflexe à chaque emménagement. Le service est gratuit pour le client : la valeur se capte par les ventes en magasin, pas par un abonnement.</p></div>
<div class="box"><h3><span>4</span>Quels sont les principaux coûts ?</h3><p>Études 2027 et pilote de 6 mois en 2028 dans les 3 Compact : <b>292 552 à 322 552 € HT</b> en minimal viable, <b>403 720 à 493 720 € HT</b> en ambitieux (même base). Trois postes font plus de 60 % du minimal : campagne (85 000 €), chef de projet (76 257 €), pièce projetée (40 011 €).</p></div>
<div class="box"><h3><span>5</span>Quels arbitrages ambition / faisabilité ?</h3><ul class="l"><li>Vélo cargo abandonné.</li><li>Café coworking à Angers seulement (au lieu de 3 Compact).</li><li>DJ sets et ateliers 1 fois par trimestre (au lieu de chaque mois).</li><li>Pièce projetée en magasin plutôt qu'une appli de plus.</li></ul><p>Les deux ajustements chiffrés (café, soirées) économisent 111 168 à 171 168 €.</p></div>
<div class="box"><h3><span>6</span>À quelles conditions réussir ?</h3><ul class="l"><li>Accord de partage des données signé avant la mesure de départ 2027.</li><li>Prototype de la pièce projetée testé en 2027, avant d'acheter les sols.</li><li>Frein « accès sans voiture » confirmé par les entretiens 2027.</li><li>Scénario ambitieux décidé seulement au bilan du 15/12/2028.</li></ul></div>
</div>
<div class="pl"><div><b>01</b> Veille · p. 3-4</div><div><b>02</b> Synthèse décisionnelle · p. 5-6</div><div><b>03</b> Business model · p. 7-8</div><div><b>04</b> Budget · p. 9-10</div><div><b>05</b> Arbitrages · p. 11</div><div><b>06</b> Recommandations · p. 12</div></div>"""
    return page("Synthèse", "Synthèse · les 6 questions du brief, en une page",
                "Le projet est viable en version pilote, à quatre conditions.",
                "Réponse courte aux questions posées par le brief PFR (phase 4). Chaque bloc renvoie à la partie qui le détaille ; [V1] à [V17] = lignes de notre veille, [1] à [27] = autres sources, toutes en annexe.",
                corps, "Concept : IKEA Compact de Limoges, Le Mans (Ruaudin) et Angers (Beaucouzé)", css)


# --------------------------------------------------------------------------- 3-4. veille
NATURE = {"Tendance documentée": "n", "Signal faible": "n sf", "Obligation légale": "n ob"}


def veille_table(idx):
    rows = ""
    for i in idx:
        l = L[i - 1]
        s = l["source"]
        rows += (f'<tr><td class="f">V{i}</td><td><b>{e(l["champ"])}</b><br><span class="{NATURE.get(l["nature"], "n")}">{e(l["nature"])}</span></td>'
                 f'<td>{e(l["info"])}</td><td>{e(s["organisme"])}, {e(s["date"])}</td><td>{e(l["critique"])}</td><td>{e(l["impact"])}</td></tr>')
    return ('<table class="vt"><colgroup><col style="width:7mm"><col style="width:30mm"><col style="width:58mm"><col style="width:30mm"><col style="width:66mm"><col></colgroup>'
            '<tr><th>N°</th><th>Champ · nature</th><th>Information</th><th>Source</th><th>Fiabilité (analyse critique)</th><th>Ce que ça change pour le projet</th></tr>'
            f'{rows}</table>')


VCSS = ".vt td{font-size:8.1px;line-height:1.3;padding:2.6px 4px}.vt th{font-size:8.2px}"


def veille1():
    meth = f"""<div class="grid3" style="margin-bottom:6px">
<div class="box j"><h3>Méthode</h3><p>Grille du cours : 8 champs de veille, au moins une information par champ, chaque source relue et datée. Notre agent de recherche a rouvert chaque lien pour vérifier que l'extrait cité y figure mot pour mot.</p></div>
<div class="box j"><h3>Point de départ</h3><p>{e(VEILLE["contexte"]["texte"])} <span class="ref">[Ingka, 01/06/2026]</span></p></div>
<div class="box j"><h3>Lecture</h3><p><span class="n">Tendance documentée</span> évolution déjà observable · <span class="n sf">Signal faible</span> indice émergent, incertain · <span class="n ob">Obligation légale</span> contrainte qui s'impose. Pour la part la plus fragile, on cite une fourchette ou on note « à corroborer ».</p></div></div>"""
    return page("01 Veille (1/2)", "01 · Veille stratégique · 17 informations sur 8 champs",
                "Le besoin des 18-25 ans revient à chaque déménagement ; l'accès reste le frein.",
                "Tendances lourdes, innovations et durabilité : ce qui est déjà installé et qui touche directement l'expérience de notre cible.",
                meth + veille_table(range(1, 9)), "Veille réalisée en session 1 (24/11/2026), sources rouvertes et contrôlées ; détail des liens en annexe", VCSS)


def veille2():
    mode = f"""<div class="box j" style="margin-top:6px"><h3>Tendance ou effet de mode ? Le cas de la réalité augmentée</h3><p>La réalité augmentée pour l'ameublement fait beaucoup parler et un prestataire annonce « +112 % de conversion » {R(6)}. Mais c'est le chiffre d'un vendeur de la technologie, et une étude d'usage indépendante montre que 87 % des utilisateurs évitent ces fonctions quand ils achètent des meubles {R(5)}. <b>Lecture : effet de mode pour l'usage seul sur téléphone</b>. Ce qui s'installe vraiment, c'est l'envie de se projeter dans sa pièce : on garde le besoin, on change de support (la pièce projetée au sol en magasin, partie 02).</p></div>"""
    return page("01 Veille (2/2)", "01 · Veille stratégique · suite",
                "Accessibilité, réglementation et nouveaux usages fixent le cadre du projet.",
                "Accessibilité, inclusion, usages, réglementation et signaux faibles. Les signaux faibles ne déclenchent pas d'investissement : ils entrent dans le plan de veille (partie 06).",
                veille_table(range(9, 18)) + mode, "RGPD : la donnée du logement scanné est traitée en partie 02 (E12) et 05", VCSS)


# --------------------------------------------------------------------------- 5-6. synthèse décisionnelle
# (code, titre court, sources html, intérêt, impact, urgence, décision, justification, quadrant)
EVO = [
    ("E1", "Les jeunes déménagent souvent", V(1), "Fonde la cible « Premier chez-moi » et le kit premier appart.", "Fort : un besoin qui revient, donc un client à fidéliser dès le premier logement.", "Moyenne", "ret", "Retenue", "Tendance installée, source publique récente ; c'est la base de notre ambition « réflexe à chaque emménagement ».", "pri"),
    ("E2", "Sans voiture, l'accès coûte", V(11) + R(1, 26), "C'est le problème central : les Compact sont à 6 à 8 km des mairies.", "Fort : sans itinéraire bus/tram ni livraison, la cible ne vient pas.", "Forte", "ret", "Retenue", "Donnée Insee solide ; distances relevées. Le frein reste à confirmer en entretiens (hypothèse critique H1).", "pri"),
    ("E3", "L'occasion s'installe dans le meuble", V(3, 8) + R(2), "Leboncoin est le vrai concurrent du neuf pour un jeune.", "Fort : la reprise peut ramener le jeune en magasin au lieu de le perdre.", "Moyenne", "ret", "Retenue", "Deux sources concordent (Xerfi, Ecomaison) ; IKEA rachète déjà les meubles : on relie la reprise au panier (F05).", "pri"),
    ("E4", "Le commerce en ligne continue de croître", V(4), "Un Compact expose peu : il doit fonctionner avec le site.", "Moyen : prix livré, retrait, commande en ligne depuis le magasin.", "Moyenne", "ret", "Retenue", "Chiffre de la fédération, corroboré par la presse ; traduit par le prix livré chez soi (F02).", "int"),
    ("E5", "Les concurrents passent aux petits formats", V(5), "But ouvre des 1 200 à 1 500 m², déjà présent au Mans.", "Fort (menace) : le petit format seul ne différencie plus.", "Forte", "ret", "Retenue", "On se différencie par l'expérience (pièce projetée, événements), pas par la taille du magasin.", "pri"),
    ("E6", "Se projeter dans sa pièce (scan IKEA Kreativ)", V(6) + R(25), "Outil gratuit d'IKEA, marche aussi sans capteur LiDAR.", "Fort : montre la gamme qu'un Compact ne peut pas exposer.", "Forte", "ret", "Retenue", "Base de la pièce projetée au sol (F01). Aucun chiffre d'usage public : prototype testé en 2027.", "pri"),
    ("E7", "Réalité augmentée seule sur téléphone", R(5, 6), "Option étudiée comme brique digitale.", "Faible : 87 % des acheteurs de meubles évitent ces fonctions.", "Faible", "eca", "Écartée", "Effet de mode pour cet usage : le seul chiffre positif vient d'un vendeur. On garde le besoin, pas le support.", "sec"),
    ("E8", "Le numérique pèse surtout par ses appareils", V(7) + R(24), "Chaque écran ajouté en magasin a une empreinte.", "Moyen : limite le matériel et le poids des services.", "Moyenne", "ret", "Retenue", "Contrainte d'écoconception : 3 sols seulement, pas de nouvelle appli, référentiel RGESN 2024.", "int"),
    ("E9", "Accessibilité et inclusion obligatoires", V(9, 10) + R(23), "Toute brique digitale et le poste de projection sont concernés.", "Fort : obligation légale depuis le 28/06/2025.", "Forte", "ret", "Retenue", "Incontournable : critères WCAG 2.2 / RGAA écrits dans le backlog, poste utilisable en fauteuil.", "pri"),
    ("E10", "Les réseaux sociaux, porte d'entrée des 16-25 ans", V(13) + R(4), "C'est là que la campagne décalée doit vivre.", "Fort : la découverte du Compact passe par là.", "Forte", "ret", "Retenue", "Sondage Diplomeo fragile (444 jeunes), croisé avec OpinionWay (1 604 jeunes) : 59 % s'appuient sur les réseaux.", "pri"),
    ("E11", "L'IA générative entre dans l'achat", V(12), "Les jeunes préparent leurs achats en demandant à une IA.", "Fort à terme, incertain pour notre cible (chiffre tous âges).", "Faible", "sur", "À surveiller", "Pas d'assistant IA dans le pilote ; fiches produits et stock lisibles. À revoir avec un chiffre 18-29 ans.", "sur"),
    ("E12", "RGPD et AI Act", R(21, 22) + V(14), "Scan du logement, adresse, âge : données personnelles.", "Fort : sans base légale, pas de mesure des KPI.", "Forte", "ret", "Retenue", "Incontournable : 3 consentements séparés (F12), analyse d'impact à vérifier avec le DPO, IA signalée.", "pri"),
    ("E13", "Le social commerce (TikTok Shop)", V(15), "Achat direct dans l'appli depuis mars 2025.", "Moyen et incertain : aucun chiffre sur le meuble.", "Faible", "sur", "À surveiller", "Source de la plateforme, enthousiaste. Le Compact pourrait devenir point de retrait : à revoir en 2030.", "sur"),
    ("E14", "Les agents IA qui achètent à notre place", V(16), "Pourrait changer la façon d'arriver au magasin.", "Faible pour le pilote 2028 : pas encore disponible en France.", "Faible", "eca", "Écartée", "Écartée à ce stade : projection (25 % du trafic en 2030), pas une mesure. Reste dans le plan de veille.", "sec"),
    ("E15", "Occasion entre particuliers chez IKEA (Preowned)", V(17), "Le Compact pourrait servir de point de remise.", "Fort s'il arrive en France, mais aucune date.", "Faible", "sur", "À surveiller", "Lancé en Norvège et en Espagne ; rien d'annoncé en France. Prolongerait notre reprise (F05).", "sur"),
    ("E16", "Le marché du meuble neuf recule", V(2), "Le marché ne grandira pas tout seul.", "Moyen : il faut conquérir de nouveaux clients, pas compter sur la croissance.", "Moyenne", "sur", "À surveiller", "Justifie un pilote avant d'investir ; à suivre chaque année (Meubloscope) pour l'ouverture de 2030.", "int"),
]


def synth1():
    quad = {"pri": [], "int": [], "sur": [], "sec": []}
    for c, t, *_rest in EVO:
        quad[_rest[-1]].append(f'<div class="ch {_rest[5]}"><b>{c}</b> {e(t)}</div>')
    css = """
.mx{display:grid;grid-template-columns:8mm 1fr 1fr;grid-template-rows:1fr 1fr 7mm;gap:5px;height:116mm}
.ax{writing-mode:vertical-rl;transform:rotate(180deg);text-align:center;font-weight:800;color:var(--gris);font-size:9px}
.axh{grid-column:2/4;text-align:center;font-weight:800;color:var(--gris);font-size:9px;align-self:center}
.q{border:1px solid var(--filet);padding:6px 7px;background:#fafafa;display:flex;flex-direction:column;gap:3px}
.q h3{font-size:10px;margin-bottom:2px}.q h3 small{font-weight:600;color:var(--doux);font-size:8.4px;margin-left:4px}
.q.p{background:#e6eefa;border-color:var(--bleu)}
.ch{font-size:8.8px;padding:2px 6px;border-radius:3px;background:#fff;border-left:4px solid var(--vert)}
.ch.sur{border-left-color:var(--orange)}.ch.eca{border-left-color:var(--rouge)}
.ch b{color:var(--bleu);margin-right:3px}
.side{display:grid;grid-template-columns:1fr 78mm;gap:9px}
"""
    corps = f"""<div class="side"><div class="mx">
<div class="ax">Probabilité / certitude élevée ↑</div>
<div class="q"><h3>À intégrer / anticiper<small>impact limité, évolution probable</small></h3>{"".join(quad["int"])}</div>
<div class="q p"><h3>À prioriser<small>impact fort, évolution probable</small></h3>{"".join(quad["pri"])}</div>
<div class="ax">Probabilité incertaine ↓</div>
<div class="q"><h3>Secondaire à ce stade<small>impact limité, incertaine</small></h3>{"".join(quad["sec"])}</div>
<div class="q"><h3>À surveiller de près<small>impact fort, incertaine</small></h3>{"".join(quad["sur"])}</div>
<div></div><div class="axh">← Impact limité · · · · · · · · · · · · · · Impact fort →</div></div>
<div><div class="box"><h3>4 critères croisés</h3><ul class="l"><li><b>Impact</b> sur le marché, les usages ou l'expérience.</li><li><b>Probabilité</b> que l'évolution se confirme.</li><li><b>Urgence</b> : agir avant le pilote de 2028 ou observer.</li><li><b>Pertinence</b> pour les 18-25 ans et les Compact.</li></ul></div>
<div class="box" style="margin-top:7px"><h3>Résultat</h3><p><span class="d ret">Retenue</span> 10 évolutions intégrées dans les choix du projet.</p><p style="margin-top:3px"><span class="d sur">À surveiller</span> 4 évolutions au potentiel réel mais incertain : plan de veille, revue à chaque jalon.</p><p style="margin-top:3px"><span class="d eca">Écartée</span> 2 évolutions étudiées, sans besoin démontré de la cible à ce stade.</p></div>
<div class="box j" style="margin-top:7px"><h3>Ce qu'on en tire</h3><p>Les évolutions retenues ne sont pas les plus « innovantes » : ce sont celles qui touchent le besoin (déménager, venir sans voiture, petit budget) ou qui s'imposent (accessibilité, RGPD). Les technologies spectaculaires restent en veille tant qu'elles ne répondent pas à un besoin prouvé.</p></div></div></div>"""
    return page("02 Synthèse (1/2)", "02 · Synthèse décisionnelle · matrice impact / probabilité",
                "16 évolutions, trois décisions possibles : retenir, surveiller, écarter.",
                "Les 17 informations de la veille, regroupées en 16 évolutions (la reprise IKEA rejoint la tendance de l'occasion, le RGPD s'ajoute au cadre réglementaire). La couleur donne la décision, détaillée page suivante.",
                corps, "Méthode : matrice de priorisation du cours (session 2)", css)


def synth2():
    rows = "".join(
        f'<tr><td class="f">{c}</td><td><b>{e(t)}</b> {s}</td><td>{e(i)}</td><td>{e(im)}</td><td>{u}</td><td><span class="d {k}">{dec}</span></td><td>{e(j)}</td></tr>'
        for c, t, s, i, im, u, k, dec, j, _q in EVO)
    css = ".st td{font-size:8.3px;line-height:1.3;padding:2.7px 4px}.st th{font-size:8.3px}"
    corps = (f'<table class="st"><colgroup><col style="width:9mm"><col style="width:52mm"><col style="width:52mm"><col style="width:52mm"><col style="width:14mm"><col style="width:20mm"><col></colgroup>'
             f'<tr><th>Code</th><th>Évolution · sources</th><th>Intérêt pour le projet</th><th>Impact potentiel</th><th>Urgence</th><th>Décision</th><th>Justification</th></tr>{rows}</table>')
    return page("02 Synthèse (2/2)", "02 · Synthèse décisionnelle · intérêt, impact, décision, justification",
                "Chaque décision se justifie par une source et par la cible.",
                "Raisonnement du cours en 3 temps : intérêt pour le projet, impact potentiel, décision justifiée. Les évolutions retenues se retrouvent dans le business model (03) et dans les arbitrages (05).",
                corps, "Urgence : forte = à intégrer avant le pilote de juin 2028 ; moyenne = pendant le pilote ; faible = après le bilan", css)


# --------------------------------------------------------------------------- 7-8. business model
def bmc():
    css = """
.bm{display:grid;grid-template-columns:repeat(10,1fr);grid-template-rows:auto auto auto;gap:5px}
.bl{border:1px solid var(--filet);border-top:3px solid var(--bleu);padding:5px 6px;font-size:8.7px;line-height:1.32}
.bl h3{font-size:9.4px;margin-bottom:2px}.bl h3 span{color:var(--bleu);margin-right:3px}
.bl.vp{background:#fff8d1;border-top-color:var(--jaune)}
.bl ul.l li{padding:1px 0 1px 9px}
.c1{grid-column:1/3;grid-row:1/3}.c2{grid-column:3/5;grid-row:1}.c3{grid-column:3/5;grid-row:2}.c4{grid-column:5/7;grid-row:1/3}
.c5{grid-column:7/9;grid-row:1}.c6{grid-column:7/9;grid-row:2}.c7{grid-column:9/11;grid-row:1/3}.c8{grid-column:1/6;grid-row:3}.c9{grid-column:6/11;grid-row:3}
"""
    corps = f"""<div class="bm">
<div class="bl c1"><h3><span>8</span>Partenaires clés</h3><ul class="l"><li>Prestataire des sols interactifs (matériel, licence, pose) {R(10)}</li><li>Institut d'études (entretiens, groupes tests, test du prototype) {R(9)}</li><li>15 micro-influenceurs locaux {R(17)}</li><li>DJ et animateurs d'ateliers {R(15)}</li><li>Réseaux de bus et de tram (horaires en données ouvertes) {R(26)}</li><li>Centres commerciaux des 3 Compact (soirées)</li><li>Sacem {R(16)}</li></ul></div>
<div class="bl c2"><h3><span>7</span>Activités clés</h3><ul class="l"><li>Études 2027 et prototype de projection</li><li>Contenu projeté, formation des vendeurs</li><li>Campagne et boucle de contenus (modérer, reposter)</li><li>Reprise déduite en caisse, code de campagne relevé</li><li>Mesure des 4 KPI, bilan du pilote</li></ul></div>
<div class="bl c3"><h3><span>6</span>Ressources clés</h3><ul class="l"><li>3 sols interactifs + scan IKEA Kreativ {V(6)}</li><li>Données IKEA (accord à signer)</li><li>Chef de projet, équipes des Compact</li><li>Rachat et espace seconde vie existants {R(7, 8)}</li><li>La marque et son humour {R(27)}</li></ul></div>
<div class="bl c4 vp"><h3><span>2</span>Proposition de valeur</h3><p style="font-size:10.4px;font-weight:800;margin:3px 0 5px">« À ta mesure, pas au prix du sur-mesure. »</p><p>Voir ses futurs meubles dans sa pièce, connaître le prix livré chez soi et s'équiper au Compact <b>en une seule visite, en bus ou en tram</b>, sans dépasser son budget.</p><ul class="l" style="margin-top:4px"><li>Pièce projetée au sol (F01)</li><li>Prix livré chez toi (F02)</li><li>Venir et repartir sans voiture (F03-F04)</li><li>Reprise déduite du panier (F05)</li><li>Kit premier appart, avantage étudiant</li></ul></div>
<div class="bl c5"><h3><span>4</span>Relations clients</h3><ul class="l"><li>Accompagnement humain au poste de projection</li><li>Communauté : les jeunes filment, IKEA repartage (avec accord)</li><li>IKEA Family : avantage étudiant, consentements</li><li>Soirées et ateliers chaque trimestre</li></ul></div>
<div class="bl c6"><h3><span>3</span>Canaux</h3><ul class="l"><li>3 IKEA Compact : Limoges, Le Mans, Angers</li><li>Appli IKEA existante (scan, prix livré)</li><li>Instagram, Snapchat, TikTok, X {V(13)}</li><li>Page magasin : itinéraires bus et tram</li></ul></div>
<div class="bl c7"><h3><span>1</span>Segments</h3><p><b>Prioritaire</b> : « Premier chez-moi », 18-25 ans qui s'installent pour la première fois, sans voiture, budget serré (persona Léa, 23 ans).</p><p style="margin-top:4px"><b>Secondaire</b> : colocations et étudiants qui redéménagent {V(1)}.</p><p style="margin-top:4px"><b>Bénéficiaire</b> : IKEA France, qui ouvre 10 Compact d'ici 2030 {R(3)}.</p></div>
<div class="bl c8"><h3><span>9</span>Structure de coûts</h3><p>Minimal viable <b>292 552 à 322 552 € HT</b> (études 2027 + pilote 2028) : campagne 85 000 €, chef de projet 76 257 €, pièce projetée 40 011 €, études 35 700 €, café d'Angers 20 000 à 50 000 € + 1 barista 14 414 €, soirées 21 170 €. Coûts récurrents après le pilote : licence et maintenance des sols, barista, soirées, modération. À chiffrer avec IKEA : contenu projeté, reprises, kit, avantage étudiant.</p></div>
<div class="bl c9"><h3><span>5</span>Sources de revenus et financement</h3><p><b>Financement</b> : budget d'IKEA France (le commanditaire paie la projection, décision du 24/11/2026). <b>Valeur captée</b> : ventes aux nouveaux clients 18-25 ans, achats faits sur place pendant la visite, bons de reprise dépensés en magasin, ventes du café et revente des meubles d'exposition {R(8)}. <b>Aucun paiement</b> demandé au jeune pour le service. Ces revenus ne financent pas le lancement : ils sont mesurés au bilan du pilote.</p></div>
</div>"""
    return page("03 Business model (1/2)", "03 · Business model · Business Model Canvas, 9 blocs",
                "Un service gratuit pour le jeune, financé par IKEA, rentable par les visites.",
                "Le projet ne vend pas un service : il fait venir en magasin un public qu'IKEA perd aujourd'hui. Les blocs se lisent ensemble : la promesse « une visite, sans voiture » commande les canaux, les partenaires et les coûts.",
                corps, "Numéros des blocs : ordre du cours (session 3). F01 à F14 = fonctionnalités du backlog (dossier 16)", css)


def bm2():
    css = ".hy td{font-size:8.5px;padding:3px 4px}.lv{font-weight:800}.lv.f{color:var(--rouge)}.lv.m{color:var(--orange)}"
    hyp = [
        ("H1", "Le frein des 18-25 ans est l'accès sans voiture, pas seulement le prix.", "Utilisateurs", "Fort", "f", "Élevée", "f", "Hypothèse d'équipe, appuyée par les distances et les taux de motorisation, jamais demandée à la cible.", "12 entretiens de l'étude 2027 ; si le frein n'apparaît pas, on recentre sur le prix livré."),
        ("H2", "Voir sa pièce projetée donne envie de venir et d'acheter.", "Proposition de valeur", "Fort", "f", "Élevée", "f", "Seul chiffre positif : un prestataire (+112 %) ; usage de la réalité augmentée faible (87 % l'évitent).", "Prototype sur un sol en 2027, avant d'acheter les 3 sols (40 011 €)."),
        ("H3", "IKEA accepte de partager les données nécessaires aux KPI.", "Moyens", "Fort", "f", "Moyenne", "m", "Sans âge ni premiers achats, aucun KPI n'est mesurable.", "Accord signé avant la mesure de départ (31/03/2027)."),
        ("H4", "En magasin, on achète plus que prévu.", "Modèle économique", "Moyen", "m", "Élevée", "f", "Sources anciennes (2012-2019), américaines ou britanniques.", "Comparer le panier des 18-25 ans au Compact et en ligne pendant le pilote."),
    ]
    rows = "".join(f'<tr><td class="f">{a}</td><td><b>{e(b)}</b></td><td>{c}</td><td class="lv {dk}">{d}</td><td class="lv {fk}">{f}</td><td>{e(g)}</td><td>{e(h)}</td></tr>' for a, b, c, d, dk, f, fk, g, h in hyp)
    corps = f"""<h2>Hypothèses critiques · impact fort et incertitude élevée d'abord</h2>
<table class="hy"><colgroup><col style="width:8mm"><col style="width:62mm"><col style="width:26mm"><col style="width:13mm"><col style="width:17mm"><col style="width:56mm"><col style="width:62mm"></colgroup>
<tr><th></th><th>Ce que nous tenons pour acquis</th><th>Bloc</th><th>Impact</th><th>Incertitude</th><th>Ce que nous savons</th><th>Comment le vérifier</th></tr>{rows}</table>
<div class="grid3" style="margin-top:7px">
<div class="box"><h3>Dépendance 1 · un prestataire unique pour les sols</h3><p><b>Conséquence</b> : une panne ou une hausse de licence arrête la brique principale dans les 3 Compact.</p><p style="margin-top:3px"><b>Sécurisation</b> : contrat avec délai d'intervention ; repli simple et déjà existant, le plan de pièce affiché sur écran ou saisi à la main.</p></div>
<div class="box"><h3>Dépendance 2 · les données d'IKEA</h3><p><b>Conséquence</b> : sans accord, pas de situation de départ en 2027, donc pas de preuve au bilan 2028 (chemin critique).</p><p style="margin-top:3px"><b>Sécurisation</b> : accord en premier, avant toute dépense ; repli = questionnaire anonyme en caisse, sans données IKEA.</p></div>
<div class="box"><h3>Fragilité · la boucle de contenus</h3><p><b>Conséquence</b> : si les jeunes ne filment pas, la campagne repose sur l'achat d'espace seul.</p><p style="margin-top:3px"><b>Sécurisation</b> : micro-influenceurs à chaque lancement, 4 moments « filmables » prévus en magasin, modération confiée au chef de projet.</p></div></div>
<div class="grid2" style="margin-top:7px">
<div class="box j"><h3>Scénarios alternatifs étudiés</h3><ul class="l"><li><b>Service payant pour le jeune</b> (projection facturée) : écarté, la cible a un budget serré et la promesse est « pas au prix du sur-mesure ».</li><li><b>Appli seule, sans magasin</b> : écartée, c'est la réalité augmentée que la cible évite (E7).</li><li><b>Financement partagé</b> avec les centres commerciaux pour les soirées : à étudier, ils profitent du trafic.</li></ul></div>
<div class="box j"><h3>Ajustement retenu pour renforcer le modèle</h3><p>Le modèle était trop chargé pour un pilote : 3 cafés et 36 soirées pour une promesse qui n'est pas encore prouvée. On garde intact ce qui porte la proposition de valeur (F01 à F05) et on allège ce qui l'accompagne : café à Angers seulement, soirées chaque trimestre. Même promesse, 111 168 à 171 168 € de moins (partie 04).</p></div></div>"""
    return page("03 Business model (2/2)", "03 · Business model · hypothèses, fragilités, ajustements",
                "Ce qui doit être vrai pour que le modèle tienne.",
                "Un canvas bien rempli peut rester incohérent : on isole ce que nous tenons pour acquis, ce dont nous dépendons, et l'ajustement fait pour tenir la promesse avec moins de moyens.",
                corps, "Registre complet : 12 risques et 4 opportunités (dossier 21, Faisabilité et risques)", css)


# --------------------------------------------------------------------------- 9-10. budget
# (phase, livrable, poste, calcul, ressources humaines, montant minimal (min,max), montant ambitieux (min,max), sources)
BUDGET = [
    ("Conception · 2027", "Rapport d'études", "Études", "12 entretiens (600 € l'un), 2 groupes tests, questionnaire, test du prototype", "Institut d'études, forfait", (35700, 35700), (35700, 35700), (9,)),
    ("Développement · 2027-28", "Pièce projetée installée", "Pièce projetée", "3 sols à 11 900 € + 3 licences à 1 020 € + 3 poses à 417 €", "3 poses (prestataire)", (40011, 40011), (40011, 40011), (10, 11)),
    ("Développement · 2028", "Café coworking ouvert", "Équipement du café", "20 000 à 50 000 € par café ; meubles d'exposition IKEA", "Fournisseurs", (20000, 50000), (60000, 150000), (12,)),
    ("Lancement · 2028", "Campagne de lancement", "Campagne", "15 micro-influenceurs × 3 000 € + 5 millions d'impressions à 8 € les mille", "15 prestations", (85000, 85000), (85000, 85000), (17, 18)),
    ("Exploitation · juin-nov. 2028", "Café ouvert 6 mois", "Baristas", "CDD de 6 mois au SMIC : 2 402 € par mois, charges et fin de contrat comprises", "130 j par barista (5 j × 26 sem.)", (14414, 14414), (43243, 43243), (13, 14)),
    ("Exploitation · juin-nov. 2028", "Programme de soirées", "DJ sets et ateliers", "1 350 € par DJ set, 2 000 € par atelier, 178 € de Sacem par DJ set", "Prestataires, à la séance", (21170, 21170), (63509, 63509), (15, 16)),
    ("Pilotage · 2028", "Bilan chiffré du pilote (15/12/2028)", "Chef de projet", "1 an, 53 000 € brut, au coût employeur (6 355 € par mois)", "218 j (forfait jours)", (76257, 76257), (76257, 76257), (19, 13, 20)),
]
PONCTUELS = {"Études", "Pièce projetée", "Équipement du café", "Campagne"}
DIFF = {"Équipement du café": ("1 café (Angers)", "3 cafés"), "Baristas": ("1 barista · 130 j", "3 baristas · 390 j"), "DJ sets et ateliers": ("6 + 6 séances", "18 + 18 séances")}


def fourch(a, b):
    return eur(a) if a == b else f"{eur(a)} à {eur(b)}"


def budget1():
    rows = ""
    for ph, liv, po, calc, rh, mn, am, src in BUDGET:
        qm, qa = DIFF.get(po, ("identique", "identique"))
        rows += (f'<tr><td><b>{e(ph)}</b><br><span style="color:var(--doux)">{e(liv)}</span></td><td class="f">{e(po)}</td><td>{e(calc)} {R(*src)}</td><td>{e(rh)}</td>'
                 f'<td>{e(qm)}</td><td class="r">{fourch(*mn)}</td><td>{e(qa)}</td><td class="r">{fourch(*am)}</td></tr>')
    tm = (sum(x[5][0] for x in BUDGET), sum(x[5][1] for x in BUDGET))
    ta = (sum(x[6][0] for x in BUDGET), sum(x[6][1] for x in BUDGET))
    assert tm == (292552, 322552) and ta == (403720, 493720), (tm, ta)
    ponc = (sum(x[5][0] for x in BUDGET if x[2] in PONCTUELS), sum(x[5][1] for x in BUDGET if x[2] in PONCTUELS))
    mm = tuple(round(x * 1.05) for x in tm)
    ma = tuple(round(x * 1.05) for x in ta)
    rows += f'<tr class="tot"><td colspan="5">Total HT · études 2027 + pilote 2028 (même base pour les deux scénarios)</td><td class="r">{fourch(*tm)}</td><td></td><td class="r">{fourch(*ta)}</td></tr>'
    rows += f'<tr><td colspan="5">Avec une marge pour imprévus de 5 % (le cours recommande 5 à 10 %)</td><td class="r"><b>{fourch(*mm)}</b></td><td></td><td class="r"><b>{fourch(*ma)}</b></td></tr>'
    css = ".bt td{font-size:8.4px;padding:3px 4px}.bt th{font-size:8.4px}.bt th.s{background:var(--noir)}"
    corps = f"""<table class="bt"><colgroup><col style="width:42mm"><col style="width:27mm"><col style="width:68mm"><col style="width:30mm"><col style="width:24mm"><col style="width:28mm"><col style="width:24mm"><col></colgroup>
<tr><th>Phase · livrable</th><th>Poste</th><th>Calcul (quantités = choix d'équipe)</th><th>Ressources humaines</th><th class="s">Minimal : quantité</th><th class="s" style="text-align:right">Minimal : montant</th><th>Ambitieux : quantité</th><th style="text-align:right">Ambitieux : montant</th></tr>{rows}</table>
<div class="grid3" style="margin-top:7px">
<div class="box"><h3>Ressources humaines en jours</h3><p><b>Salariés du projet</b> : 348 jours en minimal (chef de projet 218 j {R(20)} + 1 barista 130 j), 608 jours en ambitieux (+ 2 baristas). Coût journalier : environ 350 € pour le chef de projet, 111 € pour un barista.</p><p style="margin-top:3px"><b>Prestations</b> : 15 micro-influenceurs, 12 ou 36 soirées, 3 poses, un institut d'études au forfait.</p></div>
<div class="box"><h3>Ce qui n'est pas encore chiffré</h3><p>Temps des équipes internes d'IKEA (équipe digitale, DPO, caisses, vendeurs formés), contenu projeté, montant des reprises, kit premier appart, avantage étudiant, développements dans l'appli, modération. <b>À estimer avec IKEA</b> : c'est la première demande au commanditaire (partie 06).</p></div>
<div class="box"><h3>Coûts ponctuels et récurrents</h3><p><b>Ponctuels</b> : études, sols et pose, équipement du café, campagne de lancement ({fourch(*ponc)} en minimal). <b>Récurrents</b> pendant le pilote : licences, barista, soirées, chef de projet. Après 2028, la licence des sols et le personnel restent : c'est ce que le bilan doit justifier.</p></div></div>"""
    return page("04 Budget (1/2)", "04 · Budget prévisionnel · par phase et par livrable, deux scénarios",
                "Minimal viable : 292 552 à 322 552 € HT. Ambitieux : 403 720 à 493 720 € HT.",
                "Même projet, même période (études 2027 + pilote de 6 mois en 2028), mêmes 3 Compact. Les scénarios ne diffèrent que sur trois postes : le café coworking, les baristas et le rythme des soirées. Montants hors taxes, chaque ligne recalculable.",
                corps, "Calculs vérifiés par le script du dossier (totaux contrôlés à l'euro près) ; sources en annexe", css)


def budget2():
    css = ".cmp{table-layout:fixed}.cmp td{font-size:8.8px;padding:3.5px 5px}.bar{height:15px;background:var(--bleu);border-radius:2px;display:flex;align-items:center;padding-left:5px;color:#fff;font-size:8px;font-weight:700}.bar.a{background:var(--noir)}"
    comp = [
        ("Coût total HT", "292 552 à 322 552 €", "403 720 à 493 720 €", "+111 168 à +171 168 € (+38 à +53 %)"),
        ("Ressources humaines", "348 jours salariés, 12 soirées", "608 jours salariés, 36 soirées", "+260 jours de barista, +24 prestations"),
        ("Fonctionnalités", "Toute la proposition de valeur (F01 à F05), café à Angers", "Identique, café dans les 3 Compact", "Le cœur ne change pas"),
        ("Niveau de service", "1 soirée et 1 atelier par trimestre et par Compact", "1 de chaque par mois et par Compact", "Rythme des événements ×3"),
        ("Ce que le scénario prouve", "Que la pièce projetée et l'accès sans voiture font venir les 18-25 ans", "En plus : que le café et les soirées fidélisent", "Le minimal teste la promesse, l'ambitieux l'enrichit"),
        ("Risque principal", "Un seul café : résultat moins comparable entre les villes", "Coûts récurrents engagés avant la preuve", "On n'engage le récurrent qu'après preuve"),
    ]
    rows = "".join(f'<tr><td class="f">{a}</td><td>{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td></tr>' for a, b, c, d in comp)
    w = lambda x: f"{x / 493720 * 100:.1f}%"
    corps = f"""<div class="grid2" style="grid-template-columns:1.35fr 1fr">
<div><h2>Comparaison sur une même base</h2><table class="cmp"><colgroup><col style="width:19%"><col style="width:28%"><col style="width:28%"><col style="width:25%"></colgroup>
<tr><th>Dimension</th><th>Minimal viable (pilote ajusté)</th><th>Ambitieux (périmètre complet)</th><th>Écart</th></tr>{rows}</table>
<h2 style="margin-top:8px">Totaux, haut de fourchette</h2>
<div style="display:grid;grid-template-columns:24mm 1fr;gap:4px 6px;align-items:center;font-size:8.8px">
<b>Minimal</b><div class="bar" style="width:{w(322552)}">322 552 €</div>
<b>Ambitieux</b><div class="bar a" style="width:100%">493 720 €</div></div></div>
<div><div class="box"><h3>Comment le projet est financé</h3><p>Par le budget d'IKEA France : le commanditaire (simulé) a décidé de payer la projection, en échange d'une preuve avant 2030. Les revenus du modèle (ventes en magasin, café, reprises) ne sont pas un financement de départ : ils n'existent que si les jeunes viennent, et ils sont mesurés au bilan.</p></div>
<div class="box" style="margin-top:7px"><h3>Cohérence avec l'enveloppe</h3><p>Le commanditaire n'a pas encore fixé d'enveloppe pour ce projet. Repère : IKEA prévoit 35 M€ d'investissement en France sur 2026-2030 pour ouvrir 10 lieux supplémentaires {R(3)}. Le minimal en représente 0,8 à 0,9 %, l'ambitieux 1,2 à 1,4 %. Nous demandons une enveloppe officielle (partie 06).</p></div>
<div class="box j" style="margin-top:7px"><h3>Notre choix : le minimal viable pour 2028</h3><p>Ce n'est pas un projet au rabais : il garde tout ce qui tient la promesse (une visite, sans voiture, au bon prix). L'ambitieux devient le scénario de généralisation : café et soirées mensuelles étendus aux autres Compact <b>seulement si le bilan du 15/12/2028</b> montre une hausse des nouveaux clients 18-25 ans.</p></div></div></div>"""
    return page("04 Budget (2/2)", "04 · Budget prévisionnel · comparer, financer, choisir",
                "Le scénario ambitieux coûte jusqu'à 53 % de plus sans changer la promesse.",
                "Un scénario ne se compare pas qu'à son total : coût, ressources, fonctionnalités, niveau de service, ce qu'il permet de prouver et ce qu'il fait risquer.",
                corps, "Pourcentages : 292 552 / 35 M€ = 0,84 % ; 322 552 = 0,92 % ; 403 720 = 1,15 % ; 493 720 = 1,41 %", css)


# --------------------------------------------------------------------------- 11. arbitrages
def arbitrages():
    css = ".ab td{font-size:8.4px;padding:3px 4px}.ab th{font-size:8.4px}"
    arb = [
        ("Conserver", "ret", "Pièce projetée, prix livré, venir sans voiture, reprise, code de campagne, consentements (F01 à F05, F10, F12)", "Ils portent la proposition de valeur et la mesure des KPI.", "Le pilote garde toute sa promesse.", "F01 reste à prouver : prototype 2027."),
        ("Réduire", "sur", "Café coworking : Angers seulement (au lieu de 3 Compact)", "20 000 à 50 000 € et un barista par café, pour une fonction qui accompagne la promesse sans la porter.", "−40 000 à −100 000 € d'équipement, −28 829 € de baristas.", "Moins de comparaison entre villes ; Limoges et Le Mans revus au bilan 2028."),
        ("Réduire", "sur", "DJ sets et ateliers : 1 par trimestre (au lieu de chaque mois)", "36 séances avant d'avoir prouvé que les soirées font venir.", "−42 339 €.", "Moins de moments filmables : la boucle de contenus démarre plus lentement."),
        ("Abandonner", "eca", "Vélo cargo de livraison", "Compact à 6 à 8 km du centre, aucun service de ce type chez IKEA France.", "Un service à créer de zéro en moins.", "Repli : point relais et location d'utilitaire existants."),
        ("Abandonner", "eca", "Réalité augmentée seule sur téléphone ; nouvelle appli", "87 % l'évitent (E7) ; une appli de plus = du matériel et de la maintenance (E8).", "On enrichit l'appli IKEA existante.", "Dépendance au scan Kreativ."),
        ("Abandonner", "eca", "Vidéo des noms et affiche « 67 raisons »", "Campagne recentrée sur le carrousel des faux produits et 5 posts sur X.", "Production plus légère.", "Moins de formats, à compenser par les contenus des jeunes."),
        ("Reporter", "sur", "Grands IKEA de périphérie ; ouvertures en villes étudiantes", "Les Compact sont desservis en bus ou en tram ; on prouve avant d'ouvrir.", "Décision « go » en 2030.", "Dépend du calendrier d'ouverture d'IKEA."),
    ]
    rows = "".join(f'<tr><td><span class="d {k}">{a}</span></td><td class="f">{e(b)}</td><td>{e(c)}</td><td>{e(d)}</td><td>{e(f)}</td></tr>' for a, k, b, c, d, f in arb)
    corps = f"""<table class="ab" style="table-layout:fixed"><colgroup><col style="width:9%"><col style="width:24%"><col style="width:26%"><col style="width:19%"><col style="width:22%"></colgroup>
<tr><th>Décision</th><th>Ce qui est concerné</th><th>Justification</th><th>Conséquence</th><th>Vigilance</th></tr>{rows}</table>
<h2 style="margin-top:7px">Compromis accessibilité, écoconception et RGPD</h2>
<div class="grid3">
<div class="box"><h3>Accessibilité {R(23)}</h3><p><b>Choix</b> : critères WCAG 2.2 / RGAA écrits pour chaque fonctionnalité ; commandes du poste de projection à hauteur de fauteuil, dimensions et prix aussi écrits à l'écran ; sous-titres sur toute vidéo.</p><p style="margin-top:3px"><b>Compromis</b> : un audit RGAA à prévoir, pas encore chiffré.</p></div>
<div class="box"><h3>Écoconception {R(24, 25)}</h3><p><b>Choix</b> : 3 sols seulement, éteints hors des heures d'ouverture ; pas de nouvelle appli ; scan en mode photo, sans téléphone récent ; référentiel RGESN 2024.</p><p style="margin-top:3px"><b>Compromis</b> : la projection consomme de l'énergie, d'où le pilote limité avant toute généralisation.</p></div>
<div class="box"><h3>RGPD {R(21)}</h3><p><b>Choix</b> : 3 consentements séparés (F12), accord sur les données signé avant toute mesure, vidéos supprimées après une durée fixée avec le DPO.</p><p style="margin-top:3px"><b>Compromis</b> : moins de données collectées, donc une mesure par code de campagne en caisse plutôt qu'un suivi de chaque client.</p></div></div>"""
    return page("05 Arbitrages", "05 · Arbitrages stratégiques · conserver, réduire, abandonner, reporter",
                "On garde ce qui tient la promesse, on allège ce qui l'accompagne.",
                "Chaque arbitrage est justifié en 4 temps, comme demandé en session 5 : la décision, sa justification, sa conséquence pour le projet, et la limite qu'elle crée.",
                corps, "Économies calculées sur le budget de la partie 04 ; détail des décisions dans la note de cadrage (15) et la faisabilité (21)", css)


# --------------------------------------------------------------------------- 12. recommandations
def recos():
    css = ".rc{display:grid;grid-template-columns:1fr 1fr 1fr;gap:7px}.rc .box{min-height:44mm}.rq{counter-reset:r}.rq li{list-style:none;position:relative;padding:3px 0 3px 22px;border-bottom:1px solid var(--filet);font-size:9.4px}.rq li::before{counter-increment:r;content:counter(r);position:absolute;left:0;top:3px;width:16px;height:16px;border-radius:50%;background:var(--bleu);color:#fff;font-weight:800;font-size:9px;display:flex;align-items:center;justify-content:center}"
    corps = f"""<div class="rc">
<div class="box"><h3>Opportunités majeures</h3><ul class="l"><li>Un besoin qui revient à chaque déménagement {V(1)} : le premier logement est le moment de créer le réflexe IKEA.</li><li>10 Compact à ouvrir d'ici 2030 {R(3)} : un pilote réussi se duplique.</li><li>La seconde main {V(3)} devient une raison de revenir en magasin grâce à la reprise.</li></ul></div>
<div class="box"><h3>Principaux risques</h3><ul class="l"><li>IKEA ne partage pas ses données : aucun KPI mesurable.</li><li>La pièce projetée sert peu ou ne marche pas.</li><li>L'humour de la campagne est mal reçu.</li><li>Les jeunes ne filment pas : la boucle de contenus ne démarre pas.</li></ul></div>
<div class="box"><h3>Conditions de réussite</h3><ul class="l"><li>Accord sur les données signé au 31/03/2027.</li><li>Frein « accès » et intérêt pour la projection confirmés par les études 2027.</li><li>Une enveloppe validée, marge de 5 % comprise.</li><li>Un chef de projet dédié pendant tout 2028.</li></ul></div></div>
<h2 style="margin-top:8px">Nos recommandations au commanditaire</h2>
<ol class="rq">
<li><b>Lancer le scénario minimal viable</b> : études en 2027, pilote de juin à novembre 2028 dans les 3 Compact, pour 292 552 à 322 552 € HT (307 180 à 338 680 € avec la marge de 5 %).</li>
<li><b>Signer l'accord sur les données avant toute dépense</b> : c'est le chemin critique ; sans lui, le pilote ne prouve rien.</li>
<li><b>Tester avant d'acheter</b> : prototype de la pièce projetée sur un seul sol et 12 entretiens en 2027, avant de commander les 3 sols (hypothèses H1 et H2).</li>
<li><b>Chiffrer avec nous ce qui manque</b> : temps des équipes IKEA, contenu projeté, reprises, kit et avantage étudiant, pour fixer une enveloppe officielle.</li>
<li><b>Décider l'ambitieux au bilan du 15/12/2028</b>, pas avant : café et soirées mensuelles dans les autres Compact seulement si les nouveaux clients 18-25 ans augmentent.</li>
<li><b>Garder une veille active</b> sur les 4 évolutions à surveiller (IA générative, social commerce, occasion entre particuliers, marché du meuble) et les 2 écartées : revue à chaque jalon, chaque trimestre.</li>
</ol>"""
    return page("06 Recommandations", "06 · Recommandations stratégiques",
                "Lancer petit, prouver en 2028, élargir ensuite.",
                "Le projet est désirable pour les 18-25 ans et réaliste pour IKEA à condition de prouver la promesse avant d'engager les coûts récurrents.",
                corps, "Les décisions finales reviennent au commanditaire (simulé) ; chaque recommandation renvoie aux parties 02 à 05", css)


# --------------------------------------------------------------------------- annexe : sources
def annexe():
    css = ".sx{columns:2;column-gap:9mm;font-size:7.5px;line-height:1.32}.sx p{break-inside:avoid;margin-bottom:2.4px}.sx b{color:var(--bleu)}"
    v = "".join(f'<p><b>[V{i}]</b> {e(l["source"]["organisme"])}, « {e(l["source"]["titre"])} », {e(l["source"]["date"])} — {e(l["source"]["url"])}</p>' for i, l in enumerate(L, 1))
    o = "".join(f'<p><b>[{k}]</b> {e(s)}</p>' for k, s in SOURCES.items())
    corps = f"""<div class="sx"><p style="font-weight:800;color:var(--noir)">Veille (session 1, extraits contrôlés)</p>{v}<p style="font-weight:800;color:var(--noir);margin-top:4px">Autres sources</p>{o}</div>"""
    return page("Annexe · sources", "Annexe · sources (hors pagination du dossier)",
                "Toutes les sources, datées.",
                "Les chiffres d'agence ou de prestataire sont signalés comme tels. Les quantités du budget sont des choix d'équipe ; les prix unitaires viennent des sources ci-dessous.",
                corps, "Concept académique indépendant, non affilié à IKEA", css)


# --------------------------------------------------------------------------- assemblage
PAGES = [cover, synthese, veille1, veille2, synth1, synth2, bmc, bm2, budget1, budget2, arbitrages, recos, annexe]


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
    assert "##DEBORDE##" not in d[0].get_text(), f"{nom} déborde sur le pied de page"
    return d


if __name__ == "__main__":
    final = pymupdf.open()
    with tempfile.TemporaryDirectory() as tmp:
        for f in PAGES:
            final.insert_pdf(rendu(f(), tmp, f.__name__))
    total = len(final)
    for i, pg in enumerate(final):
        if i == 0:
            continue
        r = pg.rect
        txt = f"IKÉASTRE · veille & viabilité · {i + 1} / {total}"
        w = pymupdf.get_text_length(txt, fontname="helv", fontsize=6.5)
        pg.insert_text((r.width - w - 8 * 2.835, r.height - 1.6 * 2.835), txt, fontname="helv", fontsize=6.5, color=(0.46, 0.46, 0.46))
    final.set_metadata({"title": "Veille stratégique, viabilité & choix stratégiques · IKÉASTRE", "author": "Loris Demeaux, Tobias Ringot, Eliott Haudiquert",
                        "subject": "Dossier PFR Bloc 1 · Phase 4 · Veille stratégique, business model & arbitrages budgétaires"})
    final.save(SORTIE, garbage=3, deflate=True)
    print(f"PDF : {SORTIE.name} · {total} pages")
