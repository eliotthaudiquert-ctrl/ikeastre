"""Faisabilité et risques (cours Cadrage stratégique & roadmap, étape du 18/12 ; partie 05 du dossier final).

Consigne : faisabilité technique, budgétaire et temporelle + ressources et compétences ; matrice de faisabilité
(au moins 4 fonctionnalités) ; registre des risques (au moins 3, prévention + responsable) ; au moins 2 ajustements
de périmètre justifiés.
Choix d'Eliott (18/12/2026) : 8 fonctionnalités clés, note de 1 à 3 par critère (total sur 15) avec un verdict ;
ajustements = café coworking dans 1 seul Compact (Angers) + DJ sets et ateliers 1 par trimestre (le vélo cargo
retiré le 14/12 compte comme premier ajustement).
Base : note de cadrage (15), backlog (16), répartition (17), matrices (20). Sources reprises de la note de cadrage.
Usage : python build.py  →  « Faisabilité et risques IKEA.xlsx » + faisabilite.html + « Faisabilité et risques IKEA.pdf »
"""
import html
import platform
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Faisabilité et risques IKEA"

# ---------------------------------------------------------------- 1. Faisabilité par axe
# (axe, verdict, couleur, points)
AXES = [
    ("Technique", "Faisable, un point à prouver", "orange", [
        "<b>Ce qui existe déjà</b> : le scan de pièce de l'appli IKEA (Kreativ, qui sait aussi effacer les meubles existants) <span class=\"ref\">[1]</span>, "
        "les sols interactifs vendus clés en main <span class=\"ref\">[2]</span>, les plans projetés au sol à taille réelle <span class=\"ref\">[3]</span>, "
        "le rachat de meubles IKEA contre un bon d'achat <span class=\"ref\">[4]</span>, les horaires de bus et de tram en données ouvertes <span class=\"ref\">[5]</span>.",
        "<b>Ce qui est nouveau</b> : passer du scan Kreativ à la projection au sol (jamais vu, d'où le prototype 2027) ; déduire la reprise "
        "et relever le code de campagne directement en caisse ; un consentement séparé pour le scan, l'âge et le code.",
        "<b>Rien à inventer de zéro</b> : chaque brique s'appuie sur un service IKEA ou un produit du marché. Le seul vrai inconnu est le pont scan → sol.",
    ]),
    ("Budgétaire", "Faisable après ajustement", "vert", [
        "<b>Avant ajustement</b> : 403 720 à 493 720 € HT pour les études 2027 et le pilote 2028 (note de cadrage).",
        "<b>Après les 2 ajustements</b> (café coworking dans 1 Compact, DJ sets et ateliers 1 par trimestre) : "
        "<b>292 552 à 322 552 € HT</b>, soit 111 168 à 171 168 € de moins.",
        "<b>Ordre de grandeur</b> : moins de 1 % des 35 M€ qu'IKEA prévoit d'investir en France sur 2026-2030 <span class=\"ref\">[6]</span>.",
        "<b>Pas encore chiffré</b> : contenu projeté, montant des reprises, kit, avantage étudiant, développements dans l'appli, modération des reposts.",
    ]),
    ("Temporelle", "Faisable si les données sont signées tôt", "orange", [
        "<b>Chemin critique</b> : accord données (F12) → mesure de départ des 4 KPI en 2027 → pilote 6 mois en 2028 → bilan fin 2028 → décision 2030. "
        "Sans accord signé, aucune mesure ne démarre (condition du commanditaire).",
        "<b>À lancer dès début 2027</b> : accord données, consultation des prestataires de projection, plan d'implantation à Angers, accord des centres commerciaux pour les soirées.",
        "<b>Marge</b> : 2029-2030 sert à généraliser dans les Compact existants, avant les 10 ouvertures prévues d'ici 2030 <span class=\"ref\">[6]</span>. "
        "Un retard de 2027 décale le bilan, pas la cible du 31/12/2031.",
    ]),
    ("Ressources et compétences", "Faisable, 2 rôles à confirmer", "orange", [
        "<b>Chiffrés</b> : chef de projet (1 an), barista, prestataire de sols interactifs, DJ et animateurs d'ateliers, micro-influenceurs, institut d'études.",
        "<b>Internes à IKEA</b> : équipe digitale (appli, IKEA Family), protection des données et juridique, équipes de caisse (reprise, code de campagne).",
        "<b>À confirmer</b> : qui modère et reposte les contenus des jeunes (F14) ; qui met à jour les itinéraires de chaque Compact (F03).",
    ]),
]

# Ressources : rôle, qui, compétences, coût
RESS = [
    ("Chef de projet", "Recrutement, CDI cadre, 1 an", "Pilotage, budget, relation avec IKEA, bilan du pilote", "76 257 € [7]"),
    ("Institut d'études", "Prestataire", "Entretiens, groupes tests, questionnaire, test du prototype", "35 700 € [8]"),
    ("Sols interactifs", "Prestataire", "Matériel, pose, licence ; pont avec le scan Kreativ à prouver", "40 011 € [2][9]"),
    ("Barista", "1 CDD de 6 mois au SMIC (Angers)", "Café, accueil du coworking, réservations", "14 414 € [7]"),
    ("DJ et animateurs d'ateliers", "Prestataires", "Soirées, ateliers de personnalisation ; Sacem", "21 170 € [10][11]"),
    ("Micro-influenceurs et médias", "Prestataires", "Amorce de la boucle de viralité, achat d'espace", "85 000 € [12]"),
    ("Équipe digitale IKEA", "Interne IKEA", "Prix livré, consentement, code, questionnaire, réservation", "À chiffrer avec IKEA"),
    ("Protection des données", "Interne IKEA", "Accord de partage, base légale, durées de conservation", "Interne IKEA"),
    ("Équipes de caisse", "Interne IKEA", "Contrôle qualité de la reprise, relevé du code", "Formation à prévoir"),
    ("Modération et repost", "À confirmer", "Demander l'accord, modérer, reposter (F14)", "À chiffrer"),
]

# Budget avant / après
BUDGET = [
    ("Études 2027", "inchangé", "35 700 €", "35 700 €"),
    ("Pièce projetée", "inchangé", "40 011 €", "40 011 €"),
    ("Café coworking", "1 Compact (Angers) au lieu de 3", "60 000 à 150 000 €", "20 000 à 50 000 €"),
    ("Baristas", "1 CDD de 6 mois au lieu de 3", "43 243 €", "14 414 €"),
    ("DJ sets et ateliers", "6 + 6 séances au lieu de 18 + 18 (Sacem 6 × 178 €)", "63 509 €", "21 170 €"),
    ("Campagne", "inchangé", "85 000 €", "85 000 €"),
    ("Chef de projet", "inchangé", "76 257 €", "76 257 €"),
]
TOTAL = ("Total HT", "403 720 à 493 720 €", "292 552 à 322 552 €")

# ---------------------------------------------------------------- 2. Matrice de faisabilité
CRIT = ["Technique", "Budget", "Délai", "Ressources", "Réglementaire"]
# ID, nom, priorité, notes (1 = difficile, 3 = facile), ce qui fait baisser la note, verdict, condition
MAT = [
    ("F01", "Pièce projetée au sol", "Must", [1, 2, 2, 2, 1],
     "Pont scan Kreativ → sol jamais testé ; le scan du logement est une donnée personnelle.",
     "À tester", "Prototype 2027 sur un sol avant les 3 Compact."),
    ("F02", "Prix livré chez soi", "Must", [2, 2, 3, 2, 2],
     "Tarifs de livraison des Compact à obtenir ; le prix affiché doit être celui du ticket.",
     "Go sous condition", "Tarifs fournis par IKEA en 2027."),
    ("F03 F04", "Venir et repartir sans voiture", "Must / Should", [3, 3, 3, 2, 3],
     "Personne n'est encore chargé de mettre les itinéraires à jour ; points relais à recenser.",
     "Go", "Un responsable par Compact."),
    ("F05", "Reprise déduite du panier", "Should", [2, 2, 2, 1, 3],
     "Contrôle qualité en caisse et stockage des meubles repris dans un petit magasin.",
     "Go sous condition", "Grille de rachat IKEA existante, place de stockage."),
    ("F08", "Café coworking", "Should", [2, 1, 2, 1, 2],
     "Poste le plus cher et le plus incertain (60 à 150 k€) ; baristas ; place dans 3 500 m².",
     "Ajusté", "1 seul Compact : Angers (ajustement 2)."),
    ("F09", "DJ sets et ateliers", "Could", [3, 1, 2, 2, 1],
     "36 séances à payer ; Sacem, sécurité du public, accord du centre commercial à chaque soirée.",
     "Ajusté", "1 par trimestre (ajustement 3)."),
    ("F12", "Consentement aux données (RGPD)", "Must", [2, 3, 1, 2, 1],
     "Accord de partage avec IKEA avant toute mesure : il bloque tout le reste.",
     "Go, en premier", "Signé avant la mesure de départ 2027."),
    ("F10", "Code de campagne relevé en caisse", "Must", [2, 3, 2, 2, 2],
     "Relevé en caisse à organiser ; le suivi du code est une donnée personnelle.",
     "Go sous condition", "Après l'accord données (F12)."),
]
VERD = {"Go": "#d7ecd9", "Go, en premier": "#d7ecd9", "Go sous condition": "#d6e6f5", "À tester": "#fff3b0", "Ajusté": "#ffe2c2"}
NOTE_BG = {1: "#f4d6d6", 2: "#fff3b0", 3: "#d7ecd9"}

# ---------------------------------------------------------------- 3. Registre des risques
# ID, risque, catégorie, P, I, prévention, si ça arrive, responsable, signal d'alerte
RISQ = [
    ("R1", "Le prototype de projection n'est pas prêt pour le pilote 2028", "Technique · délai", 2, 3,
     "Consulter les prestataires de sols interactifs dès début 2027 ; prototype sur un seul sol",
     "Pilote avec un plan de pièce saisi à la main (dimensions) au lieu du scan", "Eliott",
     "Prototype non validé à la fin du 1er semestre 2027"),
    ("R2", "La pièce projetée est peu utilisée ou trop chère", "Business", 2, 3,
     "Test du prototype en 2027 ; suivi du taux d'usage pendant le pilote",
     "Repli sur Kreativ, sur tablette en magasin", "Eliott",
     "Part des acheteurs 18-25 ans ayant utilisé la projection (mensuel)"),
    ("R3", "IKEA ne partage pas ses données, ou l'accord est signé trop tard", "Réglementaire · délai", 2, 3,
     "Accord sur les données négocié en premier, dès 2027", "Indicateurs de secours : codes de campagne, questionnaire",
     "Eliott", "Pas d'accord signé avant la mesure de départ 2027"),
    ("R4", "Peu de contenus spontanés : la boucle de viralité ne démarre pas", "Marketing", 2, 3,
     "Micro-influenceurs locaux à chaque lancement ; moments testés en 2027 (« est-ce que vous le filmeriez ? »)",
     "Mettre en avant les moments permanents (projection, faux produits) ; plus d'achat d'espace", "Tobias",
     "Part des contenus non produits par IKEA (écoute sociale, mensuel)"),
    ("R5", "Le budget dépasse la fourchette prévue", "Budget", 2, 2,
     "Devis avant chaque engagement ; revue du budget à chaque jalon ; 2 ajustements déjà faits",
     "Différer les Could (avantage étudiant, faux produits en rayon)", "Eliott",
     "Postes encore à chiffrer : contenu projeté, reprise, kit, avantage, appli, modération"),
    ("R6", "Pas assez de place dans le Compact pour tout tester", "Organisation", 2, 2,
     "Plan d'implantation avec IKEA en 2027 ; café coworking dans un seul Compact (Angers, 3 500 m²)",
     "Café sans coworking, ou mobilier déplaçable", "Loris", "Plan d'implantation refusé par le magasin"),
    ("R7", "Le Compact reste jugé trop loin, même desservi", "Marché", 2, 2,
     "Itinéraire bus et tram dans l'appli et sur la page du magasin ; question sur l'accès dans le questionnaire 2027",
     "Mettre en avant le point relais et la location d'utilitaire", "Loris",
     "« Accès » reste le 1er frein cité dans le questionnaire"),
    ("R8", "La reprise est mal estimée", "Budget", 2, 2,
     "Contrôle qualité en caisse, avec la grille de rachat IKEA existante",
     "Revenir au rachat classique contre un bon d'achat, déjà proposé par IKEA", "Loris",
     "Écarts entre montant repris et valeur de revente"),
    ("R9", "Le coworking occupe la place sans faire acheter", "Business", 2, 2,
     "Places sur réservation (IKEA Family) ; suivi des ventes des meubles d'exposition ; test à Angers seulement",
     "Réduire le nombre de places et rendre la surface à la vente", "Tobias",
     "Ventes des meubles d'exposition du coworking (mensuel)"),
    ("R10", "Personne ne modère ni ne reposte les contenus des jeunes", "Ressources", 2, 2,
     "Désigner dès 2027 l'équipe d'IKEA chargée de demander les accords et de reposter (F14)",
     "Le chef de projet assure le repost pendant le pilote", "Eliott", "Contenus repérés mais non repostés"),
    ("R11", "L'humour est mal reçu", "Image", 1, 3,
     "Deux groupes tests en 2027 ; humour lié à la marque ; relecture avant chaque publication",
     "Retirer la publication et la remplacer", "Tobias", "Commentaires négatifs sur une publication"),
    ("R12", "Les événements gênent ou ratent la cible", "Organisation", 1, 2,
     "Après la fermeture, sur inscription ; accord du centre commercial ; 1 par trimestre",
     "Ateliers seuls, sans DJ set", "Tobias", "Part des 18-25 ans parmi les inscrits"),
]


def niveau(c):
    return ("Élevée", "#f4d6d6") if c >= 6 else ("Moyenne", "#fff3b0") if c >= 3 else ("Faible", "#d7ecd9")


# ---------------------------------------------------------------- 4. Ajustements de périmètre
AJUST = [
    ("1", "14/12/2026", "Venir et repartir sans voiture",
     "Bus et tram, point relais, location d'utilitaire (F03, F04)",
     "Livraison en vélo cargo en 2 h",
     "Les 3 Compact sont à 6-8 km de la mairie <span class=\"ref\">[13]</span> et IKEA France n'a pas de service de vélo cargo actif. "
     "Le Compact d'Angers est relié au campus de Belle-Beille et aux gares par le bus E20, 86 passages le mercredi <span class=\"ref\">[5]</span>.",
     "Le besoin « sans voiture » reste couvert, avec des services qui existent déjà : note de 14 sur 15 dans la matrice.",
     "Plus de livraison en 2 h : le jeune repart en bus avec les petits articles, les gros passent par le relais ou l'utilitaire."),
    ("2", "18/12/2026", "Café coworking",
     "Un seul Compact pendant le pilote : Angers",
     "Café coworking dans les 3 Compact dès 2028",
     "C'est le poste le plus cher et le plus incertain (60 000 à 150 000 € d'équipement <span class=\"ref\">[14]</span>, 3 baristas) et la note la plus basse "
     "de la matrice avec la pièce projetée (8 sur 15). Angers : 3 500 m² <span class=\"ref\">[15]</span> et le bus direct vers le campus <span class=\"ref\">[5]</span>.",
     "Équipement 20 000 à 50 000 € au lieu de 60 000 à 150 000 € ; 1 barista au lieu de 3 (14 414 € au lieu de 43 243 €).",
     "On ne compare plus 3 magasins pour le coworking. Limoges et Le Mans sont différés au bilan 2028 : on généralise si les ventes des meubles d'exposition suivent."),
    ("3", "18/12/2026", "DJ sets et ateliers",
     "1 DJ set et 1 atelier par trimestre et par Compact (6 + 6 séances)",
     "1 de chaque par mois et par Compact (18 + 18 séances)",
     "Budget et réglementaire notés 1 sur 3 : chaque soirée demande un DJ, la Sacem, la sécurité du public et l'accord du centre commercial "
     "<span class=\"ref\">[10][11]</span>. Moins de séances, ce sont moins d'accords à obtenir.",
     "21 170 € au lieu de 63 509 €, soit 42 339 € de moins.",
     "Moins de moments filmables pour la boucle de viralité (risque R4) : la pièce projetée et les faux produits deviennent les moments de tous les jours."),
]
APRES = [
    ("Inclus dans le pilote 2028", "Pièce projetée et prix livré, reprise, kit premier appart, avantage étudiant, campagne et viralité, "
     "venir et repartir sans voiture dans les 3 Compact ; DJ sets et ateliers 1 par trimestre ; café coworking à Angers."),
    ("Exclu", "Grands IKEA de périphérie ; refonte de l'appli IKEA ; vélo cargo."),
    ("Différé au bilan 2028", "Café coworking à Limoges et au Mans ; rythme mensuel des DJ sets et ateliers. Repris si le bilan chiffré le justifie."),
]

SOURCES = [
    "Engadget, S. Dent, 22/06/2022, IKEA Kreativ : « build a complete 3D replica of them, then let you delete your existing furniture » ; App Store, appli IKEA France, consultée le 24/11/2026 — engadget.com",
    "ActiveFloor via EyeClick, prix relevés en juin 2026 (page d'un concurrent) : sol interactif 11 900 €, licence 1 020 € — eyeclick.com",
    "Lifesize Plans, plans projetés au sol à taille réelle, consulté le 14/12/2026 — lifesizeplans.com",
    "IKEA France, service de reprise, consulté le 15/12/2026 : « Nous les rachetons contre un bon d'achat » — ikea.com/fr",
    "Horaires officiels Irigo, Setram et Limoges Métropole, transport.data.gouv.fr, relevés le 15/12/2026 pour le mercredi 16/12/2026",
    "Ingka, Choose France, 01/06/2026 : 35 M€ sur 2026-2030, « 10 additional locations » — ingka.com",
    "Urssaf, simulateur mon-entreprise.urssaf.fr, calcul du 18/12/2026, entreprise de plus de 250 salariés : CDD au SMIC 2 402 € par mois ; cadre à 53 000 € brut (APEC, déc. 2025), 6 355 € par mois",
    "IntoTheMinds, « Combien coûte une étude de marché », 12/04/2026 — intotheminds.com",
    "Académie de Normandie, « Socle numérique de base », tarifs de janvier 2021 : installation d'un courte focale 400 à 500 € TTC — ac-normandie.fr",
    "Funbooker, DJ pour 100 personnes à 1 350 € HT ; atelier de personnalisation à partir de 2 000 € — funbooker.com",
    "Grille Sacem 2025-2026 relayée par PlaySafe (vérifiée le 07/10/2026) : 178 € par séance avec DJ, à confirmer sur devis Sacem — playsafe.fm",
    "Matriochka Influences via CB News, 07/09/2026 : 3 000 € médian par micro-influenceur ; Adintime, 17/06/2026 : CPM TikTok de 3 à 8 €",
    "Adresses ikea.com/fr/fr/stores (15/12/2026) ; distances à vol d'oiseau estimées avec OpenStreetMap : 6,2 à 7,9 km de la mairie",
    "Square, budget d'ouverture d'un café, 28/10/2024 : 20 000 à 50 000 € — squareup.com",
    "L'Express Franchise, 21/10/2026, IKEA Compact Angers, 3 500 m² — lexpress-franchise.com",
]


# ================================================================ Excel
def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    import re
    BLEU = "0058A3"
    base, gras = Font(name="Noto Sans", size=10), Font(name="Noto Sans", size=10, bold=True)
    wrap, centre = Alignment(wrap_text=True, vertical="top"), Alignment(horizontal="center", vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))
    net = lambda s: re.sub(r"<[^>]+>", "", s)

    def entete(ws, r, cols):
        for i, (t, w) in enumerate(cols, 1):
            c = ws.cell(r, i, t)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
            c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
            ws.column_dimensions[get_column_letter(i)].width = w

    def titre(ws, t, st):
        ws["A1"], ws["A2"] = t, st
        ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
        ws["A2"].font = Font(name="Noto Sans", size=10, color="484848")

    def ligne(ws, r, vals):
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font, c.alignment, c.border = base, wrap, filet
        return r + 1

    wb = Workbook()
    ws = wb.active
    ws.title = "Faisabilité"
    titre(ws, "Faisabilité · IKÉASTRE · études 2027 + pilote 2028", "Technique, budgétaire, temporelle, ressources et compétences")
    entete(ws, 4, [("Axe", 22), ("Verdict", 30), ("Analyse", 120)])
    r = 5
    for axe, verdict, _, pts in AXES:
        for k, p in enumerate(pts):
            r = ligne(ws, r, [axe if k == 0 else "", verdict if k == 0 else "", net(p)])
            ws.cell(r - 1, 1).font = gras
    r += 1
    entete(ws, r, [("Rôle", 22), ("Qui", 30), ("Compétences", 120), ("Coût HT", 22)])
    r += 1
    for row in RESS:
        r = ligne(ws, r, list(row))
    r += 1
    entete(ws, r, [("Poste", 22), ("Ajustement", 30), ("Avant", 120), ("Après", 22)])
    r += 1
    for row in BUDGET + [(TOTAL[0], "", TOTAL[1], TOTAL[2])]:
        r = ligne(ws, r, list(row))
    ws.cell(r - 1, 1).font = gras

    m = wb.create_sheet("Matrice de faisabilité")
    titre(m, "Matrice de faisabilité · 8 fonctionnalités clés", "Note par critère : 1 = difficile, 2 = faisable avec effort, 3 = faisable facilement ; total sur 15")
    entete(m, 4, [("ID", 8), ("Fonctionnalité", 32), ("Priorité", 12)] + [(c, 12) for c in CRIT]
           + [("Total /15", 10), ("Ce qui fait baisser la note", 60), ("Verdict", 18), ("Condition", 40)])
    r = 5
    for fid, nom, prio, notes, bas, verdict, cond in MAT:
        r = ligne(m, r, [fid, nom, prio] + notes + [sum(notes), bas, verdict, cond])
        for i, n in enumerate(notes, 4):
            c = m.cell(r - 1, i)
            c.alignment, c.fill = centre, PatternFill("solid", fgColor=NOTE_BG[n][1:])
        m.cell(r - 1, 9).font, m.cell(r - 1, 9).alignment = gras, centre
        m.cell(r - 1, 11).font = gras
        m.cell(r - 1, 11).fill = PatternFill("solid", fgColor=VERD[verdict][1:])
    m.freeze_panes = "C5"

    g = wb.create_sheet("Registre des risques")
    titre(g, "Registre des risques · 12 risques", "Probabilité et impact de 1 (faible) à 3 (fort) ; criticité = P × I (6 à 9 élevée, 3 à 4 moyenne, 1 à 2 faible)")
    entete(g, 4, [("ID", 6), ("Risque", 40), ("Catégorie", 18), ("P", 5), ("I", 5), ("P × I", 7), ("Niveau", 10),
                  ("Prévention", 55), ("Si ça arrive", 42), ("Responsable", 13), ("Signal d'alerte", 40)])
    r = 5
    for rid, risque, cat, p, i, prev, repli, resp, sig in RISQ:
        niv, coul = niveau(p * i)
        r = ligne(g, r, [rid, risque, cat, p, i, p * i, niv, prev, repli, resp, sig])
        g.cell(r - 1, 2).font = gras
        g.cell(r - 1, 7).fill = PatternFill("solid", fgColor=coul[1:])
    g.freeze_panes = "C5"

    a = wb.create_sheet("Ajustements de périmètre")
    titre(a, "Ajustements de périmètre · 3 ajustements justifiés", "Option retenue, alternative écartée, raison, gain, compromis accepté")
    entete(a, 4, [("N°", 5), ("Date", 12), ("Sujet", 20), ("Option retenue", 36), ("Alternative écartée", 32),
                  ("Raison du choix", 70), ("Gain", 45), ("Compromis accepté", 55)])
    r = 5
    for row in AJUST:
        r = ligne(a, r, [net(x) for x in row])
    r += 1
    for t, d in APRES:
        a.cell(r, 3, t).font = gras
        a.cell(r, 4, d).font = base
        a.cell(r, 4).alignment = wrap
        a.merge_cells(start_row=r, start_column=4, end_row=r, end_column=8)
        r += 1

    s = wb.create_sheet("Sources")
    for k, src in enumerate(SOURCES, 1):
        s.cell(k, 1, f"[{k}]").font = gras
        s.cell(k, 2, src).font = base
    s.column_dimensions["B"].width = 160
    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


# ================================================================ HTML
def e(s):
    return html.escape(s, quote=False)


def entete_page(crumb, eyebrow, titre, lead):
    return f"""<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>{crumb}</b></span></div>
<div class="intro"><div class="eyebrow">{eyebrow}</div><h1>{titre}</h1><p class="lead">{lead}</p></div>"""


def page():
    axes = "".join(
        f'<div class="axe"><div class="ah"><b>{e(a)}</b><span class="v {c}">{e(v)}</span></div><ul>'
        + "".join(f"<li>{p}</li>" for p in pts) + "</ul></div>" for a, v, c, pts in AXES)
    ress = "".join(f"<tr><td class=\"f\">{e(r)}</td><td>{e(q)}</td><td>{e(c)}</td><td class=\"m\">{e(x)}</td></tr>" for r, q, c, x in RESS)
    bud = "".join(f"<tr><td class=\"f\">{e(p)}</td><td>{e(a)}</td><td class=\"m av\">{e(b)}</td><td class=\"m\">{e(c)}</td></tr>" for p, a, b, c in BUDGET)
    bud += f'<tr class="tot"><td colspan="2">{TOTAL[0]} · études 2027 + pilote 2028</td><td class="m av">{TOTAL[1]}</td><td class="m">{TOTAL[2]}</td></tr>'

    mat = []
    for fid, nom, prio, notes, bas, verdict, cond in MAT:
        mat.append(f'<tr><td class="f"><b>{fid}</b> {e(nom)}</td><td class="p">{e(prio)}</td>'
                   + "".join(f'<td class="n" style="background:{NOTE_BG[n]}">{n}</td>' for n in notes)
                   + f'<td class="tt">{sum(notes)}</td><td>{e(bas)}</td>'
                   + f'<td class="c" style="background:{VERD[verdict]}">{e(verdict)}<i>{e(cond)}</i></td></tr>')

    reg = []
    for rid, risque, cat, p, i, prev, repli, resp, sig in sorted(RISQ, key=lambda x: -x[3] * x[4]):
        niv, coul = niveau(p * i)
        reg.append(f'<tr><td class="f"><b>{rid}</b> {e(risque)}<i>{e(cat)}</i></td><td class="n">{p}</td><td class="n">{i}</td>'
                   f'<td class="n crit" style="background:{coul}">{p * i}</td><td>{e(prev)}</td><td>{e(repli)}</td>'
                   f'<td class="resp">{e(resp)}</td><td class="sig">{e(sig)}</td></tr>')

    adj = "".join(
        f'<div class="adj"><div class="num">{n}</div><div class="body"><div class="hd"><b>{e(suj)}</b><span>{d}</span></div>'
        f'<div class="oa"><div><i>Option retenue</i>{e(ret)}</div><div class="x"><i>Alternative écartée</i>{e(alt)}</div></div>'
        f'<p><b>Pourquoi</b> {raison}</p><p><b>Gain</b> {e(gain)}</p><p><b>Compromis accepté</b> {e(comp)}</p></div></div>'
        for n, d, suj, ret, alt, raison, gain, comp in AJUST)
    apres = "".join(f'<div class="ap"><b>{e(t)}</b>{e(d)}</div>' for t, d in APRES)
    src = "".join(f"<p><b>[{k}]</b> {e(s)}</p>" for k, s in enumerate(SOURCES, 1))

    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Faisabilité et risques · IKÉASTRE</title>
<meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a;--rouge:#c8102e}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;font-size:8.6px;line-height:1.32;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
@page{{size:A4 landscape;margin:6mm 8mm}}
.page{{background:#fff;max-width:1120px;margin:20px auto;padding:0 0 14px}}
@media print{{body{{background:#fff}}.page{{margin:0;max-width:none}}}}
.topbar{{height:22px;background:var(--noir);color:#fff;font-size:9px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}}
.topbar .ctr::before{{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--jaune);margin-right:6px}}
.nav{{display:flex;align-items:center;gap:16px;padding:5px 16px 0}}.nav img{{height:20px}}.crumbs{{font-size:10px;color:var(--gris)}}.crumbs b{{color:var(--noir)}}
.intro{{padding:2px 16px 6px}}.eyebrow{{color:var(--bleu);font-weight:700;font-size:10px}}
h1{{font-size:17px;font-weight:800;letter-spacing:-.3px;margin:0 0 2px}}.lead{{font-size:9.8px;color:var(--gris);max-width:900px}}
h2{{font-size:10.5px;font-weight:800;color:var(--bleu);margin:8px 0 3px}}
section{{padding:0 16px}}
.ref{{color:var(--bleu);font-weight:700;font-size:7.6px}}
.axes{{display:grid;grid-template-columns:1fr 1fr;gap:7px}}
.axe{{border:1px solid var(--filet);border-top:3px solid var(--bleu);padding:5px 8px 6px}}
.ah{{display:flex;justify-content:space-between;align-items:center;margin-bottom:3px}}.ah b{{font-size:10.5px;font-weight:800}}
.v{{font-weight:800;font-size:8.4px;padding:1px 7px;border-radius:20px}}.v.vert{{background:#d7ecd9}}.v.orange{{background:#fff3b0}}
.axe ul{{list-style:none}}.axe li{{padding:2px 0 2px 9px;position:relative}}.axe li::before{{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;background:var(--jaune);border-radius:50%}}
.two{{display:grid;grid-template-columns:1.25fr 1fr;gap:12px}}
table{{width:100%;border-collapse:collapse}}thead{{display:table-header-group}}tr{{break-inside:avoid}}
th{{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.4px}}
th.n{{text-align:center}}
td{{border-bottom:1px solid var(--filet);padding:2.5px 5px;vertical-align:top}}
td.f{{font-weight:600}}td.f b{{color:var(--bleu);font-weight:800}}td.f i{{display:block;font-style:normal;font-weight:400;color:var(--doux);font-size:8px}}
td.m{{text-align:right;white-space:nowrap;font-weight:700}}td.av{{color:var(--doux);font-weight:400;text-decoration:line-through}}
tr.tot td{{border-top:2px solid var(--noir);font-weight:800;font-size:9.4px}}tr.tot td.av{{text-decoration:line-through}}
td.n{{text-align:center;font-weight:800;font-size:10px;vertical-align:middle}}
td.tt{{text-align:center;font-weight:800;font-size:12px;vertical-align:middle;color:var(--bleu)}}
td.p{{font-weight:700;white-space:nowrap}}
td.c{{font-weight:800;font-size:9px}}td.c i{{display:block;font-style:normal;font-weight:400;font-size:8px;color:var(--gris)}}
td.crit{{font-size:10.5px}}td.resp{{font-weight:800;white-space:nowrap}}td.sig{{color:var(--gris)}}
.leg{{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:8.6px;color:var(--gris);margin:5px 0 0}}
.leg span i{{display:inline-block;width:9px;height:9px;vertical-align:-1px;margin-right:4px;border:1px solid #ccc}}
.note{{font-size:8.6px;color:var(--doux);margin-top:5px}}
.adjs{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.adj{{display:flex;gap:7px;border:1px solid var(--filet);padding:7px 8px}}
.adj .num{{flex:none;width:22px;height:22px;border-radius:50%;background:var(--jaune);font-weight:800;font-size:11px;display:flex;align-items:center;justify-content:center}}
.adj .hd{{display:flex;justify-content:space-between;align-items:baseline;margin-bottom:4px}}.adj .hd b{{font-size:10.5px;font-weight:800}}.adj .hd span{{color:var(--doux)}}
.oa{{display:grid;grid-template-columns:1fr 1fr;gap:5px;margin-bottom:4px}}.oa div{{background:#e8f0f8;padding:4px 6px;font-weight:600}}.oa .x{{background:#f4f4f4;color:var(--gris);text-decoration:line-through;text-decoration-color:#bbb}}
.oa i{{display:block;font-style:normal;font-weight:800;font-size:7.8px;color:var(--bleu);text-decoration:none}}.oa .x i{{color:var(--doux)}}
.adj p{{margin-top:3px}}.adj p b{{display:block;font-size:8px;color:var(--bleu)}}
.aps{{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:8px;margin-top:8px}}.ap{{border-left:3px solid var(--bleu);padding:3px 8px;background:#fafafa}}.ap b{{display:block;font-weight:800;color:var(--bleu)}}
.src p{{font-size:7.8px;color:var(--gris);margin-bottom:1px}}.src b{{color:var(--bleu)}}
.pb{{break-before:page}}
.big td{{font-size:9.8px;padding:4px 6px}}.big th{{font-size:9px;padding:4px 6px}}.big td.n{{font-size:11.5px}}.big td.tt{{font-size:14px}}.big td.c i,.big td.f i{{font-size:8.8px}}
.sign>div:first-child{{flex:none;width:300px}}
.sign{{margin:8px 16px 0;display:flex;justify-content:space-between;gap:12px;border-top:2px solid var(--noir);padding-top:6px;font-size:8.6px;break-inside:avoid}}
</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span><span>Cadrage stratégique &amp; roadmap · faisabilité et risques · 18/12/2026</span></div>
{entete_page("Faisabilité", "05 · Faisabilité · études 2027 et pilote 2028 dans les 3 IKEA Compact",
             "Le projet est faisable, à trois conditions.",
             "Un prototype de la pièce projetée en 2027, un accord sur les données signé avant toute mesure, et un périmètre allégé sur les deux postes les plus lourds (café coworking, soirées). "
             "Analyse par axe, puis ressources et budget après ajustement.")}
<section><div class="axes">{axes}</div>
<div class="two"><div><h2>Ressources et compétences nécessaires</h2><table>
<thead><tr><th style="width:21%">Rôle</th><th style="width:25%">Qui</th><th>Compétences</th><th style="width:17%;text-align:right">Coût HT</th></tr></thead>{ress}</table></div>
<div><h2>Budget avant et après les ajustements</h2><table>
<thead><tr><th style="width:24%">Poste</th><th>Ajustement</th><th style="width:22%;text-align:right">Avant</th><th style="width:22%;text-align:right">Après</th></tr></thead>{bud}</table>
<p class="note">Quantités = choix d'équipe ; montants et sources détaillés dans la note de cadrage. Non chiffrés : contenu projeté, reprises, kit, avantage étudiant, développements dans l'appli, modération.</p></div></div>
</section>

<div class="pb"></div>
{entete_page("Matrice de faisabilité", "Matrice de faisabilité · 8 fonctionnalités clés du backlog (dossier 16)",
             "Ce qui est simple à lancer, ce qu'il faut prouver, ce qu'on allège.",
             "Chaque critère est noté de <b>1</b> (difficile) à <b>3</b> (faisable facilement) ; total sur 15. Un 1 sur un critère impose une condition ou un ajustement avant de s'engager.")}
<section><table class="big">
<thead><tr><th style="width:19%">Fonctionnalité</th><th style="width:7%">Priorité</th>{''.join(f'<th class="n" style="width:6.4%">{c}</th>' for c in CRIT)}<th class="n" style="width:5%">Total /15</th><th>Ce qui fait baisser la note</th><th style="width:17%">Verdict · condition</th></tr></thead>
{''.join(mat)}
</table>
<div class="leg"><span><i style="background:{NOTE_BG[1]}"></i>1 · difficile</span><span><i style="background:{NOTE_BG[2]}"></i>2 · faisable avec effort</span><span><i style="background:{NOTE_BG[3]}"></i>3 · faisable facilement</span>
<span><b>Go</b> : lancé tel quel</span><span><b>Go sous condition</b> : lancé quand la condition est remplie</span><span><b>À tester</b> : prouvé en 2027 avant de s'engager</span><span><b>Ajusté</b> : gardé avec un périmètre réduit</span></div>
<p class="note">Notes = évaluation de l'équipe à partir de la matrice complète (dossier 20) et des sources de la note de cadrage, à valider à trois. Priorités MoSCoW du backlog. F03 et F04 sont évaluées ensemble : même besoin, venir et repartir sans voiture.</p>
</section>

<div class="pb"></div>
{entete_page("Registre des risques", "Registre des risques · 12 risques classés par criticité",
             "Chaque risque a une prévention, un repli et un responsable.",
             "Probabilité (P) et impact (I) de 1 (faible) à 3 (fort) ; criticité = P × I. Le signal d'alerte dit quand déclencher le repli.")}
<section><table class="big">
<thead><tr><th style="width:19%">Risque · catégorie</th><th class="n" style="width:3%">P</th><th class="n" style="width:3%">I</th><th class="n" style="width:4.5%">P × I</th><th style="width:22%">Prévention</th><th style="width:18%">Si ça arrive</th><th style="width:7%">Responsable</th><th>Signal d'alerte</th></tr></thead>
{''.join(reg)}
</table>
<div class="leg"><span><i style="background:#f4d6d6"></i>6 à 9 · élevée</span><span><i style="background:#fff3b0"></i>3 à 4 · moyenne</span><span><i style="background:#d7ecd9"></i>1 à 2 · faible</span></div>
<p class="note">R2, R3, R4, R7, R8, R9, R11 et R12 viennent de la note de cadrage ; R1, R5, R6 et R10 sont nés de l'analyse de faisabilité. Responsables = proposition alignée sur la répartition du backlog (dossier 17), à confirmer à trois.</p>
</section>

<div class="pb"></div>
{entete_page("Ajustements de périmètre", "Ajustements de périmètre · 3 ajustements justifiés",
             "On garde l'ambition, on allège ce qui coûte le plus pour prouver le moins.",
             "Le premier ajustement date du 14/12 ; les deux suivants découlent de la matrice de faisabilité : les deux fonctionnalités avec un budget noté 1 sur 3.")}
<section><div class="adjs">{adj}</div>
<h2>Périmètre après ajustement</h2><div class="aps" style="margin-top:2px">{apres}</div>
<h2>Sources</h2><div class="src">{src}</div>
</section>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital &amp; IA, Ynov</div>
<div style="text-align:right">Version du 18/12/2026 · à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : analyse, calculs et mise en page faits avec Claude à partir de la note de cadrage, du backlog et des matrices ; choix des ajustements par l'équipe.</div></div>
</div></body></html>"""


def chrome():
    if platform.system() == "Darwin":
        for app in ("Google Chrome", "Brave Browser"):
            p = Path(f"/Applications/{app}.app/Contents/MacOS/{app}")
            if p.exists():
                return str(p)
    return r"C:\Program Files\Google\Chrome\Application\chrome.exe"


if __name__ == "__main__":
    try:
        print("Excel :", excel().name)
    except PermissionError:
        print("Excel ouvert ailleurs : fermez-le puis relancez build.py")
    h = ICI / "faisabilite.html"
    h.write_text(page(), encoding="utf-8")
    out = ICI / f"{NOM}.pdf"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", h.as_uri()], check=True, capture_output=True)
    print("PDF :", out.name)
