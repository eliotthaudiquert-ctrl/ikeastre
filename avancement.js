// Avancement du projet IKÉASTRE : c'est ce fichier qu'affiche Avancement.html.
// Chaque Claude le met à jour après une modif (état, journal), puis synchronise.
// États possibles : "fait", "en cours", "à faire", "à confirmer".
// Liens : chemins relatifs depuis la racine du dépôt.

window.AVANCEMENT = {
  maj: "18/12/2026",
  par: "Eliott",

  prochaine: {
    titre: "Relire et déposer le dossier Veille stratégique & viabilité (Moodle, dimanche 20/12 à 18 h)",
    detail: "Dossier de 12 pages + annexe prêt dans 26 Veille stratégique et viabilité. Loris et Tobias : relire avant dimanche midi. Eliott le dépose sur Moodle au nom des trois.",
    qui: "Eliott"
  },

  cours: {
    nom: "Veille stratégique, business model & arbitrages budgétaires",
    rendu: "Dossier PFR Bloc 1 : 10 à 12 pages, PDF, en groupe, avec deux scénarios budgétaires (minimal viable et ambitieux).",
    etapes: [
      { session: "Session 1", titre: "Veille stratégique", detail: "Grille des 8 champs : 17 informations sourcées sur les magasins compacts, angle MARKET. Plus les 5 dimensions, les réponses aux 5 questions MARKET et le plan de veille continue.", etat: "fait",
        liens: [["PDF", "09 Veille stratégique/Veille stratégique IKEA compacts.pdf"], ["Excel", "09 Veille stratégique/Veille stratégique IKEA compacts.xlsx"], ["Grille du cours", "09 Veille stratégique/Grille de veille (modèle du cours).xlsx"], ["Présentation", "09 Veille stratégique/Présentation veille Session 1.pdf"]] },
      { session: "Session 2", titre: "Synthèse décisionnelle", qui: "Eliott", detail: "16 évolutions dans la matrice impact / probabilité : 10 retenues, 4 à surveiller, 2 écartées, chacune justifiée.", etat: "fait", liens: [["Dossier, p. 5-6", "26 Veille stratégique et viabilité/Veille stratégique et viabilité IKEA.pdf"]] },
      { session: "Sessions 3-4", titre: "Business model", qui: "Eliott", detail: "Business Model Canvas en 9 blocs, 4 hypothèses critiques, 3 dépendances ou fragilités, scénarios alternatifs, ajustement.", etat: "fait", liens: [["Dossier, p. 7-8", "26 Veille stratégique et viabilité/Veille stratégique et viabilité IKEA.pdf"]] },
      { session: "Session 5", titre: "Budget et arbitrages", qui: "Eliott", detail: "Minimal viable = pilote ajusté (292 552 à 322 552 € HT), ambitieux = périmètre complet (403 720 à 493 720 € HT), par phase et par livrable, jours-homme, marge de 5 % ; arbitrages en 4 temps.", etat: "fait", liens: [["Dossier, p. 9-11", "26 Veille stratégique et viabilité/Veille stratégique et viabilité IKEA.pdf"]] },
      { session: "Session 6", titre: "Recommandations et dossier final", qui: "Eliott", detail: "Dossier de 12 pages + annexe des sources, à relire à trois puis déposer sur Moodle le 20/12 avant 18 h.", etat: "en cours", liens: [["PDF", "26 Veille stratégique et viabilité/Veille stratégique et viabilité IKEA.pdf"]] }
    ]
  },

  livrables: [
    { num: "01", titre: "Segmentation", etat: "fait", lien: "IKEA - Envoi livrables PFR/01 Segmentation IKEA Gen Z.pdf" },
    { num: "02", titre: "Personas", etat: "fait", lien: "IKEA - Envoi livrables PFR/02 Personas IKEA Gen Z.pdf" },
    { num: "03", titre: "Veille concurrentielle sourcée", etat: "fait", lien: "IKEA - Envoi livrables PFR/03 Veille concurrentielle sourcee.xlsx" },
    { num: "04", titre: "Positionnement", etat: "fait", note: "Version Loris (dossier B3CPDM du 23/11), validée le 14/12.", lien: "11 Ciblage et positionnement (Loris)/IKEASTRE_B3CPDM_Ciblage-Positionnement_2026-11-23.pdf" },
    { num: "05", titre: "Canvas", etat: "fait", note: "Dans le dossier stratégique, p. 12.", lien: "IKEA - Envoi livrables PFR/03-06 Dossier strategique (mapping, canvas, promesse).pdf" },
    { num: "06", titre: "Promesse", etat: "fait", note: "Dans le dossier stratégique, p. 13.", lien: "IKEA - Envoi livrables PFR/03-06 Dossier strategique (mapping, canvas, promesse).pdf" },
    { num: "07", titre: "Note d'arbitrage", etat: "fait", note: "Version Loris (dossier B3CPDM du 23/11), validée le 14/12.", lien: "11 Ciblage et positionnement (Loris)/IKEASTRE_B3CPDM_Ciblage-Positionnement_2026-11-23.pdf" }
  ],

  campagne: [
    { titre: "Reel « Des meubles pour tous les rebondissements »", etat: "fait", lien: "05 Campagne/Vidéo IKEA/IKEA - Des meubles pour tous les rebondissements.mp4" },
    { titre: "Carrousel Instagram des faux produits", etat: "à faire" },
    { titre: "5 posts décalés sur X", etat: "à faire" },
    { titre: "Indicateurs de campagne", etat: "à faire" },
    { titre: "Contrôle conformité (mention « concept académique »)", etat: "à faire" },
    { titre: "Liste des sources à jour", etat: "à faire" },
    { titre: "Mention IA dans chaque livrable", etat: "à faire" }
  ],

  attente: [
    { quoi: "Accepter l'invitation au dépôt GitHub (compte tbsrgt)", qui: "Tobias" },
    { quoi: "Tester les hypothèses clients auprès de vrais clients : aucune n'est validée", qui: "L'équipe" },
    { quoi: "Carrousel des faux produits et 5 posts sur X : responsable à désigner", qui: "L'équipe" }
  ],

  documents: [
    ["Dossier PFR Veille stratégique, viabilité & choix stratégiques (Bloc 1, phase 4 : veille, synthèse décisionnelle, business model, budget en 2 scénarios, arbitrages, recommandations ; dépôt Moodle le 20/12/2026)", "26 Veille stratégique et viabilité/Veille stratégique et viabilité IKEA.pdf"],
    ["Fiches de contribution (Loris, Tobias, Eliott : premier jet tiré du dépôt, chacun complète la sienne) et préparation des épreuves du 19/01 (5 méthodes EF1-EF5 + 3 décisions rédigées sur les 5 axes)", "25 Dépôt et épreuves du 19-01/Préparation des épreuves du 19-01.pdf"],
    ["Dossier final assemblé (35 p. : couverture, sommaire, synthèse de cadrage, parties 01 à 07 avec un intercalaire qui dit où est chaque élément attendu, annexes) : à relire à trois avant le dépôt du 19/01", "24 Dossier final/Dossier final IKÉASTRE.pdf"],
    ["Mémo du projet : tout IKÉASTRE en 5 minutes (pitch, chiffres clés, fonctionnalités, objectifs, planning, budget, risques, questions pièges, où on en est) : ouvrir dans le navigateur", "00 Mémo du projet/Mémo du projet.html"],
    ["Roadmap et rétroplanning (partie 07 : roadmap en 4 phases 2027-2031, jalons et livrables distingués, indicateurs reliés aux objectifs, rétroplanning type Gantt depuis la date cible du 15/12/2028, méthode hybride, critères de passage aux jalons, matrice RACI, fiches des 9 profils)", "23 Roadmap et rétroplanning/Roadmap et rétroplanning IKEA.pdf"],
    ["Écologie, inclusion, accessibilité, droits (partie 06, séance 06 : mesures et vérifications par enjeu, droits des contenus déjà produits, points de conformité)", "22 Écologie, inclusion et droits/Écologie, inclusion et droits IKEA.pdf"],
    ["Faisabilité et risques (partie 05, format de la séance 06 : 5 dimensions et méthode d'estimation, matrice de 8 fonctionnalités, registre de 12 risques et 4 opportunités, 3 ajustements de périmètre)", "21 Faisabilité et risques/Faisabilité et risques IKEA.pdf"],
    ["Récap du projet en une page, pour l'expliquer simplement (vision, problématique, mises en place, campagne, objectifs)", "19 Récap projet/Récap projet IKEA.pdf"],
    ["Présentation animée de tout le projet pour la classe (20 sections, backlog cliquable, 6 visuels de campagne, vidéo) : ouvrir index.html", "18 Présentation du projet/index.html"],
    ["Répartition des tâches du backlog (13 points d'effort pour Loris et Eliott, 15 pour Tobias avec F16, sur 41)", "17 Répartition des tâches/Répartition des tâches IKEA.pdf"],
    ["Backlog fonctionnel initial (séance 04 Cadrage : 16 fonctionnalités, 23 user stories, critères d'acceptation et d'accessibilité, MoSCoW, traçabilité)", "16 Backlog/Backlog IKEA.pdf"],
    ["Matrice complète et matrice de traçabilité (séance 05 : dimensions à vérifier, conclusions, Besoin → Objectif → Fonctionnalité → Critère de vérification)", "20 Matrices/Matrices IKEA.pdf"],
    ["Note de cadrage (3 p., périmètre ajusté le 18/12, user story principale, 4 objectifs SMART, trajectoire 2027-2031, budget, risques, 30 sources)", "15 Note de cadrage/Note de cadrage IKEA.pdf"],
    ["Tableau objectifs / KPI (3 objectifs SMART à 2030, séance 02 Cadrage stratégique)", "14 Objectifs et KPI/Objectifs et KPI IKEA.pdf"],
    ["Parties prenantes (17 acteurs, influence, intérêt, implication)", "13 Parties prenantes/Parties prenantes IKEA.pdf"],
    ["Dossier ciblage et positionnement (Loris)", "11 Ciblage et positionnement (Loris)/IKEASTRE_B3CPDM_Ciblage-Positionnement_2026-11-23.pdf"],
    ["Veille stratégique, version complémentaire (Loris)", "09 Veille stratégique/Version Loris (complément)/IKEASTRE_Veille-strategique_Grille_2026-11-24.pdf"],
    ["Dossier stratégique d'équipe", "02 Dossier et oral Gen Z/Versions Codex (copies)/B3CPD_IKEA_Equipe.pdf"],
    ["Synthèse en 5 slides", "02 Dossier et oral Gen Z/IKEA_GenZ_Synthese_5_slides_v2.pdf"],
    ["Segmentation Gen Z", "08 Segmentation/Segmentation IKEA Gen Z.pdf"],
    ["Première segmentation (12/10)", "08 Segmentation/Première version (12-10-2026)/Segmentation IKEA.pdf"],
    ["Fiche hypothèses clients", "10 Hypothèses clients/Fiche hypothèses IKEA.html"],
    ["Atelier brief déconstruit", "06 Atelier brief déconstruit/Atelier brief déconstruit.pdf"],
    ["Kit de pilotage agile", "04 Pilotage agile/B3CPD_IKEA_Kit_Pilotage_Agile.xlsx"],
    ["Agent de recherche Fika", "07 Agent IA/LISEZ-MOI.md"],
    ["Consigne EFN", "01 Consignes et cours/Consigne EFN B3CPD.pdf"],
    ["Cours Veille stratégique, Session 1", "01 Consignes et cours/Session 1 - VEILLE STRATEGIQUE B3 - Ynov 26-27.pdf"]
  ],

  journal: [
    { date: "18/12/2026", qui: "Eliott", quoi: "Nouveau 26 Veille stratégique et viabilité : dossier PFR du cours de veille (12 pages + annexe), sessions 2 à 6 faites. Veille de la session 1 reprise telle quelle ; synthèse décisionnelle (16 évolutions) ; Business Model Canvas ; budget minimal viable = pilote ajusté, ambitieux = périmètre complet (choix d'Eliott), mêmes chiffres que la note de cadrage + marge de 5 % ; arbitrages ; recommandations. Supports des sessions 2 à 5 et briefs PFR ajoutés dans 01 Consignes et cours. À relire à trois avant le dépôt de dimanche 18 h." },
    { date: "18/12/2026", qui: "Eliott", quoi: "Nouveau 25 Dépôt et épreuves du 19-01 : une fiche de contribution par membre (faits tirés de l'historique GitHub ; Loris et Tobias : compléter les cases jaunes, dont l'usage de l'IA, dans build.py) et une fiche de révision (questionnaire EF1-EF5 + justification écrite : café à Angers, vélo cargo, pilote de 6 mois)." },
    { date: "18/12/2026", qui: "Eliott", quoi: "Nouveau 24 Dossier final : un seul PDF qui suit le plan du dossier final (fiche d'évaluation du module). Pages écrites : synthèse de cadrage, partie 01 (contexte de la marque, vision, demande / problème / besoin), partie 02 (enjeux, publics, 4 objectifs SMART). Parties 03 à 07 et annexes = nos livrables tels quels. Parties prenantes : vélo cargo retiré (Olvo, mairies). À relire à trois." },
    { date: "18/12/2026", qui: "Eliott", quoi: "F16 « obtenir de l'aide » (proposée par Tobias dans les matrices) ajoutée au backlog : user story, critères, Should. Backlog, répartition (F16 à Tobias, 15 points contre 13), matrices, présentation, note (23 user stories) et mémo mis à jour : backlog et traçabilité concordent." },
    { date: "18/12/2026", qui: "Eliott", quoi: "Nouveau 00 Mémo du projet : une page pour être à jour sur tout le projet (avec les questions pièges et quoi répondre). Tiré des livrables existants, rien de nouveau décidé." },
    { date: "18/12/2026", qui: "Tobias", quoi: "Cohérence entre 20 Matrices et 21 Faisabilité et risques : vélo cargo « Abandonner » dans les deux ; F04 « Maintenir » dans les deux ; repli du risque R3 remplacé par un questionnaire anonyme sans données IKEA (les codes de campagne et le questionnaire de l'appli dépendent du même accord), repris dans 15 Note de cadrage et 18 Présentation. À relire à trois." },
    { date: "18/12/2026", qui: "Eliott", quoi: "Nouveau 23 Roadmap et rétroplanning (partie 07, en avance sur la séance 07 du 18/01) : méthode hybride (jalons fixes, sprints de 2 semaines), date cible = bilan du pilote le 15/12/2028, pilote de juin à novembre 2028, chef de projet recruté pour 2028 (la direction marketing pilote les études 2027), RACI et fiches sur les rôles du projet. Dates et durées = choix d'équipe, à valider à trois." },
    { date: "18/12/2026", qui: "Eliott", quoi: "Séance 06 (support S06 de Moodle) : 21 Faisabilité et risques remis au format du cours (matrice avec une phrase ou « à vérifier » par case + pastille 1-3, conclusions maintenir / adapter / tester ; registre « À cause de…, il se peut que…, ce qui entraînerait… » avec rôle responsable + suivi équipe, signal d'alerte, état, 4 opportunités ; ajustements avec valeur préservée et risque accepté). Nouveau 22 Écologie, inclusion et droits (partie 06). Backlog (F08, F09) et matrices mis à jour pour le périmètre ajusté, comme le demande le cours. À valider à trois." },
    { date: "18/12/2026", qui: "Eliott", quoi: "21 Faisabilité et risques (partie 05 du dossier final) : faisabilité technique, budgétaire, temporelle et ressources ; matrice de faisabilité de 8 fonctionnalités clés (note de 1 à 3 par critère, total sur 15, verdict) ; registre de 12 risques (probabilité × impact, prévention, repli, responsable, signal d'alerte) ; 3 ajustements de périmètre : vélo cargo retiré (14/12), café coworking à Angers seulement, DJ sets et ateliers 1 par trimestre. Budget du pilote ramené à 292 552 à 322 552 € HT ; note de cadrage, récap du cadrage, présentation (18) et récap projet (19) mis à jour. Notes et responsables à valider à trois. python build.py régénère Excel, HTML et PDF." },
    { date: "18/12/2026", qui: "Eliott", quoi: "Budget recalculé avec les vrais coûts : 403 720 à 493 720 € HT au lieu de 366 366 à 456 366 €. Baristas en CDD et chef de projet au coût employeur (simulateur Urssaf : 43 243 € et 76 257 €), pose des 3 sols (1 251 €), droits Sacem des DJ sets (3 209 €). Coût par nouveau Compact : 69 000 à 99 000 €. Mis à jour dans 15 Note de cadrage (note + récap, sources [32] à [34]), 18 Présentation et 19 Récap. À valider à trois." },
    { date: "17/12/2026", qui: "Tobias", quoi: "20 Matrices (séance 05) : matrice complète (16 fonctionnalités par domaine parcours client / compte client / relation client, priorité, dimensions technique, organisation, budget, délai, réglementaire, point principal à vérifier, conclusion) et matrice de traçabilité Besoin → Objectif → Fonctionnalité → Critère de vérification (dont « Connaître » et « Obtenir de l'aide »). F16 « obtenir de l'aide » = ajout proposé, absent du backlog : à valider à trois. python build.py régénère Excel, HTML et PDF." },
    { date: "17/12/2026", qui: "Tobias", quoi: "15 Note de cadrage : ajout de la user story principale (persona Léa) dans la partie 01, sous le besoin réel, avec son critère de réussite relié au backlog (F01 à F04) ; PDF régénéré. À valider à trois." },
    { date: "17/12/2026", qui: "Loris", quoi: "19 Récap projet : PDF d'une page pour expliquer le projet à la prof (vision, problématique, ce qu'on a compris, cible, positionnement et promesse, les 7 mises en place du pilote 2028, campagne, 4 objectifs, trajectoire et budget). Sans backlog. Repris de la note de cadrage et du positionnement." },
    { date: "17/12/2026", qui: "Loris", quoi: "18 Présentation du projet (ex-18 Présentation backlog) : site animé qui présente tout le projet (brief, constat, marché, cible et personas, positionnement, piliers, proposition, pièce projetée, campagne avec les 6 faux produits AURÅFÄRM… BLÖKÜS en galerie défilante, vidéo, viralité, objectifs, arbitrages, backlog cliquable, risques, trajectoire et budget, hypothèses). Contenu repris de la note de cadrage, du positionnement, de la proposition et du backlog, sans rien ajouter." },
    { date: "17/12/2026", qui: "Loris", quoi: "18 Présentation backlog refaite en site animé, DA du site IKEA (cartes produit, boutons pilule) : défilement slide par slide, apparitions animées, compteurs, explorateur du backlog avec recherche et filtres MoSCoW, fiche latérale par fonctionnalité (user stories, critères, accessibilité), traçabilité interactive. Animations coupées si l'ordinateur demande moins de mouvement. Remplace la version précédente." },
    { date: "17/12/2026", qui: "Loris", quoi: "Slides de présentation du backlog à la classe dans 18 Présentation backlog : site d'une page (index.html, flèches ← →, F plein écran, N notes) + PDF de secours. Généré depuis 16 Backlog/build.py, donc à jour si le backlog change (relancer python build.py). Ajouté au site Vercel en /backlog au prochain déploiement." },
    { date: "17/12/2026", qui: "Loris", quoi: "Répartition des tâches sortie du backlog et faite en document à part : 17 Répartition des tâches (PDF + Excel). Elle lit les fonctionnalités dans 16 Backlog/build.py et recalcule les points s'il change. Le backlog revient à sa version sans responsables." },
    { date: "17/12/2026", qui: "Loris", quoi: "Backlog : répartition des tâches ajoutée, un tiers chacun (13 points d'effort sur 39, 2 Must, 2 Should, 1 Could par personne). Loris : F02, F03, F05, F06, F07 ; Eliott : F01, F04, F12, F14, F15 ; Tobias : F08, F09, F10, F11, F13. Répartition selon les rôles du tableau de pilotage et les responsables de risques de la note, à valider à trois." },
    { date: "17/12/2026", qui: "Loris", quoi: "Backlog fonctionnel initial (cours Cadrage stratégique & roadmap, séance 04, partie 04 du dossier) dans 16 Backlog, à partir de la note de cadrage V1 : 15 fonctionnalités et 22 user stories avec critères d'acceptation (Étant donné que / Quand / Alors), critères d'accessibilité WCAG 2.2 / RGAA, priorités MoSCoW (6 Must, 6 Should, 3 Could, 5 Won't) justifiées, hypothèses et infos manquantes, matrice de traçabilité besoins ↔ fonctionnalités. Priorités à valider à trois ; base de la séance 05." },
    { date: "17/12/2026", qui: "Eliott", quoi: "Note de cadrage (cours Cadrage stratégique & roadmap, étape du 15/12) ajoutée au dépôt dans 15 Note de cadrage : PDF de 3 pages, sources dans SOURCES-recherche.md, choix dans DECISIONS.md. À relire par Loris et Tobias." },
    { date: "14/12/2026", qui: "Eliott", quoi: "Objectifs et KPI refaits (V2) sur le cap du brief : plus de 18-25 ans dans tous les IKEA Compact d'ici 2030 (jalon fin 2027). Business : nouveaux clients 18-25 ans par Compact ×2 ; marketing : 1 nouveau client jeune sur 4 venu par la campagne décalée « À ta mesure, pas au prix du sur-mesure » ; expérience : 85 % de 18-25 ans satisfaits. Actions : 4 mises en place, événements, kit premier appart / coloc, avantage étudiant. V1 (pilote 6 mois) rangée à part." },
    { date: "14/12/2026", qui: "Eliott", quoi: "Nouveau dossier 14 Objectifs et KPI (cours Cadrage stratégique & roadmap, séance 02) : 3 objectifs SMART pour un Compact pilote de mars à août 2027. Business : panier moyen +15 % avec la pièce projetée ; marketing : 1 000 jeunes utilisateurs ; expérience : 90 % de livraisons vélo cargo dans le créneau de 2 h. Cibles à valider à trois." },
    { date: "14/12/2026", qui: "Eliott", quoi: "Nouveau dossier 13 Parties prenantes : 17 acteurs (IKEA, clients, partenaires, concurrents, acteurs publics, projet école) avec attentes, influence, intérêt et implication à prévoir. Niveaux estimés par l'équipe, à revoir après les entretiens. Excel + PDF générés par build.py depuis parties_prenantes.json." },
    { date: "14/12/2026", qui: "Eliott", quoi: "Notre proposition, slide 4 revue : la projection au sol existe déjà (showrooms Lifesize Plans, tapis projetés chez IKEA en 2018, Kreativ qui efface les meubles). Notre apport devient « garder / remplacer » : ta pièce projetée avec tes meubles actuels, tu choisis quoi remplacer, la reprise des meubles IKEA se déduit du panier en direct. Sources ajoutées dans SOURCES.md, PDF régénéré. À signaler à Loris et Tobias (livrable validé)." },
    { date: "14/12/2026", qui: "Eliott", quoi: "Décisions : Notre proposition V3 validée à trois ; brique digitale 2030 = pièce projetée au sol (IKEA Kreativ) ; positionnement (04) et note d'arbitrage (07) de Loris validés tels quels ; campagne réduite au carrousel des faux produits et aux 5 posts sur X (vidéo des noms et affiche abandonnées) ; Eliott fait les sessions 2 à 6 du cours de veille, cap sur le dossier final." },
    { date: "24/11/2026", qui: "Eliott", quoi: "Présentation « Notre proposition » refaite (V3, 9 slides) dans 12 Notre proposition : 4 mises en place pour faire venir les jeunes au Compact (pièce projetée, prix chez toi, reprise immédiate, vélo cargo en 2 h), justifiées par l'achat additionnel en magasin, avec pour chacune ce qui existe déjà et notre apport. Sources dans SOURCES.md. À valider à trois." },
    { date: "24/11/2026", qui: "Loris", quoi: "Ajout des versions finales de Loris : dossier ciblage et positionnement (04 et 07, à valider), PV courte, kit crash-test, oral, dossier Gen Z V3, pilotage agile, et une veille Session 1 en complément (21 infos, angle Gen Z, sans remplacer celle d'Eliott et Tobias)." },
    { date: "24/11/2026", qui: "Tobias", quoi: "Ajout du cours Veille stratégique Session 1 (PDF) dans 01 Consignes et cours." },
    { date: "24/11/2026", qui: "Tobias", quoi: "Présentation orale de la veille Session 1 : 11 slides en PDF (une idée par slide), générée depuis veille.json." },
    { date: "24/11/2026", qui: "Tobias", quoi: "Veille Session 1, compléments MARKET : 5 dimensions, 5 questions MARKET, plan de veille continue (PDF de 9 à 12 pages) et grille du cours remplie." },
    { date: "24/11/2026", qui: "Eliott", quoi: "Page d'avancement du projet (Avancement.html)." },
    { date: "24/11/2026", qui: "Tobias", quoi: "Ajout de la première segmentation (12/10, PPTX + PDF) et de la fiche d'hypothèses clients." },
    { date: "24/11/2026", qui: "Eliott", quoi: "Veille stratégique Session 1 : 17 informations, 8 champs sur 8, sources contrôlées. Concept retenu : magasins compacts." },
    { date: "24/11/2026", qui: "Eliott", quoi: "Création du dépôt commun." },
    { date: "23/11/2026", qui: "Eliott", quoi: "Envoi à Loris des livrables 01, 02, 03 et du dossier stratégique." },
    { date: "05/11/2026", qui: "Eliott", quoi: "Agent Fika (missions 1 et 2 passées au contrôle), dossier IKEA unifié." }
  ]
};
