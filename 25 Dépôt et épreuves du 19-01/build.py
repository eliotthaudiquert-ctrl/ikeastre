"""Dépôt et épreuves du 19/01/2027 (module Cadrage stratégique & roadmap).

1. Fiches de contribution (½ page chacune, déposée par chaque membre avec le dossier commun).
   Premier jet tiré de l'historique du dépôt GitHub et du journal d'avancement : faits seulement.
   Chacun relit et complète la sienne (ce qui n'apparaît pas dans le dépôt, son usage exact de l'IA).
2. Préparation des épreuves individuelles : les 5 thèmes du questionnaire EF1 à EF5 et 3 décisions
   déjà rédigées sur les 5 axes de la justification écrite (fiche « Détail livrable – évaluations »).
Usage : python build.py  →  « Fiche de contribution - <prénom>.pdf » (×3) + « Préparation des épreuves du 19-01.pdf »
"""
import html
import platform
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
LOGO = (ICI.parent / "assets" / "ikea-logo.png").as_uri()

# --------------------------------------------------------------------------- fiches de contribution
# Chaque ligne = un fait vérifiable dans le dépôt (commit ou journal d'avancement). « À compléter » = à écrire par la personne.
FICHES = {
    "Eliott": dict(
        nom="Eliott Haudiquert",
        role="Études et données (répartition du backlog) ; porte les risques « projection » et « données ».",
        parties=[
            ("01 · 02 · 03", "Note de cadrage (15/12) avec le journal simulé des échanges ; parties prenantes (17 acteurs) ; objectifs SMART et KPI ; partie 01 du dossier final."),
            ("05 · 06", "Analyse de faisabilité au format de la séance 06 : matrice de 8 fonctionnalités, registre de 12 risques et 4 opportunités, 3 ajustements ; budget recalculé (292 552 à 322 552 € HT) ; écologie, inclusion, accessibilité et droits."),
            ("07", "Roadmap et rétroplanning : 4 phases, Gantt depuis la date cible du 15/12/2028, méthode hybride, RACI, fiches des profils."),
            ("Dossier", "Assemblage du dossier final (synthèse de cadrage, intercalaires) ; ajout de F16 au backlog pour aligner backlog et traçabilité."),
            ("Outils", "Dépôt GitHub partagé, page d'avancement en ligne, veille stratégique Session 1 (grille des 8 champs), proposition V3, vidéo de campagne."),
        ],
        decisions="Choix du 18/12 (faisabilité et roadmap), à valider à trois : café coworking testé à Angers seulement, DJ sets et ateliers une fois par trimestre, date cible du bilan au 15/12/2028, méthode hybride.",
        equipe="Mise en place du dépôt GitHub commun et de la règle de synchro ; mise à jour du backlog et des matrices pour suivre le périmètre ajusté ; points d'étape dans le groupe Teams.",
        ia="Claude (Anthropic) : recherche et vérification des sources, rédaction de premiers jets, calculs du budget, mise en page des PDF. Choix du projet, arbitrages et relecture faits par moi et l'équipe.",
    ),
    "Loris": dict(
        nom="Loris Demeaux",
        role="PO (répartition du backlog) ; porte les risques « accès » et « reprise ».",
        parties=[
            ("01 · 02", "Dossier Gen Z et personas Léa, Noah, Inès (V3) ; dossier ciblage et positionnement « À ta mesure, pas au prix du sur-mesure » (validé à trois le 14/12)."),
            ("04", "Backlog fonctionnel initial (séance 04) : 15 fonctionnalités, 22 user stories, critères d'acceptation et d'accessibilité, MoSCoW, traçabilité ; répartition des tâches en points d'effort."),
            ("Oral", "Présentation animée de tout le projet pour la classe (17/12) et récap du projet en une page."),
            ("Pilotage", "Kit de pilotage agile (charte, RACI, backlog) ; veille Session 1 en complément (21 informations, angle Gen Z)."),
        ],
        decisions="À compléter par Loris (ex. : choix des priorités MoSCoW du backlog).",
        equipe="À compléter par Loris.",
        ia="À compléter par Loris : outil utilisé, ce qui a été fait avec, ce qui a été relu.",
    ),
    "Tobias": dict(
        nom="Tobias Ringot",
        role="Création et campagne (répartition du backlog) ; porte les risques « humour », « coworking », « boucle de viralité » et « événements ».",
        parties=[
            ("01", "Première segmentation du marché (12/10) et fiche d'hypothèses clients tirées d'avis en ligne, versées au dépôt ; user story principale (persona Léa) ajoutée à la note de cadrage."),
            ("04", "Matrices de la séance 05 : matrice complète par domaine et matrice de traçabilité (besoin → objectif → fonctionnalité → critère) ; proposition de F16 « obtenir de l'aide »."),
            ("05", "Contrôle de cohérence entre note, présentation, matrices et faisabilité (vélo cargo abandonné, F04 maintenue, repli du risque R3)."),
            ("Veille", "Veille Session 1 : compléments MARKET (5 dimensions, questions MARKET, plan de veille continue), grille du cours remplie, présentation orale de 11 slides."),
        ],
        decisions="À compléter par Tobias (ex. : F16 « obtenir de l'aide » proposée en séance 05).",
        equipe="À compléter par Tobias.",
        ia="À compléter par Tobias : outil utilisé, ce qui a été fait avec, ce qui a été relu.",
    ),
}


def e(s):
    return html.escape(s, quote=False)


CSS = """
:root{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);font-size:10.4px;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 portrait;margin:12mm 13mm}
.top{display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid var(--bleu);padding-bottom:6px;margin-bottom:8px}
.top img{height:20px}.top span{font-size:9px;color:var(--gris)}
.ey{color:var(--bleu);font-weight:700;font-size:10px}
h1{font-size:18px;font-weight:800;letter-spacing:-.3px;margin:1px 0 2px}
h2{font-size:11.5px;font-weight:800;color:var(--bleu);margin:9px 0 4px}
.id{display:grid;grid-template-columns:30mm 1fr;gap:2px 8px;font-size:10px;margin:6px 0 4px}
.id dt{color:var(--doux);font-weight:600}.id dd{font-weight:700}
table{width:100%;border-collapse:collapse}
td{border-bottom:1px solid var(--filet);padding:3px 5px;vertical-align:top}
td.p{font-weight:800;color:var(--bleu);width:22mm;white-space:nowrap}
.k{font-weight:800}
.todo{background:#fff1a8;padding:0 3px}
.note{font-size:8.6px;color:var(--doux);margin-top:8px;border-top:1px solid var(--filet);padding-top:4px}
.sign{display:flex;justify-content:space-between;margin-top:14px;font-size:9.5px}
.sign div{border-top:1px solid var(--noir);padding-top:3px;width:70mm}
"""
FONTS = '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'


def mark(s):
    return f'<span class="todo">{e(s)}</span>' if s.startswith("À compléter") else e(s)


def fiche(cle):
    f = FICHES[cle]
    rows = "".join(f'<tr><td class="p">{e(a)}</td><td>{e(b)}</td></tr>' for a, b in f["parties"])
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">{FONTS}<style>{CSS}</style></head><body>
<div class="top"><img src="{LOGO}" alt="IKEA"><span>Projet IKÉASTRE · Brand Experience 2030 · Cadrage stratégique &amp; roadmap</span></div>
<div class="ey">Fiche personnelle de contribution · à joindre au dossier commun</div>
<h1>{e(f["nom"])}</h1>
<dl class="id"><dt>Parcours</dt><dd><span class="todo">MKTCD / CREADD (à cocher)</span></dd><dt>Marque attribuée</dt><dd>IKEA</dd><dt>Équipe</dt><dd>Loris Demeaux, Tobias Ringot, Eliott Haudiquert</dd><dt>Rôle dans l'équipe</dt><dd>{e(f["role"])}</dd></dl>
<h2>Ce que j'ai produit, par partie du dossier</h2>
<table>{rows}</table>
<h2>Décisions que j'ai portées</h2><p>{mark(f["decisions"])}</p>
<h2>Travail en équipe</h2><p>{mark(f["equipe"])}</p>
<h2>Usage de l'IA</h2><p>{mark(f["ia"])}</p>
<div class="sign"><div>Date : 19/01/2027</div><div>Signature :</div></div>
<p class="note">Premier jet tiré de l'historique du dépôt GitHub de l'équipe et du journal d'avancement (faits datés). Le travail fait hors du dépôt n'y apparaît pas : à ajouter par la personne. Concept académique indépendant, non affilié à IKEA.</p>
</body></html>"""


# --------------------------------------------------------------------------- préparation des épreuves
THEMES = [
    ("EF · Analyser le besoin",
     "<b>Demande initiale</b> = ce que le client dit vouloir. <b>Problème rencontré</b> = ce qui bloque vraiment, à vérifier. <b>Besoin réel</b> = ce que l'utilisateur cherche à accomplir. On questionne et on reformule pour ne pas répondre à la mauvaise question.",
     "Demande : rapprocher IKEA de la Gen Z par l'humour. Problème : l'accès s'ajoute au prix (29 % des 18-26 ans sans permis). Besoin : s'équiper vite, sans voiture, sûr de son choix. Le journal simulé (16/10) montre le passage d'« IKEA en général » aux IKEA Compact."),
    ("EF · Vision, objectifs SMART et KPI",
     "<b>Vision</b> = l'état visé, en une phrase. <b>Stratégie</b> = les grands choix pour y aller. <b>Objectif</b> = un résultat mesurable. SMART : spécifique, mesurable, atteignable, réaliste, temporel. Un <b>KPI</b> a une formule, un point de départ, une cible, une échéance et une source (ou « à mesurer »).",
     "Vision : devenir le réflexe des 18-25 ans à chaque emménagement. Stratégie : les IKEA Compact + un pilote avant d'ouvrir. Objectif : 85 % des 18-25 ans satisfaits au 31/12/2031 ; KPI = notes 4 ou 5 sur 5 ÷ réponses (questionnaire dans l'appli, mensuel) ; départ à mesurer en 2027."),
    ("EF · Spécifications fonctionnelles",
     "Besoin → <b>user story</b> (« En tant que…, je veux…, afin de… ») → <b>critère d'acceptation vérifiable</b> (« Étant donné…, quand…, alors… ») → <b>critère d'accessibilité</b> (perceptible, utilisable, compréhensible, robuste ; WCAG 2.2 / RGAA). Priorité MoSCoW : Must, Should, Could, Won't.",
     "F02 prix livré : « Étant donné que j'ai ajouté des articles à ma sélection, quand j'indique mon code postal, alors le total des meubles, le prix de livraison, la reprise déduite et le total final s'affichent sur des lignes séparées, avant la validation. » Accessibilité : chaque montant a un libellé écrit, jamais un simple code couleur (WCAG 1.4.1)."),
    ("EF · Faisabilité et risques",
     "Contraintes à vérifier : technique, organisation (qui décide, réalise, valide), budget, délai, réglementaire et droits, ressources. Un <b>risque</b> : « À cause de [cause], il se peut que [événement], ce qui entraînerait [conséquence] » ; probabilité et impact ; réponse : éviter, réduire, transférer ou accepter ; une prévention et un responsable.",
     "À cause d'un accord sur les données non signé, il se peut que la mesure de départ soit impossible, ce qui rendrait le bilan 2028 non chiffré. Réponse : éviter, accord signé au 31/03/2027 ; repli : questionnaire anonyme."),
    ("EF · Roadmap et planification",
     "Un <b>jalon</b> = un moment de décision ou de vérification, sans durée (◆). Un <b>livrable</b> = ce qui est produit et remis (■). Le <b>rétroplanning</b> part de la date cible et remonte chaque étape au plus tard. RACI : R réalise, A décide et répond (un seul), C consulté, I informé.",
     "Jalon J4 « Go pilote » le 15/05/2028 ; livrable L4 « dispositif prêt ». Date cible : bilan du pilote le 15/12/2028 ; on remonte : 6 mois de pilote dès le 01/06, recette en avril, développement dès janvier 2028."),
]

DECISIONS = [
    ("Tester le café coworking à Angers seulement",
     ["Ajustement A2 de la faisabilité, le 18/12/2026, avant le pilote de 2028. Au départ : un café coworking dans les 3 Compact.",
      "Le café coworking répond à la demande initiale (rencontrer la marque). Mais c'est le poste le plus cher et le plus incertain : risque qu'il occupe la place sans faire acheter, sur des surfaces de 3 500 m² à Angers.",
      "Un seul Compact suffit à mesurer s'il fait vendre les meubles d'exposition. Équipement de 20 000 à 50 000 € et un seul barista au lieu de trois : 111 168 à 171 168 € économisés avec les soirées trimestrielles. Cohérent avec « on prouve avant d'investir ».",
      "Budget du pilote ramené à 292 552-322 552 € HT. Limoges et Le Mans n'ont pas de café pendant le pilote (différé). F08 adaptée dans le backlog et les matrices. Compromis : moins de données, un seul contexte de ville.",
      "Angers n'est peut-être pas représentatif. À vérifier : la place disponible avec IKEA, les ventes des meubles d'exposition pendant le pilote. Si le bilan 2028 est bon, on l'étend."]),
    ("Retirer la livraison en vélo cargo",
     ["Ajustement A1, le 14/12/2026, après la proposition V3 qui promettait « le vélo cargo en 2 h ».",
      "Le besoin : repartir sans voiture avec ses meubles. En vérifiant les adresses, les 3 Compact sont en zone commerciale, à 6-8 km de la mairie, et IKEA France n'a pas de service de vélo cargo actif.",
      "Une promesse intenable aurait déçu la cible. On garde le besoin avec d'autres moyens : itinéraire bus et tram (F03), point relais et location d'utilitaire (F04). Le commanditaire simulé a validé et demandé d'afficher les lignes.",
      "Une fonctionnalité de moins, un partenaire en moins (Olvo), des coûts en moins. Compromis : repartir reste moins simple qu'une livraison en 2 h.",
      "À vérifier : si le point relais et la location suffisent pour les gros meubles (questionnaire 2027). La question peut revenir au bilan 2028."]),
    ("Faire un pilote de 6 mois avant d'ouvrir de nouveaux Compact",
     ["Arbitrage n° 3 de la note de cadrage (15/12/2026) ; c'est lui qui fixe la date cible du 15/12/2028.",
      "IKEA investit déjà 35 M€ pour 10 Compact de plus d'ici 2030, et le commanditaire veut une preuve chiffrée avant d'ouvrir en villes étudiantes.",
      "Ouvrir directement coûterait plus cher sans savoir ce qui marche. Le pilote dans les 3 Compact existants mesure chaque action avec les 4 KPI et coûte moins de 1 % des 35 M€.",
      "Planning en 4 phases : études 2027, pilote de juin à novembre 2028, généralisation, puis ouvertures. Il faut un accord sur les données dès 2027 (chemin critique) et un chef de projet en 2028.",
      "6 mois suffisent-ils pour voir un effet sur les nouveaux clients ? À confirmer avec IKEA. Si l'accord sur les données n'est pas signé, le bilan sera moins précis."]),
]
AXES = ["1 · Présenter la décision", "2 · Expliquer le besoin ou le problème", "3 · Justifier le choix", "4 · Analyser les conséquences", "5 · Limites et points à vérifier"]


def prep():
    th = "".join(f'<div class="th"><h3>{t}</h3><p>{d}</p><p class="ex"><b>Chez nous :</b> {e(x)}</p></div>' for t, d, x in THEMES)
    dec = "".join(f'<div class="dc"><h3>{e(t)}</h3>' + "".join(f'<p><b>{a}</b> {e(v)}</p>' for a, v in zip(AXES, vals)) + "</div>" for t, vals in DECISIONS)
    css = CSS + """
.th{border-left:4px solid var(--bleu);padding:4px 8px;margin-bottom:6px;background:#fafafa}
.th h3,.dc h3{font-size:11px;font-weight:800;margin-bottom:2px}
.ex{color:var(--gris);margin-top:2px}.ex b{color:var(--bleu)}
.dc{border:1px solid var(--filet);border-top:3px solid var(--jaune);padding:6px 8px;margin-bottom:7px;break-inside:avoid}
.dc p{margin:2px 0}.dc p b{color:var(--bleu)}
.pb{break-before:page}
.box{background:#fff7d1;border-left:4px solid var(--jaune);padding:5px 8px;margin:6px 0}
"""
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8">{FONTS}<style>{css}</style></head><body>
<div class="top"><img src="{LOGO}" alt="IKEA"><span>Projet IKÉASTRE · Cadrage stratégique &amp; roadmap · épreuves du 19/01/2027</span></div>
<div class="ey">Préparation · questionnaire EF1 à EF5 (15 min, 3 points)</div>
<h1>Les 5 méthodes à savoir expliquer, avec notre exemple.</h1>
<div class="box">Mardi 19/01/2027 : 13 h 35 questionnaire (5 questions, 0,6 point chacune) · 13 h 50 justification écrite (30 min, 1 page, 3 points) · ensuite vérification du dossier et dépôt sur Moodle par chacun (dossier commun + fiche de contribution).</div>
{th}
<div class="pb"></div>
<div class="top"><img src="{LOGO}" alt="IKEA"><span>Projet IKÉASTRE · Cadrage stratégique &amp; roadmap · épreuves du 19/01/2027</span></div>
<div class="ey">Préparation · justification écrite (30 min, 1 page, 3 points)</div>
<h1>3 décisions déjà rédigées sur les 5 axes.</h1>
<p style="color:var(--gris);margin-bottom:6px">Le jour J, on en choisit une (ou celle qui est demandée) et on la réécrit de mémoire. Les chiffres viennent de la note de cadrage et des dossiers 21 et 23.</p>
{dec}
<p class="note">Rédigé avec Claude à partir de nos livrables ; à relire et à s'approprier avec ses propres mots. Concept académique indépendant, non affilié à IKEA.</p>
</body></html>"""


def chrome():
    if platform.system() == "Darwin":
        for app in ("Google Chrome", "Brave Browser"):
            pa = Path(f"/Applications/{app}.app/Contents/MacOS/{app}")
            if pa.exists():
                return str(pa)
    return r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def pdf(html_txt, nom):
    h = ICI / f"{nom}.html"
    h.write_text(html_txt, encoding="utf-8")
    out = ICI / f"{nom}.pdf"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", h.as_uri()], check=True, capture_output=True)
    print("PDF :", out.name)


if __name__ == "__main__":
    for cle in FICHES:
        pdf(fiche(cle), f"Fiche de contribution - {cle}")
    pdf(prep(), "Préparation des épreuves du 19-01")
