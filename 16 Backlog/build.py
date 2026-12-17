"""Backlog fonctionnel initial (cours Cadrage stratégique & roadmap, séance 04 du 17/12/2026, partie 04 du dossier).

Base : la note de cadrage V1 (15 Note de cadrage). Chaque fonctionnalité renvoie à un besoin (B) ou un objectif (O) de la note.
Usage : python build.py  →  « Backlog IKEA.xlsx » + backlog.html + « Backlog IKEA.pdf »
Priorités = proposition de Loris, à valider à trois. Hypothèses et infos manquantes signalées dans HYPOTHESES.
"""
import html
import platform
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Backlog IKEA"

INTRO = ("Partie 04 du dossier : les besoins et objectifs de la note de cadrage V1 traduits en fonctionnalités, user stories, "
         "critères d'acceptation (Étant donné que… Quand… Alors…), critères d'accessibilité et priorités. "
         "Périmètre : le pilote 2028 dans les 3 IKEA Compact (Limoges, Le Mans, Angers), cible « Premier chez-moi » (18-25 ans, persona Léa). "
         "Backlog initial, pas une spécification exhaustive.")

# Besoins et objectifs repris de la note de cadrage (parties 01 et 02) + la condition du commanditaire (annexe, 15/12)
REFS = [
    ("B1", "Être sûr de son choix avant d'acheter : se projeter chez soi", "Note, partie 01 (besoin réel)"),
    ("B2", "S'équiper sans voiture : venir et repartir", "Note, partie 01 (problème : l'accès s'ajoute au prix)"),
    ("B3", "S'équiper vite avec un budget serré", "Note, partie 01"),
    ("B4", "S'inspirer et rencontrer la marque : café, coworking, événements, ateliers", "Note, partie 01 (demande initiale)"),
    ("O1", "Business : ×2 nouveaux clients 18-25 ans par Compact et par an", "Note, partie 02"),
    ("O2", "Marketing : 1 nouveau client 18-25 ans sur 4 arrive par la campagne", "Note, partie 02 (KPI : codes de campagne)"),
    ("O3", "Expérience : 85 % des 18-25 ans satisfaits", "Note, partie 02 (KPI : questionnaire dans l'appli)"),
    ("O4", "Notoriété : 2 contenus sur 3 publiés par d'autres qu'IKEA", "Note, parties 02 et 04 (système de viralité)"),
    ("C1", "Accord sur les données (RGPD) avant toute mesure", "Note, partie 06 + annexe (condition du commanditaire, 15/12)"),
]

PRIO = {
    "Must": "Sans elle, le pilote ne prouve rien (KPI non mesurable), ou c'est une condition du commanditaire, ou le cœur de la proposition validée.",
    "Should": "Forte valeur pour la cible, mais le pilote peut démarrer sans, ou un service IKEA existant sert de repli.",
    "Could": "Sert l'inspiration et la notoriété ; effort d'organisation, intérêt à tester en 2027 avant de l'industrialiser.",
    "Won't": "Écarté par la note de cadrage (périmètre exclu ou arbitrage).",
}

# F = fonctionnalité ; us = liste de (user story, critère d'acceptation)
F = [
    dict(id="F01", qui="Eliott", nom="Pièce projetée au sol (garder / remplacer)", refs="B1 · O1 · O3", prio="Must", valeur="Forte", effort="Fort",
         us=[("En tant que jeune qui s'installe, je veux voir ma pièce projetée au sol à taille réelle, avec mes meubles actuels, afin de vérifier que les nouveaux meubles y rentrent avant d'acheter.",
              "Étant donné que j'ai scanné ma pièce avec IKEA Kreativ, quand je saisis mon code au poste de projection, alors ma pièce s'affiche au sol à l'échelle 1, avec les meubles du scan à leur place."),
             ("En tant que jeune qui s'installe, je veux choisir pour chaque meuble « garder » ou « remplacer » afin de composer ma pièce avec des articles IKEA.",
              "Étant donné que ma pièce est projetée, quand je choisis « remplacer » sur un meuble puis un article IKEA, alors l'article apparaît à sa place, à ses dimensions réelles, et s'ajoute à ma sélection.")],
         a11y="Perceptible : les dimensions et le nom de chaque meuble sont aussi écrits sur l'écran de commande, l'information ne passe pas que par l'image au sol (WCAG 1.1.1). Utilisable : toutes les commandes du poste marchent au clavier ou depuis l'appli, sans geste au sol (WCAG 2.1.1) ; boutons tactiles d'au moins 24 × 24 px (WCAG 2.5.8).",
         why="Brique digitale 2030 validée le 14/12 et arbitrage n° 2 de la note (pièce projetée plutôt que réalité augmentée seule). Sans elle, la proposition n'existe plus. Effort fort (matériel, prestataire), mais payé par IKEA.",
         manque="Passage du scan Kreativ vers la projection : faisabilité technique non vérifiée. Usage réel à tester avec le prototype en 2027."),
    dict(id="F02", qui="Loris", nom="Prix livré chez soi", refs="B1 · B3 · O1", prio="Must", valeur="Forte", effort="Moyen",
         us=[("En tant que jeune au budget serré, je veux connaître le prix total livré chez moi avant de valider afin de décider sans mauvaise surprise.",
              "Étant donné que j'ai ajouté des articles à ma sélection, quand j'indique mon code postal, alors le total des meubles, le prix de livraison, la reprise déduite (s'il y en a une) et le total final s'affichent sur des lignes séparées, avant la validation.")],
         a11y="Compréhensible : chaque montant a un libellé écrit (« Livraison », « Reprise déduite », « Total »), jamais un simple code couleur (WCAG 1.4.1). Perceptible : le récapitulatif reste lisible à 200 % de zoom (WCAG 1.4.4) et est lu correctement par un lecteur d'écran dans l'appli (WCAG 4.1.2).",
         why="Inclus dans le périmètre du pilote avec la pièce projetée (« le prix livré chez soi »). Répond au budget serré (B3). Sans prix final, la projection donne envie mais ne fait pas acheter.",
         manque="Tarifs de livraison au départ des 3 Compact : à relever."),
    dict(id="F03", qui="Loris", nom="Venir sans voiture : itinéraire bus et tram", refs="B2 · O1", prio="Must", valeur="Forte", effort="Faible",
         us=[("En tant que jeune sans voiture, je veux voir sur la page du Compact les lignes de bus et de tram depuis la gare et le campus afin de savoir comment venir.",
              "Étant donné que je suis sur la page d'un Compact (site ou appli), quand j'ouvre « Venir sans voiture », alors je vois les lignes, l'arrêt le plus proche, le temps de marche jusqu'à l'entrée et un lien vers les horaires officiels du réseau.")],
         a11y="Perceptible : si un plan est affiché, l'itinéraire est aussi donné en texte (WCAG 1.1.1) ; contraste du texte d'au moins 4,5:1 (WCAG 1.4.3). Compréhensible : le lien dit où il mène, par exemple « Horaires de la ligne E20 (Irigo) » et pas « cliquez ici » (WCAG 2.4.4).",
         why="Demande explicite du commanditaire le 14/12 (« nos pages magasin n'en parlent pas aujourd'hui ») et prévention du risque « le Compact reste jugé trop loin ». Valeur forte, effort faible : les horaires sont en données ouvertes (transport.data.gouv.fr).",
         manque="Le frein « accès » reste une hypothèse à vérifier en entretien (note, partie 01)."),
    dict(id="F04", qui="Eliott", nom="Repartir sans voiture : point relais et location d'utilitaire", refs="B2 · O3", prio="Should", valeur="Forte", effort="Moyen",
         us=[("En tant que jeune sans voiture, je veux faire livrer mes achats dans un point relais proche de chez moi afin de ne pas les porter dans le bus.",
              "Étant donné que je valide mon panier, quand je choisis « Point relais », alors je vois les points relais proches de mon adresse, avec pour chacun le prix et la date de mise à disposition estimée."),
             ("En tant que jeune sans voiture, je veux réserver un utilitaire au Compact afin de ramener moi-même un gros meuble.",
              "Étant donné qu'un utilitaire est libre sur le créneau choisi, quand je confirme la réservation, alors je reçois le prix, l'heure de prise et l'heure de retour.")],
         a11y="Compréhensible : chaque champ du formulaire (adresse, créneau) a une étiquette visible (WCAG 3.3.2) ; une erreur indique le champ et la correction attendue (WCAG 3.3.1). Utilisable : tout le parcours de réservation se fait au clavier (WCAG 2.1.1).",
         why="Complète F03 : venir sans voiture ne suffit pas si l'on ne peut pas repartir avec ses meubles. Should et pas Must : la livraison à domicile existe déjà et sert de repli au lancement.",
         manque="Offres de point relais et de location d'utilitaire déjà proposées par IKEA dans les 3 Compact : à vérifier avant de concevoir."),
    dict(id="F05", qui="Loris", nom="Reprise immédiate déduite du panier", refs="B3 · O1", prio="Should", valeur="Forte", effort="Fort",
         us=[("En tant que jeune qui change de logement, je veux faire reprendre un meuble IKEA et voir le montant déduit de mon panier afin de payer moins mon nouvel achat.",
              "Étant donné que mon meuble a passé le contrôle qualité en caisse, quand le vendeur valide la reprise, alors le montant apparaît sur une ligne « Reprise » déduite du total à payer."),
             ("En tant que vendeur IKEA, je veux une grille de contrôle qualité afin de fixer le montant de reprise de la même façon pour tous les clients.",
              "Étant donné qu'un client présente un meuble, quand je renseigne son modèle et son état, alors le montant proposé suit la grille de rachat IKEA ; en cas de refus, le motif s'affiche.")],
         a11y="Compréhensible : le motif d'un refus de reprise est écrit en langage clair sur l'écran et sur le ticket (WCAG 3.3.1). Perceptible : montants en texte, contraste d'au moins 4,5:1 (WCAG 1.4.3).",
         why="Répond au budget serré : la moitié des 17-28 ans s'est mise à l'occasion (note, source [3]). Should : effort fort (contrôle en caisse, stockage) et le rachat contre bon d'achat existe déjà (note, source [10]) comme repli.",
         manque="Grille de rachat IKEA et place de stockage dans un Compact de petite surface : à obtenir d'IKEA."),
    dict(id="F06", qui="Loris", nom="Kit premier appart / coloc", refs="B3 · B1 · O1", prio="Should", valeur="Moyenne", effort="Faible",
         us=[("En tant que jeune qui emménage pour la première fois, je veux un kit prêt avec l'essentiel d'une première pièce afin de m'équiper en un seul achat.",
              "Étant donné que je consulte le kit, quand j'ouvre sa fiche, alors je vois la liste des articles, le prix du kit et le prix des mêmes articles achetés séparément."),
             ("En tant que colocataire, je veux retirer du kit les articles que j'ai déjà afin de ne payer que ce qui me manque.",
              "Étant donné que je suis sur la fiche du kit, quand je retire un article, alors il disparaît de la liste et le prix total se met à jour.")],
         a11y="Perceptible : chaque photo d'article a une alternative textuelle (nom et usage) (WCAG 1.1.1) ; la composition du kit est une vraie liste, lue comme telle par un lecteur d'écran (WCAG 1.3.1).",
         why="Vise directement la cible prioritaire (premier emménagement). Effort faible : assemblage d'articles existants.",
         manque="Composition et prix du kit : à chiffrer avec IKEA (note, budget)."),
    dict(id="F07", qui="Loris", nom="Avantage étudiant", refs="B3 · O1", prio="Could", valeur="Moyenne", effort="Moyen",
         us=[("En tant qu'étudiant, je veux activer mon avantage étudiant dans mon compte IKEA Family afin d'en profiter en caisse.",
              "Étant donné que mon justificatif a été accepté, quand je passe en caisse avec mon compte, alors l'avantage est appliqué et apparaît sur le ticket.")],
         a11y="Compréhensible : les formats de justificatif acceptés sont indiqués avant l'envoi (WCAG 3.3.2) ; un refus dit pourquoi et quoi faire (WCAG 3.3.1).",
         why="Utile pour le budget, mais tous les 18-25 ans ne sont pas étudiants, et le montant comme les règles restent à définir avec IKEA. Collecte d'un justificatif = donnée personnelle de plus (C1).",
         manque="Nature et montant de l'avantage : à chiffrer avec IKEA (note, budget)."),
    dict(id="F08", qui="Tobias", nom="Coworking sur réservation, meubles d'exposition à vendre", refs="B4 · O1 · O3", prio="Should", valeur="Forte", effort="Moyen",
         us=[("En tant que jeune qui étudie ou travaille à distance, je veux réserver une place au coworking du Compact afin d'être sûr d'en avoir une.",
              "Étant donné que je suis connecté à IKEA Family, quand je choisis un créneau libre, alors je reçois une confirmation avec la date, l'heure et le numéro de place."),
             ("En tant que client du coworking, je veux connaître le prix réduit du meuble sur lequel je travaille afin de pouvoir l'acheter.",
              "Étant donné que je suis installé à une place, quand je scanne l'étiquette du meuble, alors s'affichent son prix réduit, son état et le moyen de l'acheter.")],
         a11y="Perceptible : un créneau complet est signalé par un mot (« Complet »), pas seulement par une couleur (WCAG 1.4.1) ; la référence du meuble est aussi écrite sur l'étiquette pour qui ne peut pas scanner. Utilisable : choix du créneau au clavier (WCAG 2.1.1).",
         why="Demande initiale du commanditaire (coffee shop coworking). La réservation via IKEA Family est la mesure prévue dans la note contre le risque « le coworking occupe la place sans faire acheter ». Le café lui-même relève de l'aménagement, pas du backlog.",
         manque="Nombre de places possible sur la petite surface d'un Compact (3 500 m² à Angers) : à arbitrer avec IKEA."),
    dict(id="F09", qui="Tobias", nom="Inscription aux DJ sets et aux ateliers de personnalisation", refs="B4 · O4", prio="Could", valeur="Moyenne", effort="Moyen",
         us=[("En tant que jeune, je veux m'inscrire à un DJ set au Compact afin d'être sûr d'entrer.",
              "Étant donné qu'il reste des places, quand je valide mon inscription, alors je reçois une confirmation avec la date, l'heure d'entrée (après la fermeture) et l'accès ; s'il n'y en a plus, le message « Complet » s'affiche."),
             ("En tant que jeune, je veux réserver une place à l'atelier de personnalisation afin de repartir avec un meuble à mon goût.",
              "Étant donné que je choisis un atelier, quand je confirme, alors je vois ce qu'il faut apporter, le prix et l'heure, et je reçois un rappel la veille.")],
         a11y="Robuste : la confirmation d'inscription est annoncée par les lecteurs d'écran sans changer de page (WCAG 4.1.3). Compréhensible : étiquettes visibles sur chaque champ (WCAG 3.3.2). Les visuels de l'événement ont une alternative textuelle (WCAG 1.1.1).",
         why="Deux des 4 moments filmables du système de viralité, et une réponse à la demande initiale. Could : effort d'organisation à chaque Compact et risque « les événements gênent ou ratent la cible » ; à tester en 2027.",
         manque="Accord du centre commercial pour les soirées après la fermeture."),
    dict(id="F10", qui="Tobias", nom="Code de campagne par canal, relevé en caisse", refs="O2 · O1", prio="Must", valeur="Forte", effort="Faible",
         us=[("En tant que responsable du pilote, je veux relever en caisse le code de campagne de chaque nouveau client de 18 à 25 ans afin de savoir quel canal l'a fait venir.",
              "Étant donné qu'un client présente un code, quand le vendeur le scanne ou le saisit, alors la vente est rattachée au canal (TikTok, X, Instagram) et apparaît dans le relevé mensuel."),
             ("En tant que jeune qui a vu un contenu de la campagne, je veux retrouver mon code facilement dans l'appli afin de le présenter en caisse.",
              "Étant donné que j'ai ouvert un lien de la campagne, quand j'arrive en caisse, alors le code est visible dans mon compte, en QR code et en texte.")],
         a11y="Perceptible : le code existe en texte, pas seulement en QR code, avec un contraste d'au moins 4,5:1 (WCAG 1.1.1, 1.4.3). Utilisable : on peut l'afficher sans geste complexe, en un appui.",
         why="Sans code, le KPI marketing (25 %) n'est pas mesurable et le bilan chiffré exigé fin 2028 est impossible. Valeur forte, effort faible.",
         manque="Ce que le code apporte au jeune reste à définir : sans contrepartie, peu de jeunes le présenteront et le KPI sera sous-estimé."),
    dict(id="F11", qui="Tobias", nom="Questionnaire de satisfaction dans l'appli", refs="O3 · B2", prio="Must", valeur="Forte", effort="Faible",
         us=[("En tant que client de 18 à 25 ans, je veux noter mon passage au Compact en moins d'une minute afin de dire ce qui a marché ou non.",
              "Étant donné que j'ai acheté dans un Compact, quand j'ouvre la notification reçue après l'achat, alors je peux donner une note de 1 à 5, répondre à « Comment êtes-vous venu ? » et laisser un commentaire facultatif ; l'envoi est confirmé à l'écran.")],
         a11y="Perceptible : chaque note a un libellé écrit (« 1 sur 5 : pas du tout satisfait »…), pas seulement des étoiles (WCAG 1.1.1, 4.1.2). Utilisable : réponse possible au clavier (WCAG 2.1.1). Robuste : la confirmation d'envoi est annoncée aux lecteurs d'écran (WCAG 4.1.3).",
         why="Seule source du KPI expérience (85 %). La question sur le trajet sert aussi la prévention du risque « Compact jugé trop loin ». Valeur forte, effort faible.",
         manque="Durée du questionnaire « moins d'une minute » = choix d'équipe, à tester."),
    dict(id="F12", qui="Eliott", nom="Consentement aux données (RGPD)", refs="C1 · O1 · O2 · O3", prio="Must", valeur="Forte", effort="Faible",
         us=[("En tant que jeune, je veux accepter ou refuser séparément le scan de mon logement, l'usage de mon âge et le suivi de mon code afin de garder la main sur mes données.",
              "Étant donné que je lance un scan ou que je crée mon compte, quand l'écran de consentement s'affiche, alors chaque usage a sa propre case, décochée par défaut, et je peux continuer en refusant ; un lien indique combien de temps les données sont gardées.")],
         a11y="Compréhensible : chaque case a une étiquette en langage clair, sans jargon juridique (WCAG 3.3.2). Utilisable : l'ordre de tabulation suit l'ordre de lecture (WCAG 2.4.3) et tout se fait au clavier (WCAG 2.1.1).",
         why="Condition posée par le commanditaire le 15/12 : « un accord sur les données (RGPD) avant toute mesure ». Le scan du logement, l'âge et les codes sont des données personnelles (note, contraintes).",
         manque="Durée de conservation et responsable des données : à fixer avec IKEA (accord sur les données dès 2027)."),
    dict(id="F13", qui="Tobias", nom="Récupérer la vidéo de son moment", refs="O4 · B4", prio="Should", valeur="Forte", effort="Moyen",
         us=[("En tant que jeune qui vient de voir sa pièce projetée, je veux récupérer une courte vidéo du moment sur mon téléphone afin de la partager si j'en ai envie.",
              "Étant donné que la projection est terminée, quand je scanne le QR code du poste, alors la vidéo se télécharge sur mon téléphone, sans création de compte et sans aucune récompense proposée en échange d'un post.")],
         a11y="Perceptible : le QR code est doublé d'un lien court écrit lisiblement (contraste d'au moins 4,5:1, WCAG 1.4.3) pour qui ne peut pas scanner. Si la vidéo contient de la parole, elle est sous-titrée (WCAG 1.2.2).",
         why="Premier maillon du système de viralité (objectif notoriété) : le moment le plus fort, la pièce projetée, devient facile à partager. Le jeune poste par envie, sans récompense (note, partie 04).",
         manque="Envie de filmer à tester en 2027 (« est-ce que vous le filmeriez ? »). Droit à l'image des autres clients présents dans le champ : règle à définir."),
    dict(id="F14", qui="Eliott", nom="Repost des contenus des jeunes, avec leur accord", refs="O4", prio="Should", valeur="Forte", effort="Faible",
         us=[("En tant que créateur d'un contenu filmé dans un Compact, je veux qu'IKEA me demande mon accord avant de reposter ma vidéo afin de garder le contrôle sur mon image.",
              "Étant donné qu'IKEA veut reposter un contenu, quand il envoie la demande au créateur, alors le repost n'est publié qu'après un accord écrit et le créateur est cité dans la publication.")],
         a11y="Perceptible : le repost est sous-titré quand il contient de la parole (WCAG 1.2.2) ; la légende décrit en texte ce que montre la vidéo (WCAG 1.1.1).",
         why="Étape 3 du système de viralité : « IKEA reposte les meilleurs contenus des jeunes plutôt que de produire les siens ». L'accord écrit protège du risque juridique sur le droit à l'image. Effort faible.",
         manque="Processus de demande d'accord (message privé, formulaire) : à définir avec l'équipe réseaux sociaux d'IKEA."),
    dict(id="F15", qui="Eliott", nom="Faux produits à trouver en rayon", refs="O4 · B4", prio="Could", valeur="Moyenne", effort="Faible",
         us=[("En tant que visiteur, je veux trouver les faux produits aux noms décalés en rayon afin de m'amuser et de les filmer.",
              "Étant donné qu'un faux produit est en rayon, quand je scanne son étiquette, alors une page explique la blague et renvoie vers le vrai produit et son prix.")],
         a11y="Perceptible : l'étiquette est lisible (texte en contraste d'au moins 4,5:1) et la page liée donne une alternative textuelle à chaque image (WCAG 1.4.3, 1.1.1).",
         why="Un des 4 moments filmables et lien avec la campagne décalée (carrousel des faux produits). Could : utile à la notoriété, pas indispensable à la preuve chiffrée de 2028.",
         manque="Humour à tester en groupes tests en 2027 (risque « l'humour est mal reçu »)."),
]

POINTS = {"Faible": 1, "Moyen": 2, "Fort": 3}
EQUIPE = [
    ("Loris", "PO : pilote le backlog, porte les risques « accès » et « reprise » (note, partie 07)"),
    ("Eliott", "Études et données : porte les risques « projection » et « données » (note, partie 07)"),
    ("Tobias", "Création et campagne : porte les risques « humour », « coworking », « boucle » et « événements » (note, partie 07)"),
]
REGLE_REPARTITION = ("Points d'effort par user story : faible = 1, moyen = 2, fort = 3 (convention d'équipe). Chacun a 13 points sur 39, soit 33 %, "
                     "et la même part de priorités : 2 Must, 2 Should, 1 Could. Les fonctionnalités suivent les rôles du tableau de pilotage "
                     "et les responsables de risques de la note de cadrage. Le responsable conçoit la fonctionnalité, rédige sa spécification détaillée "
                     "et la défend aux séances 05 et 06 ; les deux autres la relisent.")


def points(f):
    return POINTS[f["effort"]] * len(f["us"])


def repartition():
    total = sum(points(f) for f in F)
    out = []
    for nom, role in EQUIPE:
        mes = [f for f in F if f["qui"] == nom]
        pts = sum(points(f) for f in mes)
        prios = {p: sum(1 for f in mes if f["prio"] == p) for p in ("Must", "Should", "Could")}
        out.append(dict(nom=nom, role=role, f=mes, us=sum(len(f["us"]) for f in mes), pts=pts,
                        part=round(100 * pts / total), prios=prios))
    return out, total


WONT = [
    ("Livraison en vélo cargo en 2 h", "Retirée le 14/12 : les 3 Compact sont à 6-8 km de la mairie et IKEA France n'a pas de service actif (note, partie 03)."),
    ("Nouvelle appli IKEA ou refonte de l'appli", "Exclu : on s'appuie sur IKEA Kreativ et l'appli existante (note, partie 03)."),
    ("Fonctionnalités pour les grands IKEA de périphérie", "Exclu : arbitrage n° 1, on se concentre sur les Compact desservis en transports (note, partie 05)."),
    ("Réalité augmentée seule sur téléphone", "Arbitrage n° 2 : 87 % des acheteurs de meubles l'évitent (note, source [15])."),
    ("Récompense contre un post (concours, réduction)", "Contraire au système de viralité : le contenu reste authentique parce que rien ne l'achète (note, partie 04)."),
]

HYPOTHESES = [
    ("Hypothèse", "Le frein « accès » pèse autant que le prix (F03, F04) : à vérifier en entretien en 2027."),
    ("Hypothèse", "Les jeunes ont envie de filmer les moments du Compact (F09, F13, F15) : à tester en 2027."),
    ("Hypothèse", "IKEA partage l'âge, les premiers achats et les tickets (F10, F11) : accord à obtenir en 2027."),
    ("Hypothèse", "Les personas (Léa) sont des profils de travail, pas issus d'entretiens."),
    ("Info manquante", "Faisabilité du passage scan Kreativ → projection au sol (F01)."),
    ("Info manquante", "Contrepartie du code de campagne pour le jeune (F10)."),
    ("Info manquante", "Tarifs de livraison, points relais et location d'utilitaire existants dans les 3 Compact (F02, F04)."),
    ("Info manquante", "Grille de rachat IKEA et stockage des meubles repris (F05)."),
    ("Info manquante", "Composition et prix du kit, montant de l'avantage étudiant (F06, F07)."),
    ("Info manquante", "Durée de conservation des données et règle de droit à l'image en magasin (F12, F13)."),
]

SOURCES = [
    "Équipe IKÉASTRE, Note de cadrage V1, 15/12/2026 — dépôt, 15 Note de cadrage/Note de cadrage IKEA.pdf (besoins, objectifs, périmètre, arbitrages, risques et sources [3], [10], [15] citées ici)",
    "M. Touren (Ynov), Séance 04 « Rédiger les spécifications fonctionnelles », 17/12/2026 — support de cours (méthode, format Étant donné / Quand / Alors, MoSCoW, POUR)",
    "W3C, Web Content Accessibility Guidelines (WCAG) 2.2, recommandation du 05/10/2023 — https://www.w3.org/TR/WCAG22/",
    "DINUM, Référentiel général d'amélioration de l'accessibilité (RGAA) 4.1.2 — https://accessibilite.numerique.gouv.fr/",
]


def us_id(f, k):
    return f"{f['id']}.{k}"


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    BLEU, JAUNE = "0058A3", "FFDA1A"
    COUL = {"Must": "FFDA1A", "Should": "D6E6F5", "Could": "EEEEEE", "Won't": "F4D6D6"}
    base = Font(name="Noto Sans", size=10)
    gras = Font(name="Noto Sans", size=10, bold=True)
    wrap = Alignment(wrap_text=True, vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))

    def entete(ws, r, cols):
        for i, (t, w) in enumerate(cols, 1):
            c = ws.cell(r, i, t)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
            c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
            ws.column_dimensions[get_column_letter(i)].width = w

    wb = Workbook()
    ws = wb.active
    ws.title = "Backlog"
    ws["A1"] = "Backlog fonctionnel initial · IKÉASTRE (partie 04)"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    ws["A2"] = INTRO
    ws["A2"].font = Font(name="Noto Sans", size=10, color="484848")
    cols = [("ID", 7), ("Fonctionnalité", 26), ("Besoin / objectif (note de cadrage)", 16), ("US", 7), ("User story", 48),
            ("Critère d'acceptation (Étant donné que / Quand / Alors)", 52), ("Critère d'accessibilité (POUR, WCAG 2.2 / RGAA)", 52),
            ("Priorité MoSCoW", 11), ("Valeur", 9), ("Effort", 9), ("Responsable", 12), ("Points", 8), ("Justification de la priorité", 48), ("Hypothèse / info manquante", 40)]
    r = 4
    entete(ws, r, cols)
    for f in F:
        for k, (us, ca) in enumerate(f["us"], 1):
            r += 1
            vals = [f["id"], f["nom"], f["refs"], us_id(f, k), us, ca, f["a11y"], f["prio"], f["valeur"], f["effort"], f["qui"], POINTS[f["effort"]], f["why"], f["manque"]]
            for i, v in enumerate(vals, 1):
                c = ws.cell(r, i, v)
                c.font, c.alignment, c.border = base, wrap, filet
            ws.cell(r, 1).font = gras
            ws.cell(r, 2).font = Font(name="Noto Sans", size=10, bold=True, color=BLEU)
            ws.cell(r, 8).font = gras
            ws.cell(r, 8).fill = PatternFill("solid", fgColor=COUL[f["prio"]])
    ws.freeze_panes = ws.cell(5, 3)
    ws.auto_filter.ref = f"A4:N{r}"

    w = wb.create_sheet("Répartition")
    entete(w, 1, [("Membre", 12), ("Rôle", 60), ("Fonctionnalités", 60), ("User stories", 12), ("Points", 9), ("Part", 8), ("Must / Should / Could", 18)])
    rep, total = repartition()
    for i, m in enumerate(rep, 2):
        vals = [m["nom"], m["role"], " · ".join(f'{f["id"]} {f["nom"]}' for f in m["f"]), m["us"], m["pts"], f'{m["part"]} %',
                f'{m["prios"]["Must"]} / {m["prios"]["Should"]} / {m["prios"]["Could"]}']
        for j, v in enumerate(vals, 1):
            c = w.cell(i, j, v)
            c.font, c.alignment = base, wrap
        w.cell(i, 1).font = gras
    w.cell(6, 1, "Total").font = gras
    w.cell(6, 5, total).font = gras
    w.cell(8, 1, REGLE_REPARTITION).font = base

    w = wb.create_sheet("Won't (pas cette fois)")
    entete(w, 1, [("Fonctionnalité écartée", 40), ("Raison (note de cadrage)", 100)])
    for i, (a, b) in enumerate(WONT, 2):
        w.cell(i, 1, a).font = gras
        w.cell(i, 2, b).font = base
        for j in (1, 2):
            w.cell(i, j).alignment = wrap

    w = wb.create_sheet("Priorisation")
    entete(w, 1, [("Priorité", 12), ("Règle appliquée", 110)])
    for i, (p, t) in enumerate(PRIO.items(), 2):
        w.cell(i, 1, p).font = gras
        w.cell(i, 1).fill = PatternFill("solid", fgColor=COUL[p])
        w.cell(i, 2, t).font = base
    w.cell(7, 1, "Valeur / effort en complément : à priorité égale, on conçoit d'abord valeur forte + effort faible.").font = base

    w = wb.create_sheet("Traçabilité")
    entete(w, 1, [("Réf.", 6), ("Besoin / objectif", 52), ("Où dans la note", 40)] + [(f["id"], 6) for f in F])
    for i, (rid, txt, ou) in enumerate(REFS, 2):
        w.cell(i, 1, rid).font = gras
        w.cell(i, 2, txt).font = base
        w.cell(i, 3, ou).font = base
        for j, f in enumerate(F, 4):
            if rid in f["refs"]:
                c = w.cell(i, j, "●")
                c.font = Font(name="Noto Sans", size=10, bold=True, color=BLEU)
                c.alignment = Alignment(horizontal="center")

    w = wb.create_sheet("Hypothèses et manques")
    entete(w, 1, [("Type", 16), ("Détail", 110)])
    for i, (t, d) in enumerate(HYPOTHESES, 2):
        w.cell(i, 1, t).font = gras
        w.cell(i, 2, d).font = base

    w = wb.create_sheet("Sources")
    w.column_dimensions["A"].width = 6
    w.column_dimensions["B"].width = 150
    for i, s in enumerate(SOURCES, 1):
        w.cell(i, 1, f"[{i}]").font = gras
        w.cell(i, 2, s).font = base

    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


CSS = """
:root{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;--bleu:#0058a3;--jaune:#ffda1a;--rouge:#c8102e}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;font-size:8.6px;line-height:1.38;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 landscape;margin:8mm 9mm 9mm}
.page{background:#fff;max-width:1180px;margin:20px auto;padding:0 0 18px}
@media print{body{background:#fff}.page{margin:0;max-width:none}}
.topbar{height:24px;background:var(--noir);color:#fff;font-size:9.5px;display:flex;align-items:center;justify-content:space-between;padding:0 18px}
.topbar .ctr{display:flex;align-items:center;gap:7px}.topbar .ctr::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--jaune)}
.nav{display:flex;align-items:center;gap:18px;padding:10px 18px 2px}
.nav img{height:22px}.crumbs{font-size:10.5px;color:var(--gris)}.crumbs b{color:var(--noir)}
.intro{padding:4px 18px 6px}
.eyebrow{color:var(--bleu);font-weight:700;font-size:10.5px}
h1{font-size:22px;font-weight:800;letter-spacing:-.4px;margin:2px 0 4px;line-height:1.15}
.lead{font-size:10px;color:var(--gris);max-width:1050px}
section{padding:9px 18px 0}
h2{font-size:12.5px;font-weight:800;margin-bottom:5px;display:flex;align-items:center;gap:7px;break-after:avoid}
h2 .n{background:var(--jaune);color:var(--noir);font-size:9px;padding:1px 6px;border-radius:3px}
.cols{display:grid;grid-template-columns:1.25fr 1fr;gap:12px}
.regles{display:grid;grid-template-columns:repeat(4,1fr);gap:6px}
.regle{border:1px solid var(--filet);border-radius:5px;padding:6px 8px}
.regle b{display:block;font-size:9.5px;margin-bottom:2px}
table{width:100%;border-collapse:collapse;margin:2px 0}
thead{display:table-header-group}
tr{break-inside:avoid}
th{background:var(--bleu);color:#fff;text-align:left;padding:4px 5px;font-weight:700;font-size:8.4px;vertical-align:bottom}
td{border-bottom:1px solid var(--filet);padding:4px 5px;vertical-align:top}
tr.f td{border-top:2px solid var(--noir)}
td.id{font-weight:800;white-space:nowrap}
td.nom{font-weight:700;color:var(--bleu);font-size:9px}
td.nom small{display:block;color:var(--doux);font-weight:600;font-size:7.8px;margin-top:2px}
.us{display:block;font-weight:700;color:var(--doux);font-size:7.6px}
td.ca{background:var(--fond)}
.p{display:inline-block;font-weight:800;font-size:8.2px;padding:1px 6px;border-radius:3px}
.p.Must{background:var(--jaune)}.p.Should{background:#d6e6f5;color:var(--bleu)}.p.Could{background:#eee}.p.Wont{background:#f4d6d6;color:var(--rouge)}
.qui{display:inline-block;margin-top:4px;background:var(--noir);color:#fff;font-weight:700;font-size:7.8px;padding:1px 6px;border-radius:9px}
.rep{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;break-inside:avoid}
.membre{border:1px solid var(--filet);border-radius:5px;padding:7px 9px}
.membre .tete{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--bleu);padding-bottom:3px;margin-bottom:3px}
.membre .tete b{font-size:11px}.membre .pc{background:var(--jaune);font-weight:800;font-size:10px;padding:1px 7px;border-radius:3px}
.membre .role{color:var(--doux);font-size:7.9px;margin-bottom:3px}
.membre ul{list-style:none}.membre li{padding:2px 0;border-bottom:1px dotted var(--filet)}.membre li i{color:var(--doux);font-style:normal;float:right}
.membre .bilan{margin-top:4px;font-size:8px}
.ve{display:block;color:var(--doux);font-size:7.6px;margin-top:3px;white-space:nowrap}
.manque{display:block;margin-top:3px;color:var(--rouge);font-size:7.8px}
.manque::before{content:"À vérifier · ";font-weight:800}
.trace td,.trace th{text-align:center;padding:3px 3px}
.trace td.l,.trace th.l{text-align:left}
.trace td.o{color:var(--bleu);font-weight:800}
ul.h{padding-left:12px;columns:2;column-gap:18px}ul.h li{margin:1.5px 0;break-inside:avoid}
ul.h b{color:var(--rouge)}
.sources{padding:9px 18px 0;font-size:7.8px;color:var(--gris);line-height:1.45}
.sources a{color:var(--bleu);text-decoration:none}
.sign{margin:9px 18px 0;display:flex;justify-content:space-between;gap:12px;border-top:2px solid var(--noir);padding-top:6px;font-size:8.6px}
.sign b{font-size:9.6px}
"""


def lien(t):
    if " — http" in t:
        a, u = t.split(" — ", 1)
        return f'{html.escape(a)} — <a href="{html.escape(u)}">{html.escape(u)}</a>'
    return html.escape(t)


def page():
    e = html.escape
    lignes = []
    for f in F:
        n = len(f["us"])
        pc = f["prio"].replace("'", "")
        for k, (us, ca) in enumerate(f["us"], 1):
            row = '<tr class="f">' if k == 1 else "<tr>"
            if k == 1:
                row += (f'<td class="id" rowspan="{n}">{f["id"]}</td>'
                        f'<td class="nom" rowspan="{n}">{e(f["nom"])}<small>{e(f["refs"])}</small></td>')
            row += f'<td><span class="us">{us_id(f, k)}</span>{e(us)}</td><td class="ca">{e(ca)}</td>'
            if k == 1:
                row += (f'<td rowspan="{n}">{e(f["a11y"])}</td>'
                        f'<td rowspan="{n}"><span class="p {pc}">{e(f["prio"])}</span>'
                        f'<span class="ve">Valeur {f["valeur"].lower()} · effort {f["effort"].lower()}</span>'
                        f'<span class="qui">{f["qui"]}</span></td>'
                        f'<td rowspan="{n}">{e(f["why"])}<span class="manque">{e(f["manque"])}</span></td>')
            lignes.append(row + "</tr>")
    compte = {p: sum(1 for f in F if f["prio"] == p) for p in ("Must", "Should", "Could")}
    regles = "".join(f'<div class="regle"><b><span class="p {p.replace(chr(39), "")}">{p}</span>'
                     f'{" · " + str(compte[p]) + " fonctionnalités" if p in compte else " · " + str(len(WONT))}</b>{e(t)}</div>'
                     for p, t in PRIO.items())
    rep, total = repartition()
    repart = "".join(f'<div class="membre"><div class="tete"><b>{m["nom"]}</b><span class="pc">{m["part"]} %</span></div>'
                     f'<p class="role">{e(m["role"])}</p><ul>'
                     + "".join(f'<li><b>{f["id"]}</b> {e(f["nom"])} <span class="p {f["prio"]}">{f["prio"]}</span> <i>{points(f)} pt</i></li>' for f in m["f"])
                     + f'</ul><p class="bilan">{len(m["f"])} fonctionnalités · {m["us"]} user stories · <b>{m["pts"]} points sur {total}</b> · '
                     f'{m["prios"]["Must"]} Must, {m["prios"]["Should"]} Should, {m["prios"]["Could"]} Could</p></div>' for m in rep)
    wont = "".join(f"<tr><td><b>{e(a)}</b></td><td>{e(b)}</td></tr>" for a, b in WONT)
    trace_h = "".join(f"<th>{f['id']}</th>" for f in F)
    trace = "".join(f'<tr><td class="l"><b>{rid}</b> {e(txt)}</td>'
                    + "".join(f'<td class="o">{"●" if rid in f["refs"] else ""}</td>' for f in F) + "</tr>"
                    for rid, txt, _ in REFS)
    hyp = "".join(f"<li><b>{e(t)} :</b> {e(d)}</li>" for t, d in HYPOTHESES)
    srcs = "<br>".join(f"<b>[{i}]</b> {lien(s)}" for i, s in enumerate(SOURCES, 1))
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{NOM} · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span><span>Cadrage stratégique & roadmap · séance 04 · 17/12/2026</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>Backlog fonctionnel</b></span></div>
<div class="intro"><div class="eyebrow">Partie 04 · Spécifications fonctionnelles</div>
<h1>15 fonctionnalités pour faire des IKEA Compact le réflexe des 18-25 ans.</h1>
<p class="lead">{e(INTRO)}</p></div>
<section><h2><span class="n">1</span>Méthode de priorisation : MoSCoW, départagée par valeur / effort</h2>
<div class="regles">{regles}</div>
<p style="margin-top:4px;color:var(--gris)">La note de cadrage teste toutes les actions ensemble dans le pilote 2028. La priorité ne retire donc rien du pilote : elle fixe l'ordre de conception en 2027 et ce que l'on reporte en premier en cas de retard.</p></section>
<section><h2><span class="n">2</span>Backlog initial</h2>
<table><thead><tr><th style="width:3.5%">ID</th><th style="width:10%">Fonctionnalité<br>et lien au cadrage</th><th style="width:19%">User story</th>
<th style="width:19%">Critère d'acceptation</th><th style="width:19%">Critère d'accessibilité (POUR)</th><th style="width:7%">Priorité<br>et responsable</th><th>Justification</th></tr></thead>
<tbody>{''.join(lignes)}</tbody></table></section>
<section><h2><span class="n">3</span>Répartition des tâches : un tiers chacun</h2>
<div class="rep">{repart}</div><p style="margin-top:4px;color:var(--gris)">{e(REGLE_REPARTITION)}</p></section>
<section class="cols"><div><h2><span class="n">4</span>Won't (pas cette fois)</h2>
<table><thead><tr><th style="width:34%">Fonctionnalité écartée</th><th>Raison</th></tr></thead><tbody>{wont}</tbody></table></div>
<div><h2><span class="n">5</span>Hypothèses et informations manquantes</h2><ul class="h" style="columns:1">{hyp}</ul></div></section>
<section><h2><span class="n">6</span>Traçabilité : besoins et objectifs de la note ↔ fonctionnalités</h2>
<table class="trace"><thead><tr><th class="l">Besoin (B), objectif (O), condition (C)</th>{trace_h}</tr></thead><tbody>{trace}</tbody></table>
<p style="margin-top:3px;color:var(--doux)">Chaque besoin et chaque objectif est couvert par au moins une fonctionnalité ; chaque fonctionnalité renvoie à au moins un besoin ou objectif. Matrice à compléter en séance 05.</p></section>
<div class="sources"><b>Sources</b><br>{srcs}</div>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital & IA, Ynov</div>
<div style="text-align:right">Version du 17/12/2026 · priorités proposées, à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : rédaction et mise en page faites avec Claude à partir de la note de cadrage ; décisions et relecture par l'équipe.</div></div>
</div></body></html>"""


def chrome():
    if platform.system() == "Darwin":
        return "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
    return r"C:\Program Files\Google\Chrome\Application\chrome.exe"


def pdf(src, out):
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    return out


if __name__ == "__main__":
    try:
        print("Excel :", excel().name)
    except PermissionError:
        print("Excel ouvert ailleurs : fermez-le puis relancez build.py pour le mettre à jour")
    h = ICI / "backlog.html"
    h.write_text(page(), encoding="utf-8")
    print("PDF :", pdf(h, ICI / f"{NOM}.pdf").name)
