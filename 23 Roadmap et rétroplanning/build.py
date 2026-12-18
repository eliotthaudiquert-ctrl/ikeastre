"""Roadmap et rétroplanning (cours Cadrage stratégique & roadmap, partie 07 du dossier final ; séance 07 le 18/01/2027).

Consigne : initiatives priorisées en phases ; jalons et livrables distingués ; échéances, dépendances, responsabilités ;
indicateurs de suivi ou de réussite reliés aux objectifs ; rétroplanning lisible (type Gantt) construit à partir d'une
date cible ; organisation projet : méthode de gestion de projet, matrice RACI, fiches des profils.
Choix d'Eliott (18/12/2026) : méthode hybride ; date cible = bilan du pilote, 15/12/2028 ; pilote de juin à novembre
2028 ; chef de projet recruté pour 2028 (en 2027, la direction marketing IKEA pilote les études) ; RACI et fiches =
rôles du projet (pas les membres de l'équipe IKÉASTRE).
Durées et dates = choix d'équipe (planification), pas des faits sourcés.
Usage : python build.py  →  « Roadmap et rétroplanning IKEA.xlsx » + roadmap.html + « Roadmap et rétroplanning IKEA.pdf »
"""
import html
import platform
import subprocess
from datetime import date
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Roadmap et rétroplanning IKEA"
DEBUT, FIN = date(2027, 1, 1), date(2028, 12, 31)
CIBLE = date(2028, 12, 15)

# ---------------------------------------------------------------- Roadmap en phases
PHASES = [
    ("2027", "Études et preuve de faisabilité", "Pilotée par la direction marketing IKEA",
     ["Accord sur les données (F12)", "Prototype de la pièce projetée (F01)", "Entretiens, groupes tests sur l'humour, questionnaire accès ou prix",
      "Mesure de départ des 4 KPI", "Plan d'implantation à Angers, accords des centres commerciaux", "Recrutement du chef de projet"],
     [("J1", "31/03/2027", "Accord sur les données signé", "L1", "Accord de partage + registre des traitements"),
      ("J2", "30/06/2027", "Prototype validé", "L2", "Prototype sur un sol + compte rendu de test"),
      ("J3", "15/12/2027", "Situation de départ mesurée", "L3", "Rapport d'études 2027")]),
    ("Janv. à mai 2028", "Préparation du pilote", "Chef de projet, en sprints de 2 semaines",
     ["Must d'abord : prix livré (F02), consentements (F12), code de campagne (F10), questionnaire (F11), page « venir sans voiture » (F03)",
      "Puis Should : réservation du coworking (F08), reprise en caisse (F05), vidéo du moment (F13)",
      "Installation des 3 sols, café coworking à Angers, formation des caisses", "Contrats des micro-influenceurs, équipe de repost désignée"],
     [("J4", "15/05/2028", "Go pilote", "L4", "Dispositif prêt : appli recettée, sols posés, café ouvert, équipes formées")]),
    ("Juin à nov. 2028", "Pilote de 6 mois dans les 3 Compact", "Chef de projet, sprints d'amélioration",
     ["Toutes les mises en place, café coworking à Angers", "Campagne : lancement en juin, relance à la rentrée",
      "DJ sets et ateliers en juin et en septembre (6 + 6)", "Tableau de bord mensuel des KPI"],
     [("J5", "31/08/2028", "Revue de mi-parcours", "L5", "Tableau de bord à mi-parcours"),
      ("J6", "15/12/2028", "Date cible : bilan remis au commanditaire", "L6", "Bilan chiffré par action")]),
    ("2029 à 2031", "Généraliser, puis ouvrir", "Direction marketing IKEA",
     ["2029-2030 : généraliser ce qui a marché dans les Compact existants", "Coworking à Limoges et au Mans si le bilan le justifie",
      "2030-2031 : nouveaux Compact en villes étudiantes, un atelier d'ouverture chacun"],
     [("J7", "2030", "Décision « go » du projet 2030", "L7", "Plan d'ouverture"),
      ("J8", "31/12/2031", "Cibles des 4 objectifs atteintes", "L8", "Bilan final")]),
]

# ---------------------------------------------------------------- Rétroplanning (Gantt)
# (id, libellé, segments [(début, fin)], type 't' tâche / 'j' jalon, responsable (A), dépend de)
D = date
GANTT = [
    ("PHASE", "2027 · Études et preuve de faisabilité"),
    ("T1", "Négocier l'accord de partage des données (F12)", [(D(2027, 1, 4), D(2027, 3, 31))], "t", "Direction marketing", "—"),
    ("J1", "Accord sur les données signé", [(D(2027, 3, 31), None)], "j", "Direction marketing", "T1"),
    ("T2", "Consulter les prestataires de sols interactifs", [(D(2027, 1, 4), D(2027, 2, 28))], "t", "Direction marketing", "—"),
    ("T3", "Construire le prototype de projection (1 sol)", [(D(2027, 3, 1), D(2027, 6, 30))], "t", "Prestataire des sols", "T2"),
    ("J2", "Prototype validé", [(D(2027, 6, 30), None)], "j", "Direction marketing", "T3"),
    ("T4", "Entretiens avec 12 jeunes de 18 à 25 ans", [(D(2027, 4, 1), D(2027, 5, 31))], "t", "Institut d'études", "—"),
    ("T5", "Deux groupes tests sur l'humour", [(D(2027, 6, 1), D(2027, 6, 30))], "t", "Institut d'études", "T4"),
    ("T6", "Mesurer la situation de départ des 4 KPI", [(D(2027, 4, 1), D(2027, 11, 30))], "t", "Direction marketing", "J1"),
    ("T7", "Questionnaire accès ou prix (rentrée)", [(D(2027, 9, 1), D(2027, 10, 31))], "t", "Institut d'études", "T4"),
    ("T8", "Tester le prototype avec des jeunes", [(D(2027, 9, 1), D(2027, 10, 31))], "t", "Institut d'études", "J2"),
    ("T9", "Plan d'implantation à Angers, accords des centres", [(D(2027, 9, 1), D(2027, 11, 30))], "t", "Directions des magasins", "J2"),
    ("T10", "Recruter le chef de projet", [(D(2027, 10, 1), D(2027, 12, 31))], "t", "Direction marketing", "—"),
    ("T11", "Rapport d'études 2027", [(D(2027, 11, 15), D(2027, 12, 15))], "t", "Institut d'études", "T5 à T8"),
    ("J3", "Situation de départ mesurée", [(D(2027, 12, 15), None)], "j", "Direction marketing", "T6, T11"),
    ("PHASE", "Janvier à mai 2028 · Préparation du pilote"),
    ("T12", "Développer dans l'appli (6 sprints : Must puis Should)", [(D(2028, 1, 10), D(2028, 3, 31))], "t", "Chef de projet", "J3"),
    ("T13", "Recette et tests d'accessibilité (RGAA)", [(D(2028, 4, 1), D(2028, 4, 30))], "t", "Équipe digitale IKEA", "T12"),
    ("T14", "Installer les 3 sols interactifs", [(D(2028, 4, 1), D(2028, 4, 30))], "t", "Prestataire des sols", "J3"),
    ("T15", "Aménager le café coworking d'Angers, recruter le barista", [(D(2028, 3, 1), D(2028, 5, 15))], "t", "Magasin d'Angers", "T9"),
    ("T16", "Désigner l'équipe de modération et de repost", [(D(2028, 2, 1), D(2028, 2, 29))], "t", "Direction marketing", "—"),
    ("T17", "Contrats des micro-influenceurs, contenus de lancement", [(D(2028, 3, 1), D(2028, 5, 15))], "t", "Chef de projet", "T5"),
    ("T18", "Former les équipes de caisse (reprise, code)", [(D(2028, 5, 2), D(2028, 5, 15))], "t", "Directions des magasins", "T13"),
    ("J4", "Go pilote", [(D(2028, 5, 15), None)], "j", "Direction marketing", "T13 à T18"),
    ("PHASE", "Juin à novembre 2028 · Pilote de 6 mois"),
    ("T19", "Pilote dans les 3 Compact (sprints d'amélioration)", [(D(2028, 6, 1), D(2028, 11, 30))], "t", "Chef de projet", "J4"),
    ("T20", "Campagne : lancement, puis relance à la rentrée", [(D(2028, 6, 1), D(2028, 6, 30)), (D(2028, 9, 1), D(2028, 9, 30))], "t", "Chef de projet", "J4"),
    ("T21", "DJ sets et ateliers (6 + 6 séances)", [(D(2028, 6, 1), D(2028, 6, 30)), (D(2028, 9, 1), D(2028, 9, 30))], "t", "Chef de projet", "J4"),
    ("T22", "Tableau de bord mensuel des KPI", [(D(2028, 6, 1), D(2028, 11, 30))], "t", "Chef de projet", "J1"),
    ("J5", "Revue de mi-parcours", [(D(2028, 8, 31), None)], "j", "Direction marketing", "T22"),
    ("T23", "Rédiger le bilan chiffré par action", [(D(2028, 12, 1), D(2028, 12, 14))], "t", "Chef de projet", "T19"),
    ("J6", "DATE CIBLE · bilan remis au commanditaire", [(CIBLE, None)], "j", "Direction marketing", "T23"),
]

# Remontée depuis la date cible (lecture du rétroplanning)
REMONTEE = [
    ("15/12/2028", "Bilan remis (date cible)"), ("01/12", "2 semaines de rédaction"), ("01/06", "6 mois de pilote"),
    ("15/05", "Go pilote"), ("01/04", "6 semaines : recette, installation, formation"), ("10/01/2028", "3 mois de développement"),
    ("15/12/2027", "Rapport d'études et départ mesuré"), ("30/06/2027", "Prototype validé"), ("31/03/2027", "Accord sur les données"),
]

# ---------------------------------------------------------------- Indicateurs
INDIC = [
    ("O1 Business", "Nouveaux clients 18-25 ans par Compact et par an", "Comptes IKEA, trimestriel", "J3 : départ mesuré", "J6 : évolution chiffrée", "×2 au 31/12/2031"),
    ("O2 Marketing", "Part des nouveaux clients 18-25 ans venus par un code de campagne", "Caisse, mensuel", "0 (campagne inexistante)", "J5, J6 : part mesurée", "25 %"),
    ("O3 Expérience", "Part des 18-25 ans qui notent 4 ou 5 sur 5", "Questionnaire dans l'appli, mensuel", "J3 : départ mesuré", "J5, J6 : part mesurée", "85 %"),
    ("O4 Notoriété", "Part des contenus sur les Compact publiés par d'autres qu'IKEA", "Écoute sociale, mensuel", "J3 : départ mesuré", "J5, J6 : part mesurée", "2 sur 3"),
]
SUIVI = [
    ("Jalons tenus", "Date prévue / date réelle de J1 à J6", "Chaque comité de pilotage"),
    ("Budget consommé", "Dépenses / fourchette de 292 552 à 322 552 € HT", "Mensuel"),
    ("Usage de la projection (F01)", "Part des acheteurs 18-25 ans qui l'ont utilisée", "Mensuel pendant le pilote"),
    ("Coworking (F08)", "Ventes des meubles d'exposition du coworking d'Angers", "Mensuel pendant le pilote"),
    ("Soirées et ateliers (F09)", "Part des 18-25 ans parmi les inscrits", "Après chaque séance"),
    ("Reprise (F05)", "Écart entre montant repris et prix de revente", "Mensuel pendant le pilote"),
]

# ---------------------------------------------------------------- Méthode
METHODE = [
    ("Pourquoi hybride", "Les dates sont fixes (rentrée universitaire, bilan avant la décision 2030), mais les fonctionnalités doivent pouvoir changer après chaque test. "
                         "On fixe les jalons, et on avance par petites livraisons entre deux jalons."),
    ("Cadre par jalons", "4 phases, 8 jalons. À chaque jalon, un comité de pilotage (commanditaire, chef de projet, DPO si les données sont concernées) décide : on continue, on ajuste ou on arrête."),
    ("Sprints de 2 semaines", "De janvier à mai 2028 pour les développements dans l'appli, puis pendant le pilote pour les améliorations. Le backlog MoSCoW (dossier 16) fixe l'ordre : Must d'abord. "
                              "Revue à la fin de chaque sprint avec les magasins, rétrospective pour l'équipe."),
    ("Suivi", "Un tableau Kanban partagé (à faire, en cours, fait) ; un point mensuel sur les KPI pendant le pilote ; le registre des risques revu à chaque jalon (dossier 21)."),
]

# Critères de passage aux jalons (comité de pilotage) : si non tenu → repli
PASSAGE = [
    ("J1 · 31/03/2027", "Accord de partage des données signé, registre des traitements validé par le DPO", "Mesurer avec les seules données des caisses ; bilan moins précis (R3)"),
    ("J2 · 30/06/2027", "Le prototype projette une pièce scannée à l'échelle sur un sol", "Plan de pièce saisi à la main ; on teste la version simple (R1)"),
    ("J3 · 15/12/2027", "Départ des 4 KPI mesuré, entretiens et tests sur l'humour faits, chef de projet recruté", "Décaler le pilote de 3 mois (septembre 2028 à février 2029) ; bilan repoussé à mars 2029"),
    ("J4 · 15/05/2028", "Must livrés et recettés (RGAA), 3 sols posés, café d'Angers prêt, caisses formées", "Lancer sans les Should ; on les ajoute pendant le pilote"),
    ("J5 · 31/08/2028", "Tableau de bord à jour, pas de dérive du budget", "Couper ce qui ne sert pas avant la rentrée"),
    ("J6 · 15/12/2028", "Bilan chiffré par action, comparé au départ", "—"),
]

# ---------------------------------------------------------------- RACI
ROLES = ["Direction marketing", "Chef de projet", "Équipe digitale", "DPO", "Magasins", "Institut d'études", "Prestataire sols", "Prestataires événements", "Créateurs"]
RACI = [
    ("Accord sur les données (F12)", "A", "", "C", "R", "I", "", "", "", ""),
    ("Études 2027 et mesure de départ", "A", "", "C", "C", "C", "R", "", "", ""),
    ("Prototype de la pièce projetée", "A", "", "C", "C", "I", "C", "R", "", ""),
    ("Recrutement du chef de projet", "R/A", "", "", "", "", "", "", "", ""),
    ("Développements dans l'appli", "I", "A", "R", "C", "C", "", "", "", ""),
    ("Installation des 3 sols", "I", "A", "C", "", "C", "", "R", "", ""),
    ("Café coworking à Angers", "I", "C", "C", "", "R/A", "", "", "", ""),
    ("Formation des caisses", "", "C", "I", "", "R/A", "", "", "", ""),
    ("Campagne et micro-influenceurs", "C", "A", "", "I", "I", "", "", "", "R"),
    ("DJ sets et ateliers", "I", "A", "", "", "C", "", "", "R", ""),
    ("Modération et repost (F14)", "R", "A", "", "C", "", "", "", "", "I"),
    ("Tableau de bord des KPI", "I", "R/A", "C", "C", "C", "", "", "", ""),
    ("Bilan du pilote (date cible)", "A", "R", "C", "", "C", "C", "", "", ""),
    ("Décision « go » 2030", "R/A", "C", "", "", "C", "", "", "", ""),
]

# ---------------------------------------------------------------- Fiches des profils
FICHES = [
    ("Direction marketing IKEA France", "Commanditaire (rôle simulé, aucun contact réel)", "Tout le projet ; pilote les études en 2027",
     "Porte l'ambition, arbitre le périmètre, décide à chaque jalon.", "Stratégie de marque, arbitrage budgétaire, connaissance des magasins.",
     "Décide et valide les jalons", "Interne IKEA"),
    ("Chef de projet", "CDI cadre, recruté pour 2028", "Janvier à décembre 2028",
     "Organise la préparation et le pilote, tient le budget, anime les sprints, rédige le bilan.", "Gestion de projet hybride, pilotage par indicateurs, coordination de prestataires, RGPD de base.",
     "Réalise ; responsable de la plupart des livrables 2028", "76 257 € (coût employeur, 1 an)"),
    ("Équipe digitale IKEA", "Interne IKEA", "2027 (données) et 2028 (développements)",
     "Développe dans l'appli existante : prix livré, consentements, code, questionnaire, réservation.", "Développement mobile, UX, accessibilité (RGAA), données.",
     "Réalise les développements, recette", "À estimer avec IKEA"),
    ("DPO et juridique IKEA", "Interne IKEA", "Dès janvier 2027, puis à chaque jalon",
     "Vérifie les données (scan, âge, code), le droit à l'image, les contrats d'influence.", "RGPD, droit à l'image, droit de la consommation.",
     "Valide tout ce qui touche aux données et aux droits", "Interne IKEA"),
    ("Directions des 3 Compact", "Interne IKEA (avec le barista d'Angers)", "Fin 2027 et pilote 2028",
     "Préparent l'implantation, forment les caisses, accueillent les soirées, ouvrent le café d'Angers.", "Gestion de magasin, organisation des équipes, sécurité du public.",
     "Réalisent en magasin", "Barista : 14 414 € (1 CDD de 6 mois)"),
    ("Institut d'études", "Prestataire", "Avril à décembre 2027",
     "Mène les entretiens, les groupes tests, le questionnaire et le test du prototype ; rédige le rapport.", "Études qualitatives et quantitatives auprès des 18-25 ans.",
     "Réalise les études", "35 700 €"),
    ("Prestataire des sols interactifs", "Prestataire", "2027 (prototype) et avril 2028 (pose)",
     "Construit le prototype, relie le scan Kreativ au sol, pose et maintient les 3 sols.", "Projection interactive, intégration avec l'appli IKEA.",
     "Réalise", "40 011 € (3 sols, licence, pose)"),
    ("Prestataires d'événements", "DJ et animateurs d'ateliers", "Juin et septembre 2028",
     "Animent 6 DJ sets et 6 ateliers de personnalisation.", "Animation, sonorisation dans les règles (102 dB(A)).",
     "Réalisent", "21 170 € (Sacem comprise)"),
    ("Créateurs (micro-influenceurs)", "15 créateurs locaux", "Juin et septembre 2028",
     "Lancent la boucle de viralité en montrant les moments du Compact.", "Création de contenus courts, audience locale de 18-25 ans.",
     "Réalisent la campagne de lancement", "85 000 € avec l'achat d'espace"),
]


# ================================================================ calculs
def pos(d):
    return (d - DEBUT).days / (FIN - DEBUT).days * 100


def fr(d):
    return d.strftime("%d/%m/%Y")


MOIS = ["J", "F", "M", "A", "M", "J", "J", "A", "S", "O", "N", "D"]


# ================================================================ Excel
def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    BLEU, JAUNE = "0058A3", "FFDA1A"
    base, gras = Font(name="Noto Sans", size=10), Font(name="Noto Sans", size=10, bold=True)
    wrap, centre = Alignment(wrap_text=True, vertical="top"), Alignment(horizontal="center", vertical="center")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))

    def entete(ws, r, cols, c0=1):
        for i, (t, w) in enumerate(cols, c0):
            c = ws.cell(r, i, t)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
            c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
            if w:
                ws.column_dimensions[get_column_letter(i)].width = w

    def ligne(ws, r, vals):
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font, c.alignment, c.border = base, wrap, filet
        return r + 1

    wb = Workbook()
    ws = wb.active
    ws.title = "Rétroplanning"
    ws["A1"] = f"Rétroplanning · date cible {fr(CIBLE)} (bilan du pilote)"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    mois = [(y, m) for y in (2027, 2028) for m in range(1, 13)]
    entete(ws, 3, [("ID", 6), ("Tâche ou jalon", 48), ("Début", 11), ("Fin", 11), ("Responsable", 22), ("Dépend de", 12)])
    entete(ws, 3, [(f"{MOIS[m - 1]}{str(y)[2:]}", 4.2) for y, m in mois], 7)
    r = 4
    for row in GANTT:
        if row[0] == "PHASE":
            c = ws.cell(r, 1, row[1])
            c.font = Font(name="Noto Sans", size=10, bold=True, color=BLEU)
            r += 1
            continue
        tid, lib, segs, typ, resp, dep = row
        deb, fin = segs[0][0], segs[-1][1] or segs[0][0]
        r = ligne(ws, r, [tid, lib, fr(deb), fr(fin), resp, dep])
        if typ == "j":
            ws.cell(r - 1, 2).font = gras
        for k, (y, m) in enumerate(mois):
            d0, d1 = date(y, m, 1), date(y + (m == 12), m % 12 + 1, 1)
            for a, b in segs:
                b = b or a
                if a < d1 and b >= d0:
                    c = ws.cell(r - 1, 7 + k, "◆" if typ == "j" else None)
                    c.fill = PatternFill("solid", fgColor=JAUNE if typ == "j" else BLEU)
                    c.alignment = centre
    ws.freeze_panes = "G4"

    p = wb.create_sheet("Roadmap")
    entete(p, 1, [("Période", 16), ("Phase", 32), ("Pilotage", 30), ("Initiatives priorisées", 90), ("Jalons", 50), ("Livrables", 60)])
    r = 2
    for per, nom, pil, inits, jal in PHASES:
        r = ligne(p, r, [per, nom, pil, "\n".join(inits), "\n".join(f"{j} · {d} · {t}" for j, d, t, _, _ in jal),
                         "\n".join(f"{l} · {lt}" for _, _, _, l, lt in jal)])
    i = wb.create_sheet("Indicateurs")
    entete(i, 1, [("Objectif", 16), ("KPI", 50), ("Source, fréquence", 30), ("Départ", 24), ("Suivi aux jalons", 24), ("Cible", 18)])
    r = 2
    for row in INDIC:
        r = ligne(i, r, list(row))
    r += 1
    entete(i, r, [("Suivi du projet", 16), ("Indicateur", 50), ("Fréquence", 30)])
    r += 1
    for row in SUIVI:
        r = ligne(i, r, list(row))
    x = wb.create_sheet("RACI")
    entete(x, 1, [("Activité", 34)] + [(rl, 14) for rl in ROLES])
    r = 2
    for row in RACI:
        r = ligne(x, r, list(row))
        for k in range(2, len(ROLES) + 2):
            x.cell(r - 1, k).alignment = centre
            if "A" in (x.cell(r - 1, k).value or ""):
                x.cell(r - 1, k).font = gras
    x.cell(r + 1, 1, "R = réalise · A = décide et répond du résultat (un seul par activité) · C = consulté · I = informé").font = base
    f = wb.create_sheet("Fiches des profils")
    entete(f, 1, [("Rôle", 28), ("Statut", 30), ("Quand", 28), ("Mission", 60), ("Compétences", 50), ("Décide, réalise, valide", 32), ("Coût HT", 26)])
    r = 2
    for row in FICHES:
        r = ligne(f, r, list(row))
    c = wb.create_sheet("Critères aux jalons")
    entete(c, 1, [("Jalon", 18), ("Pour passer", 80), ("Sinon, repli", 70)])
    r = 2
    for row in PASSAGE:
        r = ligne(c, r, list(row))
    m = wb.create_sheet("Méthode")
    for k, (t, d) in enumerate(METHODE, 1):
        m.cell(k, 1, t).font = gras
        m.cell(k, 2, d).font = base
        m.cell(k, 2).alignment = wrap
    m.column_dimensions["A"].width, m.column_dimensions["B"].width = 24, 140
    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


# ================================================================ HTML
def e(s):
    return html.escape(s, quote=False)


def nav(crumb, eyebrow, titre, lead):
    return f"""<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>{crumb}</b></span></div>
<div class="intro"><div class="eyebrow">{eyebrow}</div><h1>{titre}</h1><p class="lead">{lead}</p></div>"""


def page():
    # Roadmap
    ph = "".join(
        f'<div class="ph"><div class="phh"><span>{e(per)}</span><b>{e(nom)}</b><i>{e(pil)}</i></div><ul>'
        + "".join(f"<li>{e(x)}</li>" for x in inits) + '</ul><div class="jl">'
        + "".join(f'<div class="j"><span class="dia">◆</span><b>{j}</b> {e(t)} <em>{d}</em></div><div class="l"><span class="sq">■</span><b>{l}</b> {e(lt)}</div>'
                  for j, d, t, l, lt in jal) + "</div></div>"
        for per, nom, pil, inits, jal in PHASES)

    # Gantt
    mois = "".join(f'<div class="mo" style="left:{pos(date(y, m, 1))}%;width:{pos(date(y + (m == 12), m % 12 + 1, 1)) - pos(date(y, m, 1))}%">{MOIS[m - 1]}</div>'
                   for y in (2027, 2028) for m in range(1, 13))
    lignes = "".join(f'<i style="left:{pos(date(y, m, 1))}%"></i>' for y in (2027, 2028) for m in range(1, 13) if (y, m) != (2027, 1))
    rows = []
    for row in GANTT:
        if row[0] == "PHASE":
            rows.append(f'<tr class="phase"><td colspan="5">{e(row[1])}</td></tr>')
            continue
        tid, lib, segs, typ, resp, dep = row
        deb, fin = segs[0][0], segs[-1][1] or segs[0][0]
        if typ == "j":
            g = f'<span class="gj{" cible" if deb == CIBLE else ""}" style="left:{pos(deb)}%"></span>'
            per = fr(deb)
        else:
            g = "".join(f'<span class="gb" style="left:{pos(a)}%;width:{max(pos(b) - pos(a), .6)}%"></span>' for a, b in segs)
            per = f"{deb.strftime('%d/%m/%y')} → {fin.strftime('%d/%m/%y')}"
        rows.append(f'<tr class="{typ}"><td class="id">{tid}</td><td class="lib">{e(lib)}<i>{per}</i></td><td class="rs">{e(resp)}</td><td class="dp">{e(dep)}</td>'
                    f'<td class="bar"><div class="grid">{lignes}</div>{g}</td></tr>')
    remontee = " ← ".join(f"<span><b>{e(d)}</b> {e(t)}</span>" for d, t in REMONTEE)

    ind = "".join(f'<tr><td class="f">{e(o)}</td><td>{e(k)}</td><td>{e(s)}</td><td>{e(dep)}</td><td>{e(sv)}</td><td class="cb">{e(c)}</td></tr>' for o, k, s, dep, sv, c in INDIC)
    sui = "".join(f'<tr><td class="f">{e(a)}</td><td>{e(b)}</td><td>{e(c)}</td></tr>' for a, b, c in SUIVI)
    passage = "".join(f'<tr><td class="f">{e(j)}</td><td>{e(c)}</td><td>{e(r)}</td></tr>' for j, c, r in PASSAGE)
    meth = "".join(f'<div class="me"><b>{e(t)}</b><p>{e(d)}</p></div>' for t, d in METHODE)

    def rc(v):
        cls = "a" if "A" in v else "r" if v == "R" else "c" if v == "C" else "i" if v == "I" else ""
        return f'<td class="rx {cls}">{v}</td>'
    raci = "".join(f'<tr><td class="f">{e(row[0])}</td>' + "".join(rc(v) for v in row[1:]) + "</tr>" for row in RACI)
    fiches = "".join(
        f'<div class="fi"><div class="fh"><b>{e(r)}</b><span>{e(st)}</span></div>'
        f'<p><i>Mission</i>{e(mi)}</p><p><i>Compétences</i>{e(co)}</p>'
        f'<div class="fb"><span><i>Quand</i>{e(q)}</span><span><i>Rôle</i>{e(d)}</span><span><i>Coût</i>{e(c)}</span></div></div>'
        for r, st, q, mi, co, d, c in FICHES)

    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Roadmap et rétroplanning · IKÉASTRE</title>
<meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a;--rouge:#c8102e}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;font-size:8.6px;line-height:1.3;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
@page{{size:A4 landscape;margin:6mm 8mm}}
.page{{background:#fff;max-width:1120px;margin:20px auto;padding:0 0 14px}}
@media print{{body{{background:#fff}}.page{{margin:0;max-width:none}}}}
.topbar{{height:22px;background:var(--noir);color:#fff;font-size:9px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}}
.topbar .ctr::before{{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--jaune);margin-right:6px}}
.nav{{display:flex;align-items:center;gap:16px;padding:5px 16px 0}}.nav img{{height:20px}}.crumbs{{font-size:10px;color:var(--gris)}}.crumbs b{{color:var(--noir)}}
.intro{{padding:2px 16px 6px}}.eyebrow{{color:var(--bleu);font-weight:700;font-size:10px}}
h1{{font-size:17px;font-weight:800;letter-spacing:-.3px;margin:0 0 2px}}.lead{{font-size:9.8px;color:var(--gris);max-width:1000px}}
h2{{font-size:10.5px;font-weight:800;color:var(--bleu);margin:8px 0 3px}}
section{{padding:0 16px}}
.phs{{display:grid;grid-template-columns:repeat(4,1fr);gap:0;border-top:4px solid var(--bleu)}}
.ph{{padding:6px 8px 8px;border-right:1px solid var(--filet);position:relative}}.ph:last-child{{border-right:0}}
.ph::before{{content:"";position:absolute;top:-8px;left:8px;width:12px;height:12px;border-radius:50%;background:var(--jaune);border:2px solid var(--noir)}}
.phh span{{display:block;color:var(--bleu);font-weight:800;font-size:12px;margin-top:4px}}.phh b{{display:block;font-size:11px;font-weight:800}}.phh i{{display:block;font-style:normal;color:var(--doux);margin-bottom:4px}}
.ph ul{{list-style:none;margin-bottom:6px}}.ph li{{padding:1.5px 0 1.5px 9px;position:relative}}.ph li::before{{content:"";position:absolute;left:0;top:5px;width:4px;height:4px;background:var(--bleu);border-radius:50%}}
.jl .j{{margin-top:4px;font-weight:600}}.jl .j em{{font-style:normal;color:var(--doux);font-weight:400}}.jl .l{{padding-left:12px;color:var(--gris)}}
.dia{{color:var(--bleu);margin-right:3px}}.sq{{color:var(--jaune);margin-right:3px;-webkit-text-stroke:.4px #111}}
.leg2{{display:flex;gap:18px;margin:8px 0 0;font-size:9px}}.leg2 b{{font-weight:800}}
table{{width:100%;border-collapse:collapse}}thead{{display:table-header-group}}tr{{break-inside:avoid}}
th{{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.4px}}
td{{border-bottom:1px solid var(--filet);padding:2.4px 5px;vertical-align:top}}td.f{{font-weight:700}}td.cb{{font-weight:800;color:var(--bleu)}}
.gt td{{padding:1.4px 4px;vertical-align:middle;font-size:8.2px}}.gt td.id{{font-weight:800;color:var(--bleu);width:3.2%}}.gt td.lib{{width:27%}}.gt td.lib i{{font-style:normal;color:var(--doux);margin-left:5px;font-size:7.6px}}
.gt td.rs{{width:11%;color:var(--gris)}}.gt td.dp{{width:5.5%;color:var(--doux)}}
.gt tr.j td.lib{{font-weight:800}}.gt tr.phase td{{background:#f5f5f5;color:var(--bleu);font-weight:800;font-size:8.8px;border-bottom:2px solid var(--bleu);padding:2.4px 4px}}
td.bar{{position:relative;padding:0!important;height:15px}}
.grid{{position:absolute;inset:0}}.grid i{{position:absolute;top:0;bottom:0;border-left:1px solid #ececec}}
.gb{{position:absolute;top:4px;height:8px;background:var(--bleu);border-radius:2px}}
.gj{{position:absolute;top:3px;width:9px;height:9px;background:var(--jaune);border:1.5px solid var(--noir);transform:translateX(-50%) rotate(45deg)}}
.gj.cible{{background:var(--rouge);border-color:var(--rouge)}}
.mhead{{position:relative;height:28px}}.yr{{position:absolute;top:0;height:13px;font-weight:800;color:#fff;background:var(--noir);text-align:center;font-size:8.6px}}
.mo{{position:absolute;top:14px;height:13px;text-align:center;font-size:7.6px;color:#fff;background:var(--bleu);border-left:1px solid #fff}}
.cibleline{{position:absolute;top:0;bottom:0;width:0;border-left:1.5px dashed var(--rouge)}}
.rem{{font-size:8.4px;color:var(--gris);margin-top:5px;line-height:1.6}}.rem b{{color:var(--noir)}}
.two{{display:grid;grid-template-columns:1.15fr 1fr;gap:14px}}
.me{{border-left:3px solid var(--bleu);padding:3px 8px;margin-bottom:5px;background:#fafafa}}.me b{{display:block;font-weight:800;color:var(--bleu)}}
.raci td.rx{{text-align:center;font-weight:700;font-size:9px;vertical-align:middle}}.raci td.a{{background:var(--jaune)}}.raci td.r{{background:#d6e6f5}}.raci td.c{{background:#f2f2f2;color:var(--gris)}}.raci td.i{{color:var(--doux)}}
.raci th.ro{{text-align:center;font-size:7.8px}}
.fis{{display:grid;grid-template-columns:repeat(3,1fr);gap:6px}}
.fi{{border:1px solid var(--filet);border-top:3px solid var(--bleu);padding:5px 7px}}
.fh b{{display:block;font-size:10px;font-weight:800}}.fh span{{color:var(--doux)}}
.fi p{{margin-top:3px}}.fi p i,.fb i{{display:block;font-style:normal;font-weight:800;font-size:7.6px;color:var(--bleu);text-transform:uppercase;letter-spacing:.3px}}
.fb{{display:grid;grid-template-columns:1fr 1fr 1fr;gap:5px;margin-top:4px;padding-top:4px;border-top:1px solid var(--filet)}}
.note{{font-size:8.4px;color:var(--doux);margin-top:5px}}
.pb{{break-before:page}}
.sign{{margin:8px 16px 0;display:flex;justify-content:space-between;gap:12px;border-top:2px solid var(--noir);padding-top:6px;font-size:8.6px;break-inside:avoid}}
.sign>div:first-child{{flex:none;width:300px}}
</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span><span>Cadrage stratégique &amp; roadmap · partie 07 · version du 18/12/2026</span></div>
{nav("Roadmap", "07 · Roadmap · de 2027 à 2031",
     "On prouve dans les 3 Compact, puis on ouvre.",
     "Quatre phases, des initiatives rangées par priorité (Must d'abord), et pour chaque phase ses jalons et ses livrables. "
     "<b>Jalon</b> ◆ : un moment de décision ou de vérification, sans durée. <b>Livrable</b> ■ : ce qui est produit et remis.")}
<section><div class="phs">{ph}</div>
<div class="leg2"><span><span class="dia">◆</span><b>Jalon</b> : on décide ou on vérifie à une date</span><span><span class="sq">■</span><b>Livrable</b> : un document ou un dispositif remis</span><span>Dates et durées = choix d'équipe, à confirmer avec IKEA.</span></div>
<h2>Indicateurs de réussite, reliés aux objectifs</h2>
<table><thead><tr><th style="width:11%">Objectif</th><th>KPI</th><th style="width:17%">Source, fréquence</th><th style="width:15%">Départ</th><th style="width:15%">Suivi aux jalons</th><th style="width:11%">Cible 31/12/2031</th></tr></thead>{ind}</table>
<h2>Indicateurs de suivi du projet</h2>
<table><thead><tr><th style="width:22%">Suivi</th><th>Indicateur</th><th style="width:24%">Fréquence</th></tr></thead>{sui}</table>
</section>

<div class="pb"></div>
{nav("Rétroplanning", f"Rétroplanning · construit à rebours depuis la date cible du {fr(CIBLE)}",
     "Le bilan du pilote fixe tout le reste.",
     "On part du bilan remis au commanditaire et on remonte chaque étape au plus tard. Le chemin critique passe par l'accord sur les données (J1) : sans lui, aucune mesure de départ, donc pas de bilan chiffré.")}
<section><table class="gt">
<thead><tr><th>ID</th><th>Tâche ou jalon · dates</th><th>Responsable (A)</th><th>Dépend de</th><th style="padding:0"><div class="mhead">
<div class="yr" style="left:0;width:{pos(date(2028, 1, 1))}%">2027</div><div class="yr" style="left:{pos(date(2028, 1, 1))}%;width:{100 - pos(date(2028, 1, 1))}%;border-left:1px solid #fff">2028</div>{mois}</div></th></tr></thead>
{''.join(rows)}
</table>
<p class="rem"><b>Lecture à rebours :</b> {remontee}</p>
<p class="note">◆ jaune : jalon · ◆ rouge : date cible · barre bleue : tâche. Après la date cible : 2029-2030 généraliser, décision « go » en 2030, ouvertures 2030-2031, cibles au 31/12/2031.</p>
</section>

<div class="pb"></div>
{nav("Organisation du projet", "Organisation · méthode hybride et matrice RACI",
     "Des jalons fixes, des sprints entre les jalons.",
     "La méthode, puis qui fait quoi : <b>R</b> réalise, <b>A</b> décide et répond du résultat (un seul par activité), <b>C</b> est consulté, <b>I</b> est informé. Les rôles sont ceux du projet chez IKEA.")}
<section><div class="two"><div><h2>Méthode de gestion de projet</h2>{meth}
<h2>Ce qu'on vérifie à chaque jalon</h2><table><thead><tr><th style="width:19%">Jalon</th><th>Pour passer</th><th style="width:36%">Sinon, repli</th></tr></thead>{passage}</table></div>
<div><h2>Matrice RACI</h2><table class="raci">
<thead><tr><th>Activité</th>{''.join(f'<th class="ro">{e(r)}</th>' for r in ROLES)}</tr></thead>{raci}</table>
<p class="note">Direction marketing = commanditaire (simulé). En 2027, avant le recrutement du chef de projet, la direction marketing pilote les études. « Modération et repost » : équipe à désigner en février 2028 (risque R10).</p></div></div>
</section>

<div class="pb"></div>
{nav("Fiches des profils", "Fiches des profils · les 9 rôles du projet",
     "Qui intervient, quand, pour quoi faire.",
     "Pour chaque rôle : sa mission, les compétences attendues, la période, sa place dans les décisions et son coût quand il est chiffré (budget de la note de cadrage, dossier 15).")}
<section><div class="fis">{fiches}</div></section>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital &amp; IA, Ynov</div>
<div style="text-align:right">Version du 18/12/2026, avant la séance 07 du 18/01/2027 · à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : planning, RACI et mise en page proposés par Claude à partir de la note de cadrage, du backlog et de la faisabilité ; choix de méthode, de date cible et de rôles faits par l'équipe.</div></div>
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
    h = ICI / "roadmap.html"
    h.write_text(page(), encoding="utf-8")
    out = ICI / f"{NOM}.pdf"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", h.as_uri()], check=True, capture_output=True)
    print("PDF :", out.name)
