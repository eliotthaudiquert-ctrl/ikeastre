# IKÉASTRE · Projet IKEA × Gen Z (B3CPD, Ynov)

Ce fichier est lu par le Claude de chaque membre de l'équipe. Il sert de mémoire commune : **c'est la source de vérité sur l'état du projet**.

## Cours en cours
Veille stratégique, business model & arbitrages budgétaires (B3, 2026-27) : dossier PFR Bloc 1 de 10 à 12 pages, en PDF et en groupe (veille, synthèse décisionnelle, business model, budget en 2 scénarios « minimal viable » et « ambitieux », arbitrages, recommandations). Session 1 faite (voir `09 Veille stratégique`) ; dossier complet dans `26 Veille stratégique et viabilité`.

## Équipe
Loris, Tobias, Eliott (groupe « PFR IKÉASTRE » sur Teams). Projet académique indépendant, non affilié à IKEA.

## Règle de synchro (pour chaque Claude)
1. **Avant de travailler** : `git pull` (ou double-clic sur `Synchroniser.cmd`).
2. **Après une modif** : mettre à jour `avancement.js` (état du livrable, prochaine étape, une ligne en tête du `journal` avec date, qui, quoi, et la date `maj`), puis commit + push (ou `Synchroniser.cmd`).
3. Un livrable validé par l'équipe est verrouillé : on n'y touche plus sans accord des trois.
4. Ne jamais supprimer le travail d'un autre membre. En cas de conflit git, demander avant d'écraser.

## Règles de fond
- **Rien d'inventé** : chaque chiffre a une source (lien + date de relevé). Sinon on écrit « à confirmer ».
- **Pas d'images générées par IA** : photos et vidéos réelles, libres de droits.
- **DA de groupe** à garder : bleu IKEA `#0058A3`, jaune `#FFDA1A`, police Noto Sans. Garder exactement le design existant des documents de groupe.
- Mention IA exacte dans les rendus (ce qui a été fait avec l'IA, relu par l'équipe).

## Structure du dossier
| Dossier | Contenu |
|---|---|
| `00 Mémo du projet` | Page HTML pour être à jour sur tout le projet en 5 minutes (pitch, chiffres clés, F01-F16, objectifs, planning, budget, risques, questions pièges, état). À mettre à jour quand un chiffre ou une décision change |
| `01 Consignes et cours` | Consigne EFN B3CPD ; cours Veille stratégique sessions 1 à 5 (PDF), modèle de grille de veille (Part 1), briefs PFR B3 Marketing et Design (Brand Experience 2030), devoir de rattrapage Move&Co |
| `02 Dossier et oral Gen Z` | Dossier, synthèse 5 slides, sources, `IKEA_Dossier-Complet_GenZ-Personas_V3.pdf` (Loris) ; `Versions Codex (copies)` = dossier stratégique d'équipe `B3CPD_IKEA_Equipe.pdf` et variantes |
| `03 Personas` | Personas Léa et Noah en texte (les personas complets, dont Inès, sont dans les PDF du dossier 02) |
| `04 Pilotage agile` | Kit de pilotage (charte, RACI, backlog) `B3CPD_IKEA_Kit_Pilotage_Agile.xlsx`, tableau des 37 livrables en 4 phases, dossier `IKEA_Pilotage-Agile_GenZ_V1.pdf` (Loris) |
| `05 Campagne` | Vidéo « Des meubles pour tous les rebondissements » (`Vidéo IKEA/`) + projet Remotion (`IKEA Reel/reel`) |
| `06 Atelier brief déconstruit` | Slide de l'atelier (HTML, PDF, PNG) |
| `07 Agent IA` | Agent de recherche « Fika » : missions vérification + veille, livrables Excel, slides, vidéo. Voir son `LISEZ-MOI.md` |
| `08 Segmentation` | Segmentation Gen Z (PDF + slides HTML + corpus chiffres/verbatims sourcés) ; `Première version (12-10-2026)` = 1re segmentation du marché IKEA (PPTX + PDF) |
| `09 Veille stratégique` | Session 1 du cours Veille stratégique : grille des 8 champs (magasins compacts, angle MARKET). Données dans `veille.json`, `python build.py` régénère Excel + PDF, `python verifier_veille.py` rouvre chaque source et contrôle les extraits. Compléments MARKET : 5 dimensions, réponses aux 5 questions MARKET, plan de veille continue (question → décision) ; `Grille de veille (modèle du cours).xlsx` = la grille du prof remplie ; `python presentation.py` génère `Présentation veille Session 1.pdf` (11 slides pour l'oral, mêmes données). `Version Loris (complément)` = autre grille faite le même jour (21 infos, angle Gen Z) : réservoir d'infos, la version de référence reste celle d'Eliott et Tobias |
| `10 Hypothèses clients` | Fiche d'hypothèses tirées d'avis en ligne (HTML, imprimable), aucune validée : à tester auprès de vrais clients |
| `11 Ciblage et positionnement (Loris)` | Dossier B3CPDM de Loris (positionnement, anti-persona, proposition de valeur, note d'arbitrage), version courte PV, kit crash-test, trame d'oral ; `Dossier de dépôt PFR` = index, vérification des sources et check-list des exigences des séances 1-5. Personas = profils de travail, pas issus d'entretiens |
| `12 Notre proposition` | Présentation simplifiée (V3, 9 slides) : 4 mises en place différenciantes pour les IKEA Compact (pièce projetée, prix chez toi, reprise immédiate, vélo cargo en 2 h), justifiées par l'achat additionnel en magasin. `python presentation.py` régénère le HTML et `Notre proposition IKEA.pdf` ; chaque chiffre est dans `SOURCES.md`. `Version 1 (6 slides)` et `Version 2 (9 slides)` = versions précédentes |
| `13 Parties prenantes` | 17 parties prenantes du projet (acteur, attentes/enjeux, influence, intérêt, implication à prévoir), sources numérotées. Données dans `parties_prenantes.json`, `python build.py` régénère l'Excel, la page HTML et le PDF. Niveaux = estimation d'équipe |
| `14 Objectifs et KPI` | Cours Cadrage stratégique & roadmap, séance 02 : tableau de 3 objectifs SMART (business, marketing, expérience utilisateur), un KPI principal + formule, départ, cible, échéance, source/fréquence, justification. `python build.py` régénère l'Excel et le PDF (données dans le script). Cibles = choix d'équipe |
| `15 Note de cadrage` | Note de cadrage V1 (15/12) : PDF 3 p., sources dans `SOURCES-recherche.md`, choix dans `DECISIONS.md` |
| `16 Backlog` | Cours Cadrage stratégique & roadmap, séance 04 : backlog fonctionnel initial (F01-F16, user stories, critères d'acceptation et d'accessibilité, MoSCoW, traçabilité). Données dans `build.py`, `python build.py` régénère Excel, HTML et PDF. Priorités = proposition à valider à trois |
| `17 Répartition des tâches` | Répartition des 16 fonctionnalités du backlog : environ un tiers chacun (points d'effort par user story, faible 1 / moyen 2 / fort 3 ; F16 ajoutée le 18/12 à Tobias, 15 points contre 13). `python build.py` lit `16 Backlog/build.py` et régénère Excel, HTML et PDF |
| `18 Présentation du projet` | Présentation animée de tout le projet pour la classe (17/12) : `index.html` = site d'une page, DA site IKEA (molette ou ← → , F plein écran, N notes, clic sur une fonctionnalité = sa fiche), galerie des 6 faux produits et vidéo dans `medias/`, + PDF de secours. `python build.py` régénère tout ; le backlog est lu dans `16 Backlog/build.py`, le reste du contenu vient de la note de cadrage, du positionnement et de la proposition |
| `19 Récap projet` | Récap du projet en une page A4 (17/12) pour l'expliquer simplement, sans backlog. `python build.py` régénère `recap.html` et le PDF |
| `20 Matrices` | Cours Cadrage stratégique & roadmap, séance 05 : matrice complète (fonctionnalités par domaine parcours client / compte client / relation client, priorité, dimensions technique, organisation, budget, délai, réglementaire, point à vérifier, conclusion Tester / Maintenir / Adapter / Différer) et matrice de traçabilité (Besoin → Objectif → Fonctionnalité → Critère de vérification). Données dans `build.py`, `python build.py` régénère Excel, HTML et PDF. F16 « obtenir de l'aide » ajoutée au backlog le 18/12 |
| `21 Faisabilité et risques` | Partie 05 du dossier final, au format de la séance 06 : 5 dimensions de faisabilité + méthode d'estimation, ressources, budget avant/après, matrice de 8 fonctionnalités (une phrase ou « à vérifier » par case, pastille 1-3, conclusion Maintenir / Adapter / Tester), registre de 12 risques et 4 opportunités (« À cause de…, il se peut que…, ce qui entraînerait… », P/I, réponse, rôle responsable + suivi dans l'équipe, signal d'alerte, état), 3 ajustements de périmètre. `python build.py` régénère Excel, HTML et PDF. À valider à trois |
| `22 Écologie, inclusion et droits` | Partie 06 du dossier final (séance 06) : tableau par enjeu (écologie, inclusion, accessibilité, droits et autorisations, données et conformité) avec fonctionnalités, mesure ou vérification à planifier et personne compétente ; inventaire des droits des contenus déjà produits ; sources des textes de référence. `python build.py` régénère Excel, HTML et PDF |
| `23 Roadmap et rétroplanning` | Partie 07 du dossier final : roadmap 2027-2031 en 4 phases (jalons ◆ et livrables ■ distingués), indicateurs reliés à O1-O4 + suivi du projet, rétroplanning type Gantt construit depuis la date cible (bilan du pilote, 15/12/2028), méthode hybride, critères de passage aux jalons, RACI, fiches des 9 profils. `python build.py` régénère Excel, HTML et PDF. Dates et durées = choix d'équipe |
| `24 Dossier final` | Dossier final du module Cadrage stratégique & roadmap (dépôt du 19/01/2027) : un seul PDF dans l'ordre du plan (synthèse de cadrage, parties 01 à 07, annexes A journal simulé et B répartition). `python build.py` écrit la couverture, le sommaire, la synthèse, les parties 01-02 et les intercalaires, puis reprend les PDF des dossiers 13, 15, 16, 17, 20, 21, 22, 23 : relancer leur build.py avant si l'un change |
| `25 Dépôt et épreuves du 19-01` | Fiches de contribution individuelles (½ page, données dans `build.py`, cases « À compléter » à remplir par chacun) et fiche de révision des épreuves individuelles du 19/01 (EF1-EF5 + 3 décisions sur les 5 axes de la justification). `python build.py` régénère les 4 PDF |
| `26 Veille stratégique et viabilité` | Dossier PFR du cours Veille stratégique (Bloc 1, phase 4, dépôt Moodle par groupe le 20/12/2026 à 18 h) : 12 pages + annexe des sources (veille des 17 infos, synthèse décisionnelle de 16 évolutions, Business Model Canvas, hypothèses critiques, budget minimal viable / ambitieux par phase et par livrable, arbitrages, recommandations). `python build.py` lit `09 Veille stratégique/veille.json` et régénère le PDF ; chaque page s'agrandit seule jusqu'à remplir la page et le script s'arrête si une page déborde |
| `Avancement.html` + `avancement.js` | Page d'avancement du projet et ses données |
| `IKEA - Envoi livrables PFR` | Les livrables PFR envoyés le 23/11/2026 |

Pas dans le dépôt (droits ou poids) : reel d'inspiration, rushs et bruitages Mixkit bruts, fichiers .wav, doublons. Le rendu vidéo final, lui, est bien là.

## Avancement et journal
L'état de tous les livrables, la prochaine étape, ce qui est en attente et le journal sont dans **`avancement.js`**, affiché par **`Avancement.html`** (double-clic pour voir où on en est). C'est la seule source pour l'avancement : ne pas recopier ces infos ici.

En ligne : **https://ikeastre.vercel.app** (page seule, liens vers les fichiers sur GitHub). Mise à jour : modifier `avancement.js` puis push. Tant que Vercel n'est pas relié au dépôt GitHub, c'est Eliott qui redéploie depuis le dossier : `vercel build --prod` puis `vercel deploy --prebuilt --prod` (la page est construite par `build-site.sh` : avancement + présentation du projet sur /presentation). Un simple `vercel deploy --prod` échoue : le dossier « 18 Présentation du projet » (accent) n'est pas envoyé.
