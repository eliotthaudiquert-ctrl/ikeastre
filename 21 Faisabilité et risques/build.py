"""Faisabilité et risques (cours Cadrage stratégique & roadmap, séance 06 du 18/12 ; partie 05 du dossier final).

Consigne (support S06) : faisabilité technique, budgétaire, temporelle, humaine/organisationnelle et juridique ;
ressources et compétences, méthode d'estimation ; matrice de faisabilité (au moins 4 fonctionnalités, une phrase
ou « à vérifier » par case, conclusion maintenir / adapter / différer / tester / abandonner) ; registre unique des
risques et des opportunités (formule « À cause de…, il se peut que…, ce qui entraînerait… », probabilité et impact
faible / moyen / fort, réponse, responsable, signal d'alerte, état) ; au moins 2 ajustements de périmètre
(valeur préservée, coût, délai, risque accepté).
Choix d'Eliott (18/12/2026) : 8 fonctionnalités clés ; format du cours + pastille de 1 à 3 par critère (total sur 15) ;
responsables = rôle du projet + porteur dans l'équipe ; ajustements = café coworking à Angers seulement + DJ sets et
ateliers 1 par trimestre (le vélo cargo retiré le 14/12 compte comme premier ajustement).
Base : note de cadrage (15), backlog (16), répartition (17), matrices (20). Sources reprises de la note de cadrage.
Usage : python build.py  →  « Faisabilité et risques IKEA.xlsx » + faisabilite.html + « Faisabilité et risques IKEA.pdf »
"""
import html
import platform
import re
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Faisabilité et risques IKEA"


def R(*n):
    return '<span class="ref">' + "".join(f"[{k}]" for k in n) + "</span>"


# ---------------------------------------------------------------- 1. Faisabilité par dimension
# (dimension, question du cours, verdict, couleur, points)
AXES = [
    ("Technique", "Sait-on le faire ?", "Oui, un point à prouver", "orange", [
        f"<b>Existe déjà</b> : scan de pièce de l'appli IKEA (Kreativ) {R(1)}, sols interactifs clés en main {R(2)}, plans projetés au sol à taille réelle {R(3)}, "
        f"rachat de meubles IKEA {R(4)}, horaires de bus et de tram en données ouvertes {R(5)}.",
        "<b>Nouveau</b> : passer du scan Kreativ à la projection au sol (prototype 2027) ; déduire la reprise et relever le code de campagne en caisse.",
    ]),
    ("Budgétaire", "Peut-on le financer ?", "Oui, après ajustement", "vert", [
        "<b>292 552 à 322 552 € HT</b> pour les études 2027 et le pilote 2028, au lieu de 403 720 à 493 720 € avant les ajustements A2 et A3.",
        f"Moins de 1 % des 35 M€ qu'IKEA prévoit d'investir en France sur 2026-2030 {R(6)}. <b>À estimer</b> : contenu projeté, reprises, kit, avantage étudiant, développements dans l'appli, modération.",
    ]),
    ("Temporelle", "À temps ?", "Oui, si les données sont signées tôt", "orange", [
        "<b>Chemin critique</b> : accord données (F12) → mesure de départ 2027 → pilote de juin à novembre 2028 → bilan le 15/12/2028 → décision 2030.",
        f"<b>Marge</b> : 2029-2030 pour généraliser, avant les 10 ouvertures prévues d'ici 2030 {R(6)}. Un retard en 2027 décale le bilan, pas la cible du 31/12/2031.",
    ]),
    ("Humaine et organisationnelle", "Qui décide, réalise, valide ?", "Oui, 2 rôles à confirmer", "orange", [
        "<b>Décide</b> : la direction marketing IKEA France (commanditaire). <b>Réalise</b> : le chef de projet (recruté pour 2028), l'équipe digitale, les magasins, les prestataires. "
        "<b>Valide</b> : le chef de projet, le DPO pour les données.",
        "<b>À confirmer</b> : qui modère et reposte les contenus des jeunes (F14) ; qui met à jour les itinéraires de chaque Compact (F03).",
    ]),
    ("Juridique et droits", "A-t-on le droit de le faire ?", "À vérifier avec le DPO et le juridique", "orange", [
        "<b>Données</b> : scan du logement, âge, code de campagne (RGPD). <b>Image</b> : autres clients filmés pendant la projection (F13), reposts des jeunes (F14).",
        "<b>Lieux et événements</b> : Sacem, niveau sonore, sécurité du public, hygiène alimentaire du café. Détail et vérifications : partie 06 (dossier 22).",
    ]),
    ("Méthode d'estimation", "Comment a-t-on chiffré ?", "Par analogie, en fourchette", "vert", [
        f"<b>Analogie</b> : prix publiés pour des projets proches (sol interactif {R(2)}, ouverture d'un café {R(14)}, DJ et ateliers {R(10)}, études {R(8)}, coût employeur Urssaf {R(7)}).",
        "<b>Fourchette</b> basse / haute quand la source en donne une. Quantités = choix d'équipe. Ce qui manque reste « à estimer », jamais inventé.",
    ]),
]

# Ressources : type, rôle, qui, ce qu'il apporte, coût
RESS = [
    ("Humaine", "Chef de projet", "Recrutement, CDI cadre, 2028", "Pilotage du pilote, budget, bilan", "76 257 € [7]"),
    ("Humaine", "Direction marketing IKEA", "Commanditaire (simulé)", "Décide, pilote les études 2027", "Interne IKEA"),
    ("Humaine", "Institut d'études", "Prestataire", "Entretiens, groupes tests, questionnaire, test du prototype", "35 700 € [8]"),
    ("Humaine", "Barista", "1 CDD de 6 mois (Angers)", "Café, accueil du coworking, réservations", "14 414 € [7]"),
    ("Humaine", "DJ et animateurs", "Prestataires", "Soirées, ateliers de personnalisation", "21 170 € [10][11]"),
    ("Humaine", "Micro-influenceurs", "Prestataires", "Amorce de la boucle de viralité (+ achat d'espace)", "85 000 € [12]"),
    ("Humaine", "Équipe digitale, DPO, caisses", "Interne IKEA", "Appli, consentement, reprise, relevé du code", "À estimer avec IKEA"),
    ("Humaine", "Modération et repost", "À confirmer", "Demander l'accord, modérer, reposter (F14)", "À estimer"),
    ("Technique", "Sols interactifs", "Prestataire", "Matériel, licence, pose", "40 011 € [2][9]"),
    ("Technique", "Équipement du café", "Fournisseurs", "Machines, comptoir (Angers)", "20 000 à 50 000 € [14]"),
    ("Informationnelle", "Données IKEA", "Accord à signer", "Âge, premiers achats, tickets : base des KPI", "Interne IKEA"),
    ("Informationnelle", "Horaires de transport", "Données ouvertes", "Itinéraires bus et tram (F03)", "Gratuit [5]"),
]

BUDGET = [
    ("Études 2027", "inchangé", "35 700 €", "35 700 €"),
    ("Pièce projetée", "inchangé", "40 011 €", "40 011 €"),
    ("Café coworking", "1 Compact (Angers) au lieu de 3", "60 000 à 150 000 €", "20 000 à 50 000 €"),
    ("Baristas", "1 CDD de 6 mois au lieu de 3", "43 243 €", "14 414 €"),
    ("DJ sets et ateliers", "6 + 6 séances au lieu de 18 + 18", "63 509 €", "21 170 €"),
    ("Campagne", "inchangé", "85 000 €", "85 000 €"),
    ("Chef de projet", "inchangé (2028)", "76 257 €", "76 257 €"),
]
TOTAL = ("Total HT", "403 720 à 493 720 €", "292 552 à 322 552 €")

# ---------------------------------------------------------------- 2. Matrice de faisabilité
# colonnes : Technique, Organisation (texte seul), Budget, Délai, Réglementaire et droits, Ressources et compétences
# chaque case notée : (note 1-3, phrase) ; organisation : phrase seule
MAT = [
    ("F01", "Pièce projetée au sol", "Must",
     (1, f"À vérifier : passer du scan Kreativ au sol ; sols clés en main {R(2)}."),
     "Décide : marketing IKEA. Réalise : prestataire des sols. Valide : chef de projet.",
     (2, f"40 011 € pour 3 sols {R(2, 9)} ; contenu projeté à estimer."),
     (2, "Prototype en 2027, avant le pilote de juin 2028."),
     (1, "Scan du logement = donnée personnelle : à vérifier avec le DPO."),
     (2, "Prestataire + vendeurs formés au poste."),
     "Tester", "À vérifier : prototype sur un sol en 2027."),
    ("F02", "Prix livré chez soi", "Must",
     (2, "Calcul dans l'appli existante ; tarifs de livraison des Compact à obtenir."),
     "Décide : IKEA. Réalise : équipe digitale. Valide : chef de projet.",
     (2, "Développement à estimer avec IKEA."),
     (3, "Pas de blocage repéré."),
     (2, "Le prix affiché doit être celui du ticket ; l'adresse est une donnée personnelle."),
     (2, "Équipe digitale IKEA."),
     "Maintenir", "À vérifier : tarifs de livraison des 3 Compact."),
    ("F03 F04", "Venir et repartir sans voiture", "Must / Should",
     (3, f"Horaires en données ouvertes {R(5)} ; relais et utilitaire déjà proposés, à recenser."),
     "Réalise : équipe digitale (page magasin). Mise à jour : à désigner par Compact.",
     (3, "Une page à tenir à jour, sans matériel."),
     (3, "Prêt pour le pilote."),
     (3, "Rien de particulier repéré."),
     (2, "Une personne par Compact pour suivre les horaires."),
     "Maintenir", "À vérifier : qui met les itinéraires à jour."),
    ("F05", "Reprise déduite du panier", "Should",
     (2, f"Rachat existant {R(4)} ; déduction en caisse à relier."),
     "Décide : IKEA. Réalise : caisses. Valide : contrôle qualité.",
     (2, "Montant des reprises à estimer avec IKEA."),
     (2, "Équipes formées avant juin 2028."),
     (3, "Rien de particulier repéré."),
     (1, "Contrôle qualité en caisse ; stockage dans un petit magasin."),
     "Adapter", "Partir de la grille de rachat existante. À vérifier : place de stockage."),
    ("F08", "Café coworking", "Should",
     (2, "Réservation des places via IKEA Family à prévoir."),
     "Décide : IKEA et magasin. Réalise : barista. Valide : chef de projet.",
     (1, f"20 000 à 50 000 € d'équipement par Compact {R(14)}, plus un barista."),
     (2, "Installation avant juin 2028."),
     (2, f"Formation hygiène obligatoire en restauration commerciale : champ à vérifier {R(16)}."),
     (1, f"Barista à recruter ; place limitée (3 500 m² à Angers {R(15)})."),
     "Adapter", "Angers seulement (A2). À vérifier : plan d'implantation."),
    ("F09", "DJ sets et ateliers", "Could",
     (3, f"Prestations clés en main {R(10)}."),
     "Décide : magasin et centre commercial. Réalise : prestataires. Valide : chef de projet.",
     (1, f"63 509 € pour 18 + 18 séances {R(10, 11)}."),
     (2, "Accord du centre commercial à chaque soirée."),
     (1, f"Sacem {R(11)}, son limité à 102 dB(A) {R(17)}, sécurité du public : à vérifier."),
     (2, "DJ et animateurs prestataires."),
     "Adapter", "1 par trimestre (A3). À vérifier : accord du centre commercial."),
    ("F12", "Consentement aux données (RGPD)", "Must",
     (2, "Compte IKEA Family existant ; 3 consentements séparés à créer."),
     "Décide : IKEA. Réalise : équipe digitale. Valide : DPO IKEA.",
     (3, "Interne IKEA."),
     (1, "Accord signé avant la mesure de départ 2027 : chemin critique."),
     (1, "Base légale, durées, partage des données : à vérifier avec le DPO."),
     (2, "Protection des données IKEA."),
     "Maintenir", "En premier : condition du commanditaire. À vérifier : accord signé."),
    ("F10", "Code de campagne relevé en caisse", "Must",
     (2, "Relevé du code en caisse à organiser."),
     "Décide : marketing IKEA. Réalise : caisses. Valide : chef de projet.",
     (3, "Interne IKEA."),
     (2, "Après l'accord sur les données (F12)."),
     (2, "Le suivi du code est une donnée personnelle."),
     (2, "Formation des caissiers."),
     "Maintenir", "À vérifier : relevé du code en caisse."),
]
CONCL = {"Maintenir": "#d6e6f5", "Adapter": "#e8f0f8", "Tester": "#fff3b0", "Différer": "#ffe2c2", "Abandonner": "#f4d6d6"}
NOTE_BG = {1: "#f4d6d6", 2: "#fff3b0", 3: "#d7ecd9"}

# ---------------------------------------------------------------- 3. Registre des risques et des opportunités
NIV = {1: "Faible", 2: "Moyen", 3: "Fort"}
# ID, formule (cause, événement, conséquence), fonctionnalité, P, I, réponse, prévention, responsable (rôle), suivi, signal
RISQ = [
    ("R1", "d'un pont entre le scan Kreativ et le sol jamais testé", "le prototype ne soit pas prêt pour le pilote",
     "ce qui retarderait F01, la mise en place phare", "F01", 2, 3, "Réduire",
     "Consulter les prestataires dès début 2027 ; prototype sur un seul sol. Repli : plan de pièce saisi à la main.",
     "Direction marketing IKEA, avec le prestataire des sols", "Eliott", "Prototype non validé fin juin 2027"),
    ("R2", "du temps que demande la projection en magasin", "les jeunes l'utilisent peu",
     "ce qui coûterait cher sans faire vendre (O1)", "F01", 2, 3, "Réduire",
     "Test du prototype en 2027 ; suivi du taux d'usage. Repli : Kreativ sur tablette en magasin.",
     "Chef de projet", "Eliott", "Part des acheteurs 18-25 ans ayant utilisé la projection (mensuel)"),
    ("R3", "d'un accord sur les données qui reste à négocier", "l'accord soit signé tard ou pas du tout",
     "ce qui empêcherait de mesurer le départ des 4 KPI", "F12 F10 F11", 2, 3, "Éviter",
     "Aucune mesure sans accord ; négociation dès début 2027. Repli : questionnaire anonyme de l'institut d'études, sans données IKEA.",
     "Direction marketing IKEA, avec le DPO", "Eliott", "Pas d'accord signé au 31/03/2027"),
    ("R4", "de l'absence de récompense pour poster", "les jeunes publient peu sur les Compact",
     "ce qui ferait manquer l'objectif notoriété (O4)", "F13 F14 F09", 2, 3, "Réduire",
     "Micro-influenceurs locaux au lancement ; moments testés en 2027 (« est-ce que vous le filmeriez ? »).",
     "Chef de projet, avec les micro-influenceurs", "Tobias", "Part des contenus non produits par IKEA (mensuel)"),
    ("R5", "de postes encore à estimer", "le budget dépasse la fourchette prévue",
     "ce qui pousserait le commanditaire à réduire le pilote", "Toutes", 2, 2, "Réduire",
     "Devis avant chaque engagement ; revue du budget à chaque jalon. Repli : différer les Could.",
     "Chef de projet, avec la direction marketing", "Eliott", "Un devis au-dessus de la fourchette"),
    ("R6", "de la petite surface du Compact d'Angers (3 500 m²)", "il n'y ait pas la place pour le café, le coworking et la projection",
     "ce qui réduirait la surface de vente", "F08 F01", 2, 2, "Réduire",
     "Plan d'implantation avec le magasin en 2027 ; coworking dans un seul Compact (A2).",
     "Direction du magasin d'Angers, avec le chef de projet", "Loris", "Plan d'implantation refusé"),
    ("R7", "de la distance entre les Compact et le centre-ville (6-8 km)", "les jeunes jugent toujours le magasin trop loin",
     "ce qui limiterait les nouveaux clients (O1)", "F03 F04", 2, 2, "Réduire",
     "Itinéraires bus et tram dans l'appli et sur la page du magasin ; question sur l'accès dans le questionnaire 2027.",
     "Équipe digitale IKEA", "Loris", "« Accès » reste le 1er frein cité"),
    ("R8", "d'un état des meubles difficile à juger vite en caisse", "la reprise soit mal estimée",
     "ce qui ferait perdre de l'argent ou mécontenterait le client (O3)", "F05", 2, 2, "Réduire",
     "Contrôle qualité avec la grille de rachat IKEA existante. Repli : rachat classique contre bon d'achat.",
     "Équipes de caisse, avec la direction du magasin", "Loris", "Écart entre montant repris et prix de revente"),
    ("R9", "de places de coworking gratuites sur réservation", "les places soient occupées sans achat",
     "ce qui coûterait de la surface sans ventes (O1)", "F08", 2, 2, "Réduire",
     "Réservation via IKEA Family ; suivi des ventes des meubles d'exposition ; test à Angers seulement.",
     "Direction du magasin d'Angers", "Tobias", "Ventes des meubles du coworking (mensuel)"),
    ("R10", "de l'absence d'équipe chargée du repost", "les contenus des jeunes ne soient ni modérés ni repostés",
     "ce qui casserait la boucle de viralité (O4)", "F14", 2, 2, "Réduire",
     "Désigner l'équipe en 2027. Repli : le chef de projet assure le repost pendant le pilote.",
     "Chef de projet", "Eliott", "Contenus repérés mais non repostés"),
    ("R11", "d'un humour qui peut être mal compris", "une publication soit mal reçue",
     "ce qui abîmerait l'image d'IKEA auprès des jeunes", "F15", 1, 3, "Réduire",
     "Deux groupes tests en 2027 ; humour lié à la marque ; relecture avant chaque publication.",
     "Direction marketing IKEA", "Tobias", "Commentaires négatifs sur une publication"),
    ("R12", "de soirées organisées dans un centre commercial", "un événement gêne ou attire surtout un autre public",
     "ce qui ferait rater la cible des 18-25 ans", "F09", 1, 2, "Réduire",
     "Après la fermeture, sur inscription ; accord du centre ; 1 par trimestre (A3).",
     "Chef de projet, avec le centre commercial", "Tobias", "Part des 18-25 ans parmi les inscrits"),
]
# Opportunités (même registre) : ID, description, fonctionnalité, P, bénéfice, réponse, responsable, suivi
OPPS = [
    ("Op1", f"Le scan de pièce existe déjà dans l'appli IKEA {R(1)} : pas de scan à développer.", "F01", 3, 3,
     "Demander l'accès technique à Kreativ dès 2027.", "Direction marketing IKEA", "Eliott"),
    ("Op2", f"IKEA revend déjà ses modèles d'exposition à prix réduit {R(18)} : le mobilier du coworking a un débouché.", "F08", 3, 2,
     "Passer par le circuit seconde vie existant.", "Direction du magasin d'Angers", "Tobias"),
    ("Op3", f"Les horaires de bus et de tram sont publiés en données ouvertes {R(5)} : itinéraires sans saisie à la main.", "F03", 3, 2,
     "Relier la page de chaque Compact à ces données.", "Équipe digitale IKEA", "Loris"),
    ("Op4", f"10 Compact de plus sont prévus d'ici 2030 {R(6)} : chaque ouverture peut relancer la boucle de viralité.", "F09 F13", 2, 3,
     "Un atelier d'ouverture différent par Compact.", "Direction marketing IKEA", "Tobias"),
]


def crit(p, i):
    c = p * i
    return ("Élevée", "#f4d6d6") if c >= 6 else ("Moyenne", "#fff3b0") if c >= 3 else ("Faible", "#d7ecd9")


# ---------------------------------------------------------------- 4. Ajustements de périmètre
AJUST = [
    ("A1", "Abandonner", "14/12/2026", "Livraison en vélo cargo en 2 h",
     "Venir et repartir en bus ou en tram, point relais, location d'utilitaire (F03, F04)",
     "Garder le vélo cargo en 2 h",
     "Le besoin « sans voiture » (B2) et l'objectif nouveaux clients (O1), avec des services qui existent déjà.",
     f"Aucun service à créer : les 3 Compact sont à 6-8 km de la mairie {R(13)} et IKEA France n'a pas de vélo cargo actif. À Angers, le bus E20 va au campus, 86 passages le mercredi {R(5)}.",
     "Plus de livraison en 2 h : les gros meubles passent par le relais ou l'utilitaire."),
    ("A2", "Adapter + différer", "18/12/2026", "Café coworking (F08)",
     "Un seul Compact pendant le pilote : Angers. Limoges et Le Mans différés au bilan 2028.",
     "Café coworking dans les 3 Compact dès 2028",
     "Le test du coworking (O1, O3) dans le Compact le mieux relié au campus.",
     f"Équipement : 20 000 à 50 000 € au lieu de 60 000 à 150 000 € {R(14)} ; 1 barista au lieu de 3 (14 414 € au lieu de 43 243 €). Une seule installation à caser avant juin 2028.",
     "On ne compare plus 3 magasins ; si les ventes des meubles d'exposition suivent, on généralise."),
    ("A3", "Adapter", "18/12/2026", "DJ sets et ateliers (F09)",
     "1 DJ set et 1 atelier par trimestre et par Compact (6 + 6 séances)",
     "1 de chaque par mois et par Compact (18 + 18 séances)",
     "Les moments filmables de l'objectif notoriété (O4) : 2 soirées et 2 ateliers par Compact pendant le pilote.",
     f"21 170 € au lieu de 63 509 € {R(10, 11)} ; 3 fois moins d'accords à obtenir (centre commercial, Sacem, sécurité).",
     "Moins de moments à filmer (R4) : la projection et les faux produits deviennent les moments de tous les jours."),
]
APRES = [
    ("Inclus dans le pilote 2028", "Pièce projetée et prix livré, reprise, kit premier appart, avantage étudiant, campagne et viralité, "
     "venir et repartir sans voiture dans les 3 Compact ; DJ sets et ateliers 1 par trimestre ; café coworking à Angers."),
    ("Exclu", "Grands IKEA de périphérie ; refonte de l'appli IKEA ; vélo cargo (A1)."),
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
    "Décret n° 2011-731 du 24/06/2011 : formation en hygiène alimentaire obligatoire en restauration commerciale (une personne formée par établissement) ; Service-public.fr, fiche F32189 — entreprendre.service-public.gouv.fr",
    "Décret n° 2017-1244 du 07/08/2017, sons amplifiés : 102 dB(A) et 118 dB(C) sur 15 minutes au plus (code de l'environnement, art. R.571-25 à R.571-28)",
    "IKEA France, Espace seconde vie, consulté le 15/12/2026 : « des modèles d'exposition » « à prix réduit » — ikea.com/fr/fr/second-hand",
]


# ================================================================ Excel
def net(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    BLEU = "0058A3"
    base, gras = Font(name="Noto Sans", size=10), Font(name="Noto Sans", size=10, bold=True)
    wrap, centre = Alignment(wrap_text=True, vertical="top"), Alignment(horizontal="center", vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))
    fill = lambda c: PatternFill("solid", fgColor=c[1:])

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
            c = ws.cell(r, i, net(v) if isinstance(v, str) else v)
            c.font, c.alignment, c.border = base, wrap, filet
        return r + 1

    wb = Workbook()
    ws = wb.active
    ws.title = "Faisabilité"
    titre(ws, "Faisabilité · IKÉASTRE · études 2027 + pilote 2028", "Cinq dimensions du cours + méthode d'estimation")
    entete(ws, 4, [("Dimension", 26), ("Question", 26), ("Verdict", 30), ("Analyse", 120)])
    r = 5
    for axe, q, verdict, _, pts in AXES:
        for k, p in enumerate(pts):
            r = ligne(ws, r, [axe if k == 0 else "", q if k == 0 else "", verdict if k == 0 else "", p])
    r += 1
    entete(ws, r, [("Type", 26), ("Ressource", 26), ("Qui", 30), ("Apporte", 120), ("Coût HT", 22)])
    r += 1
    for row in RESS:
        r = ligne(ws, r, list(row))
    r += 1
    entete(ws, r, [("Poste", 26), ("Ajustement", 26), ("Avant", 30), ("Après", 120)])
    r += 1
    for p, a, b, c in BUDGET + [(TOTAL[0], "", TOTAL[1], TOTAL[2])]:
        r = ligne(ws, r, [p, a, b, c])

    m = wb.create_sheet("Matrice de faisabilité")
    titre(m, "Matrice de faisabilité · 8 fonctionnalités clés", "Une phrase ou « à vérifier » par case ; pastille 1 = difficile, 2 = avec effort, 3 = facile ; total sur 15")
    entete(m, 4, [("ID", 8), ("Fonctionnalité", 28), ("Priorité", 11), ("Technique", 34), ("Organisation", 34), ("Budget", 30),
                  ("Délai", 28), ("Réglementaire et droits", 34), ("Ressources et compétences", 30), ("Total /15", 9),
                  ("Conclusion", 13), ("Point à vérifier", 36)])
    r = 5
    for fid, nom, prio, t, org, b, d, rg, rs, concl, pv in MAT:
        notes = [t[0], b[0], d[0], rg[0], rs[0]]
        r = ligne(m, r, [fid, nom, prio, f"[{t[0]}] {t[1]}", org, f"[{b[0]}] {b[1]}", f"[{d[0]}] {d[1]}",
                         f"[{rg[0]}] {rg[1]}", f"[{rs[0]}] {rs[1]}", sum(notes), concl, pv])
        for col, n in zip([4, 6, 7, 8, 9], notes):
            m.cell(r - 1, col).fill = fill(NOTE_BG[n])
        m.cell(r - 1, 10).font, m.cell(r - 1, 10).alignment = gras, centre
        m.cell(r - 1, 11).font, m.cell(r - 1, 11).fill = gras, fill(CONCL[concl])
    m.freeze_panes = "C5"

    g = wb.create_sheet("Risques et opportunités")
    titre(g, "Registre des risques et des opportunités", "« À cause de…, il se peut que…, ce qui entraînerait… » ; probabilité et impact faible / moyen / fort")
    entete(g, 4, [("N°", 6), ("Risque : cause, événement, conséquence", 60), ("Fonctionnalité", 12), ("Probabilité", 11), ("Impact", 10),
                  ("Criticité", 10), ("Réponse", 10), ("Prévention (et repli)", 55), ("Responsable (rôle)", 32), ("Suivi équipe", 11),
                  ("Signal d'alerte", 36), ("État", 9)])
    r = 5
    for rid, cause, ev, cons, f, p, i, rep, prev, resp, suivi, sig in RISQ:
        niv, coul = crit(p, i)
        r = ligne(g, r, [rid, f"À cause {cause}, il se peut que {ev}, {cons}.", f, NIV[p], NIV[i], niv, rep, prev, resp, suivi, sig, "À suivre"])
        g.cell(r - 1, 6).fill = fill(coul)
    r += 1
    entete(g, r, [("N°", 6), ("Opportunité", 60), ("Fonctionnalité", 12), ("Probabilité", 11), ("Bénéfice", 10), ("", 10), ("Réponse", 10),
                  ("Action", 55), ("Responsable (rôle)", 32), ("Suivi équipe", 11), ("", 36), ("État", 9)])
    r += 1
    for oid, txt, f, p, b, act, resp, suivi in OPPS:
        r = ligne(g, r, [oid, txt, f, NIV[p], NIV[b], "", "Exploiter", act, resp, suivi, "", "À suivre"])
    g.freeze_panes = "C5"

    a = wb.create_sheet("Ajustements de périmètre")
    titre(a, "Ajustements de périmètre · 3 ajustements justifiés", "Ajustement retenu, alternative écartée, valeur préservée, coût et délai, risque accepté")
    entete(a, 4, [("N°", 5), ("Décision", 16), ("Date", 12), ("Sujet", 24), ("Ajustement retenu", 40), ("Alternative écartée", 32),
                  ("Valeur préservée", 45), ("Coût et délai", 60), ("Risque accepté", 50)])
    r = 5
    for row in AJUST:
        r = ligne(a, r, list(row))
    r += 1
    for t, d in APRES:
        a.cell(r, 4, t).font = gras
        a.cell(r, 5, d).font = base
        a.cell(r, 5).alignment = wrap
        a.merge_cells(start_row=r, start_column=5, end_row=r, end_column=9)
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


def cell(n, txt):
    return f'<td class="cs"><span class="pt" style="background:{NOTE_BG[n]}">{n}</span>{txt}</td>'


def page():
    axes = "".join(
        f'<div class="axe"><div class="ah"><b>{e(a)}</b><span class="v {c}">{e(v)}</span></div><div class="q">{e(q)}</div><ul>'
        + "".join(f"<li>{p}</li>" for p in pts) + "</ul></div>" for a, q, v, c, pts in AXES)
    ress = "".join(f'<tr><td class="ty">{e(t)}</td><td class="f">{e(rl)}</td><td>{e(q)}</td><td>{e(c)}</td><td class="m">{e(x)}</td></tr>'
                   for t, rl, q, c, x in RESS)
    bud = "".join(f'<tr><td class="f">{e(p)}</td><td>{e(a)}</td><td class="m av">{e(b)}</td><td class="m">{e(c)}</td></tr>' for p, a, b, c in BUDGET)
    bud += f'<tr class="tot"><td colspan="2">{TOTAL[0]} · études 2027 + pilote 2028</td><td class="m av">{TOTAL[1]}</td><td class="m">{TOTAL[2]}</td></tr>'

    mat = []
    for fid, nom, prio, t, org, b, d, rg, rs, concl, pv in MAT:
        tot = t[0] + b[0] + d[0] + rg[0] + rs[0]
        mat.append(f'<tr><td class="f"><b>{fid}</b> {e(nom)}<i>{e(prio)}</i></td>' + cell(*t) + f'<td class="cs org">{e(org)}</td>'
                   + cell(*b) + cell(*d) + cell(*rg) + cell(*rs)
                   + f'<td class="tt">{tot}</td><td class="c" style="background:{CONCL[concl]}">{e(concl)}<i>{pv}</i></td></tr>')

    reg = []
    for rid, cause, ev, cons, f, p, i, rep, prev, resp, suivi, sig in sorted(RISQ, key=lambda x: -x[5] * x[6]):
        niv, coul = crit(p, i)
        reg.append(f'<tr><td class="f"><b>{rid}</b></td><td class="fr"><i>À cause</i> {e(cause)}, <i>il se peut que</i> {e(ev)}, <i>{e(cons.split(" ", 2)[0])} {e(cons.split(" ", 2)[1])}</i> {e(cons.split(" ", 2)[2])}.</td>'
                   f'<td class="fn">{e(f)}</td><td class="n">{NIV[p]}</td><td class="n">{NIV[i]}</td><td class="n crit" style="background:{coul}">{niv}</td>'
                   f'<td><b>{rep}</b> : {e(prev)}</td><td class="resp">{e(resp)}<i>Suivi : {e(suivi)}</i></td><td class="sig">{e(sig)}</td><td class="et">À suivre</td></tr>')
    opp = "".join(
        f'<tr class="op"><td class="f"><b>{oid}</b></td><td class="fr">{txt}</td><td class="fn">{e(f)}</td><td class="n">{NIV[p]}</td>'
        f'<td class="n">{NIV[b]}</td><td class="n crit" style="background:#d7ecd9">Bénéfice</td><td><b>Exploiter</b> : {e(act)}</td>'
        f'<td class="resp">{e(resp)}<i>Suivi : {e(suivi)}</i></td><td class="sig">—</td><td class="et">À suivre</td></tr>'
        for oid, txt, f, p, b, act, resp, suivi in OPPS)

    adj = "".join(
        f'<div class="adj"><div class="num">{n}</div><div class="body"><div class="hd"><b>{e(suj)}</b><span><em>{e(dec)}</em> · {d}</span></div>'
        f'<div class="oa"><div><i>Ajustement retenu</i>{e(ret)}</div><div class="x"><i>Alternative écartée</i>{e(alt)}</div></div>'
        f'<p><b>Valeur préservée</b> {e(val)}</p><p><b>Coût et délai</b> {cout}</p><p><b>Risque accepté</b> {e(risk)}</p></div></div>'
        for n, dec, d, suj, ret, alt, val, cout, risk in AJUST)
    apres = "".join(f'<div class="ap"><b>{e(t)}</b>{e(d)}</div>' for t, d in APRES)
    src = "".join(f"<p><b>[{k}]</b> {e(s)}</p>" for k, s in enumerate(SOURCES, 1))
    crits = ["Technique", "Organisation", "Budget", "Délai", "Réglementaire et droits", "Ressources et compétences"]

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
h1{{font-size:17px;font-weight:800;letter-spacing:-.3px;margin:0 0 2px}}.lead{{font-size:9.8px;color:var(--gris);max-width:960px}}
h2{{font-size:10.5px;font-weight:800;color:var(--bleu);margin:8px 0 3px}}
section{{padding:0 16px}}
.ref{{color:var(--bleu);font-weight:700;font-size:7.6px}}
.axes{{display:grid;grid-template-columns:repeat(3,1fr);gap:7px}}
.axe{{border:1px solid var(--filet);border-top:3px solid var(--bleu);padding:5px 8px 6px}}
.ah{{display:flex;justify-content:space-between;align-items:center;gap:6px}}.ah b{{font-size:10.5px;font-weight:800}}
.q{{color:var(--doux);font-style:italic;margin-bottom:2px}}
.v{{font-weight:800;font-size:8px;padding:1px 7px;border-radius:20px;white-space:nowrap}}.v.vert{{background:#d7ecd9}}.v.orange{{background:#fff3b0}}
.axe ul{{list-style:none}}.axe li{{padding:2px 0 2px 9px;position:relative}}.axe li::before{{content:"";position:absolute;left:0;top:6px;width:4px;height:4px;background:var(--jaune);border-radius:50%}}
.two{{display:grid;grid-template-columns:1.3fr 1fr;gap:12px}}
table{{width:100%;border-collapse:collapse}}thead{{display:table-header-group}}tr{{break-inside:avoid}}
th{{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.4px}}
th.n{{text-align:center}}
td{{border-bottom:1px solid var(--filet);padding:2.5px 5px;vertical-align:top}}
td.f{{font-weight:600}}td.f b{{color:var(--bleu);font-weight:800}}td.f i{{display:block;font-style:normal;font-weight:700;color:var(--doux);font-size:8px;margin-top:2px}}
td.ty{{color:var(--doux)}}
td.m{{text-align:right;white-space:nowrap;font-weight:700}}td.av{{color:var(--doux);font-weight:400;text-decoration:line-through}}
tr.tot td{{border-top:2px solid var(--noir);font-weight:800;font-size:9.4px}}
td.cs .pt{{display:inline-block;width:13px;height:13px;line-height:13px;text-align:center;border-radius:50%;font-weight:800;font-size:8px;margin-right:4px}}
td.org{{color:var(--gris)}}
td.n{{text-align:center;font-weight:700;vertical-align:middle}}
td.tt{{text-align:center;font-weight:800;font-size:13px;vertical-align:middle;color:var(--bleu)}}
td.c{{font-weight:800;font-size:9px}}td.c i{{display:block;font-style:normal;font-weight:400;font-size:8px;color:var(--gris);margin-top:2px}}
td.fr i{{font-style:normal;color:var(--bleu);font-weight:700}}td.fn{{font-weight:700;white-space:nowrap}}
td.crit{{font-weight:800}}td.resp{{font-weight:700}}td.resp i{{display:block;font-style:normal;font-weight:400;color:var(--doux)}}td.sig{{color:var(--gris)}}td.et{{color:var(--doux);white-space:nowrap}}
tr.sep td{{background:#f5f5f5;font-weight:800;color:var(--bleu);border-bottom:2px solid var(--bleu)}}
.leg{{display:flex;flex-wrap:wrap;gap:4px 14px;font-size:8.6px;color:var(--gris);margin:5px 0 0}}
.leg span i{{display:inline-block;width:9px;height:9px;vertical-align:-1px;margin-right:4px;border:1px solid #ccc}}
.note{{font-size:8.6px;color:var(--doux);margin-top:5px}}
.adjs{{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}}
.adj{{display:flex;gap:7px;border:1px solid var(--filet);padding:7px 8px}}
.adj .num{{flex:none;width:24px;height:24px;border-radius:50%;background:var(--jaune);font-weight:800;font-size:10px;display:flex;align-items:center;justify-content:center}}
.adj .hd{{display:flex;justify-content:space-between;align-items:baseline;gap:6px;margin-bottom:4px}}.adj .hd b{{font-size:10.5px;font-weight:800}}.adj .hd span{{color:var(--doux);white-space:nowrap}}.adj .hd em{{font-style:normal;font-weight:800;color:var(--bleu)}}
.oa{{display:grid;grid-template-columns:1fr 1fr;gap:5px;margin-bottom:4px}}.oa div{{background:#e8f0f8;padding:4px 6px;font-weight:600}}.oa .x{{background:#f4f4f4;color:var(--gris);text-decoration:line-through;text-decoration-color:#bbb}}
.oa i{{display:block;font-style:normal;font-weight:800;font-size:7.8px;color:var(--bleu);text-decoration:none}}.oa .x i{{color:var(--doux)}}
.adj p{{margin-top:3px}}.adj p b{{display:block;font-size:8px;color:var(--bleu)}}
.aps{{display:grid;grid-template-columns:1.6fr 1fr 1fr;gap:8px;margin-top:2px}}.ap{{border-left:3px solid var(--bleu);padding:3px 8px;background:#fafafa}}.ap b{{display:block;font-weight:800;color:var(--bleu)}}
.src p{{font-size:7.8px;color:var(--gris);margin-bottom:1px}}.src b{{color:var(--bleu)}}
.pb{{break-before:page}}
.big td{{font-size:9.2px;padding:3.5px 5px}}.reg td{{font-size:8.5px;padding:2px 5px;line-height:1.25}}.reg th{{font-size:8.4px;padding:3px 5px}}.big th{{font-size:8.8px;padding:4px 5px}}
.sign{{margin:8px 16px 0;display:flex;justify-content:space-between;gap:12px;border-top:2px solid var(--noir);padding-top:6px;font-size:8.6px;break-inside:avoid}}
.sign>div:first-child{{flex:none;width:300px}}
</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span><span>Cadrage stratégique &amp; roadmap · séance 06 · 18/12/2026</span></div>
{entete_page("Faisabilité", "05 · Faisabilité · études 2027 et pilote 2028 dans les 3 IKEA Compact",
             "Le projet est faisable, à trois conditions.",
             "Un prototype de la pièce projetée en 2027, un accord sur les données signé avant toute mesure, et un périmètre allégé sur les deux postes les plus lourds (café coworking, soirées). "
             "Les cinq dimensions du cours, puis les ressources et le budget après ajustement.")}
<section><div class="axes">{axes}</div>
<div class="two"><div><h2>Ressources humaines, techniques et informationnelles</h2><table>
<thead><tr><th style="width:13%">Type</th><th style="width:22%">Ressource</th><th style="width:21%">Qui</th><th>Apporte</th><th style="width:16%;text-align:right">Coût HT</th></tr></thead>{ress}</table></div>
<div><h2>Budget avant et après les ajustements</h2><table>
<thead><tr><th style="width:24%">Poste</th><th>Ajustement</th><th style="width:24%;text-align:right">Avant</th><th style="width:22%;text-align:right">Après</th></tr></thead>{bud}</table>
<p class="note">Quantités = choix d'équipe ; montants et sources détaillés dans la note de cadrage. Compétence manquante (modération) : à internaliser chez IKEA ou à confier au chef de projet pendant le pilote.</p></div></div>
</section>

<div class="pb"></div>
{entete_page("Matrice de faisabilité", "Matrice de faisabilité · 8 fonctionnalités clés du backlog (dossier 16)",
             "Ce qui se lance tel quel, ce qu'il faut tester, ce qu'on adapte.",
             "Une phrase courte ou « à vérifier » par case, jamais de valeur inventée. La pastille donne la lecture rapide : <b>1</b> difficile, <b>2</b> avec effort, <b>3</b> facile (total sur 15, organisation non notée). "
             "Chaque ligne se termine par une décision et la vérification à mener.")}
<section><table class="big">
<thead><tr><th style="width:12%">Fonctionnalité</th>{''.join(f'<th style="width:{w}%">{c}</th>' for c, w in zip(crits, [12.5, 12.5, 11, 10.5, 12.5, 11]))}<th class="n" style="width:4%">/15</th><th>Conclusion · point à vérifier</th></tr></thead>
{''.join(mat)}
</table>
<div class="leg"><span><i style="background:{NOTE_BG[1]}"></i>1 · difficile</span><span><i style="background:{NOTE_BG[2]}"></i>2 · faisable avec effort</span><span><i style="background:{NOTE_BG[3]}"></i>3 · faisable facilement</span>
<span><b>Maintenir</b> : réaliste tel quel</span><span><b>Adapter</b> : on simplifie ou on réduit</span><span><b>Tester</b> : on vérifie avant de s'engager</span><span><b>Différer</b> / <b>Abandonner</b> : voir les ajustements</span></div>
<p class="note">Notes et conclusions = évaluation de l'équipe à partir de la matrice complète (dossier 20) et des sources, à valider à trois et avec les personnes compétentes (DPO, juridique, magasins). F03 et F04 sont évaluées ensemble : même besoin, venir et repartir sans voiture.</p>
</section>

<div class="pb"></div>
{entete_page("Registre des risques et des opportunités", "Registre des risques et des opportunités · 12 risques, 4 opportunités",
             "« À cause de…, il se peut que…, ce qui entraînerait… »",
             "Construit en pré-mortem : « nous sommes fin 2028 et le pilote a échoué, pourquoi ? ». Chaque cause retenue est devenue une ligne. Probabilité et impact : faible, moyen, fort ; criticité = les deux combinés. "
             "Réponse : éviter, réduire, transférer ou accepter. Registre à revoir à chaque jalon.")}
<section><table class="reg">
<thead><tr><th style="width:3.5%">N°</th><th style="width:25%">Risque : cause, événement, conséquence</th><th style="width:6%">Fonct.</th><th class="n" style="width:5.5%">Prob.</th><th class="n" style="width:5.5%">Impact</th><th class="n" style="width:6%">Criticité</th><th style="width:21%">Réponse et prévention</th><th style="width:12%">Responsable</th><th>Signal d'alerte</th><th style="width:5%">État</th></tr></thead>
{''.join(reg)}
<tr class="sep"><td colspan="10">Opportunités · même registre</td></tr>
{opp}
</table>
<p class="note">Responsable = rôle dans le projet ; « suivi » = le membre de l'équipe IKÉASTRE qui porte le sujet (répartition du backlog, dossier 17), à confirmer à trois. En 2027, avant l'arrivée du chef de projet, la direction marketing IKEA pilote les études.</p>
</section>

<div class="pb"></div>
{entete_page("Ajustements de périmètre", "Ajustements de périmètre · 3 ajustements justifiés",
             "Chaque choix dit ce qu'on garde et le risque qu'on accepte.",
             "Le premier date du 14/12 ; les deux suivants viennent de la matrice : les deux fonctionnalités dont le budget est noté 1 sur 3. Le backlog (16) et la matrice de traçabilité (20) sont mis à jour en conséquence.")}
<section><div class="adjs">{adj}</div>
<h2>Périmètre après ajustement</h2><div class="aps">{apres}</div>
<h2>Sources</h2><div class="src">{src}</div>
</section>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital &amp; IA, Ynov</div>
<div style="text-align:right">Version du 18/12/2026 (format de la séance 06) · à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : analyse, calculs et mise en page faits avec Claude à partir de la note de cadrage, du backlog et des matrices ; choix des ajustements par l'équipe.</div></div>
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
