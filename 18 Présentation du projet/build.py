"""Présentation animée de tout le projet IKÉASTRE (site d'une page), backlog inclus.

Contenu repris des livrables du dépôt, sans rien inventer :
  - note de cadrage V1 (15 Note de cadrage) : besoin, objectifs, périmètre, viralité, arbitrages, risques, trajectoire, budget ;
  - ciblage et positionnement (11, 23/11) et dossier V3 : segment, personas, positionnement, promesse ;
  - notre proposition (12) : constat, pourquoi les Compact ;
  - campagne : les 6 faux produits (maquettes de l'équipe, deck « 5 slides 6 visuels ») et la vidéo (05 Campagne) ;
  - backlog (16 Backlog/build.py) : lu directement, donc toujours à jour.

Usage : python build.py  →  index.html (double-clic) + « Présentation projet IKEA.pdf » (secours, sans animation)
Pendant l'oral : molette, flèches ou espace pour avancer, F plein écran, N notes ; clic sur une fonctionnalité = sa fiche.
"""
import base64
import html
import importlib.util
import json
import re
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
NOM = "Présentation projet IKEA"
GITHUB = "https://github.com/eliotthaudiquert-ctrl/ikeastre/blob/main/"

spec = importlib.util.spec_from_file_location("backlog", RACINE / "16 Backlog" / "build.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)

e = html.escape
LOGO = "data:image/png;base64," + base64.b64encode((RACINE / "assets" / "ikea-logo.png").read_bytes()).decode()
PRIOS = ["Must", "Should", "Could"]
PAR_PRIO = {p: [f for f in B.F if f["prio"] == p] for p in PRIOS}
NB_US = sum(len(f["us"]) for f in B.F)
REF_NOMS = {r: n for r, n, _ in B.REFS}
POUR = ["Perceptible", "Utilisable", "Compréhensible", "Robuste"]

SVG = {
    "plus": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 5h2v6h6v2h-6v6h-2v-6H5v-2h6z"/></svg>',
    "fleche": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13.3 5.3 19 11l.7.7-.7.7-5.7 5.6-1.4-1.4 3.3-3.3H5v-2h10.2L12 8.1z"/></svg>',
    "loupe": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 3a7 7 0 0 1 5.6 11.2l5.1 5.1-1.4 1.4-5.1-5.1A7 7 0 1 1 10 3zm0 2a5 5 0 1 0 0 10 5 5 0 0 0 0-10z"/></svg>',
    "ecran": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4h6v2H6v4H4zm10 0h6v6h-2V6h-4zM4 14h2v4h4v2H4zm14 0h2v6h-6v-2h4z"/></svg>',
    "play": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M8 5v14l11-7z"/></svg>',
    "croix": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 10.6 5.3-5.3 1.4 1.4-5.3 5.3 5.3 5.3-1.4 1.4-5.3-5.3-5.3 5.3-1.4-1.4 5.3-5.3-5.3-5.3 1.4-1.4z"/></svg>',
}

# ---------------------------------------------------------------- contenu du projet (sources dans les livrables)

CONSTAT = [  # (valeur, décimales, préfixe, suffixe, texte, source)
    (29, 0, "", " %", "des 18-26 ans n'ont pas le permis (47 % des 18-19 ans).", "Harris Interactive / Institut Montaigne, mars 2022"),
    (1, 0, "", "/3", "des ménages de moins de 30 ans n'a pas de voiture.", "Insee, 25/06/2026"),
    (1.4, 1, "", "/5", "pour IKEA sur Trustpilot : « 80 € de livraison », colis incomplets, montage.", "Trustpilot, consulté le 23/11/2026"),
    (50, 0, "", " %", "des 17-28 ans se sont mis récemment à la seconde main.", "Arthur D. Little / Ecomaison, 06/06/2023"),
]
MARCHE = [
    (13.6, 1, "", " Md€", "le marché français du meuble, en recul de 1,8 %.", "IPEA, janvier 2026"),
    (1, 0, "", "/4", "des meubles vendus en France serait d'occasion : Leboncoin est le vrai concurrent.", "Xerfi citant l'IPEA, 31/08/2026"),
    (60, 0, "≈", " %", "des achats chez IKEA ne sont pas sur la liste : en magasin, on repart avec plus.", "A. Penn (UCL), Deseret News, 30/01/2012"),
    (10, 0, "+", "", "IKEA Compact prévus en France d'ici 2030 (35 M€ sur 2026-2030).", "Ingka, Choose France, 01/06/2026"),
]
PERSONAS = [
    dict(nom="Léa", age="23 ans", qui="Alternante à Lyon", lieu="Premier studio de 24 m²", budget="700 €", budget_t="pour s'installer, transport compris",
         cherche=["Faire tenir travail, repos et rangement.", "Se sentir chez elle et accueillir ses proches."],
         bloque="Elle compare coût livré et dimensions. Le transport peut faire abandonner l'achat.", cible=True),
    dict(nom="Noah", age="19 ans", qui="Étudiant en BTS à Lille", lieu="Chambre de 10 m² en coloc à trois", budget="350 €", budget_t="de budget personnel, transport compris",
         cherche=["Une chambre pour étudier, jouer et se reposer.", "Un espace à lui et une coloc sans tensions."],
         bloque="Il choisit seul sa chambre, en groupe le salon. L'accord des colocs et l'avance des frais bloquent.", cible=False),
]
POSITION = [
    ("Pour qui ?", "Les jeunes qui s'installent seuls, en ville, souvent sans voiture, dans un petit logement."),
    ("Face à qui ?", "L'occasion (rien après l'achat), l'ultra-discount (pas d'écosystème) et le sur-mesure (trop cher)."),
    ("En quoi ?", "Des meubles modulables à petit prix, dans un écosystème qui accompagne de l'idée au déménagement suivant."),
    ("Pourquoi y croire ?", "450 prix baissés, occasion IKEA, rachat et IKEA Family, magasins Compact là où ils ouvrent."),
]
PILIERS = [
    ("Se rapprocher physiquement", "Les IKEA Compact, en ville et desservis en bus ou en tram : venir et repartir sans voiture."),
    ("Rendre le design accessible", "Des produits pratiques pour un premier appartement et un budget étudiant, un prix livré connu d'avance."),
    ("Se rapprocher culturellement", "TikTok, le 67, l'aura farming et les jeux de mots IKEA : de quoi donner envie de partager."),
]
# Les mises en place du pilote 2028 (note de cadrage, partie 03) et les fonctionnalités du backlog qui les portent
MISES = [
    ("Pièce projetée au sol", "Ta pièce à taille réelle, avec tes meubles : tu gardes ou tu remplaces.", ["F01"]),
    ("Prix livré chez soi", "Le coût complet à ton adresse, avant de payer.", ["F02"]),
    ("Reprise immédiate", "Ton ancien meuble IKEA estimé au comptoir, déduit du panier.", ["F05"]),
    ("Coffee shop + coworking", "Sur des meubles d'exposition, revendus avec réduction. À Angers pendant le pilote.", ["F08"]),
    ("DJ sets et ateliers", "Un atelier de personnalisation différent à chaque ouverture.", ["F09"]),
    ("Kit premier appart et avantage étudiant", "S'équiper en un seul achat, à prix étudiant.", ["F06", "F07"]),
    ("Venir et repartir sans voiture", "Itinéraire bus et tram, point relais, location d'utilitaire.", ["F03", "F04"]),
]
CAMPAGNE = [  # maquettes de l'équipe, noms et prix fictifs (deck « 5 slides 6 visuels » et dossier V3)
    ("aurafarm", "AURÅFÄRM", "Sac Frakta customisé, charisme vendu à part.", "6,7 €"),
    ("chuikaley", "CHUÏKÅLËY", "Canapé confortable, calage garanti.", "677,7 €"),
    ("indicuvey", "ÏNDIÇÜVEY", "Chaleur de Ibiza, indice UV 10. Pas de bronzage garanti.", "67 €"),
    ("nomoney", "NÖMÖNËY", "Vide, évidemment.", "0,67 €"),
    ("donneleur", "DÖNNELËÜR", "Tout est dans le nom.", "12,24 €"),
    ("blokus", "BLÖKÜS", "IKEA 2027.", "76 €"),
]
BOUCLE = [
    ("Le moment", "4 moments filmables en magasin : sa pièce projetée, son meuble customisé, un DJ set, les faux produits à trouver en rayon."),
    ("Le post", "Le jeune poste par envie. Pas de réduction ni de concours : rien ne l'achète, donc c'est authentique."),
    ("Le relais", "À chaque lancement, des micro-influenceurs de la ville montrent les moments. Puis IKEA reposte les jeunes."),
    ("La visite", "D'autres jeunes viennent, vivent à leur tour un moment… et relancent la boucle."),
]
OBJECTIFS = [  # (catégorie, grand chiffre, phrase, KPI, repère)
    ("Business", "×2", "nouveaux clients de 18-25 ans par IKEA Compact et par an.", "Premiers achats 18-25 ans ÷ Compact ouverts (comptes IKEA, trimestriel)", "Choix d'équipe : les visites IKEA n'ont progressé que de 1,3 % en 2025 (Ingka FY25)."),
    ("Marketing", "25 %", "des nouveaux clients 18-25 ans arrivent par la campagne.", "Codes de campagne activés en caisse, un par canal (mensuel)", "59 % des 15-25 ans s'appuient sur les réseaux pour acheter (OpinionWay, 21/04/2026)."),
    ("Expérience", "85 %", "des 18-25 ans satisfaits après leur passage au Compact.", "Notes 4 ou 5 sur 5 (questionnaire dans l'appli, mensuel)", "Satisfaction médiane du commerce : 84,2 % (Survicate, 17/08/2026)."),
    ("Notoriété", "2/3", "des contenus sur les Compact publiés par d'autres qu'IKEA.", "Part des contenus non IKEA (écoute sociale, mensuel)", "82 % font confiance aux avis d'utilisateurs, 62 % aux influenceurs (OpinionWay, 27/10/2026)."),
]
ARBITRAGES = [
    ("Les IKEA Compact, desservis en bus ou en tram", "Les grands IKEA de périphérie", "À Angers, le bus E20 relie le Compact au campus et aux gares, 86 passages le mercredi (Irigo, relevé le 15/12/2026)."),
    ("La pièce projetée en magasin", "La réalité augmentée seule, sur téléphone", "87 % des acheteurs de meubles évitent la réalité augmentée sur téléphone (Baymard, 15/05/2024) ; +112 % de conversion avec la visualisation chez DFS (chiffre du prestataire, 07/12/2020)."),
    ("Un pilote de 6 mois dans les 3 Compact en 2028", "Ouvrir directement de nouveaux Compact", "On prouve avant d'investir : le bilan du pilote décide du projet 2030."),
]
EXCLU = [("Grands IKEA de périphérie", "on se concentre sur le format qui vise les jeunes"),
         ("Refaire l'appli IKEA", "on s'appuie sur IKEA Kreativ et l'appli existante"),
         ("Livraison en vélo cargo", "retirée le 14/12 : Compact à 6-8 km de la mairie, pas de service IKEA actif")]
RISQUES = [
    ("La pièce projetée est peu utilisée ou trop chère", "Test du prototype en 2027, suivi du taux d'usage, repli sur Kreativ", "Eliott"),
    ("Le Compact reste jugé trop loin, même desservi", "Itinéraire bus et tram dans l'appli et sur la page du magasin", "Loris"),
    ("IKEA ne partage pas ses données", "Accord sur les données dès 2027 ; secours : questionnaire anonyme, sans données IKEA", "Eliott"),
    ("L'humour est mal reçu", "Deux groupes tests en 2027, humour lié à la marque, relecture avant publication", "Tobias"),
    ("La reprise est mal estimée", "Contrôle qualité en caisse avec la grille de rachat IKEA", "Loris"),
    ("Le coworking occupe la place sans faire acheter", "Places sur réservation (IKEA Family), suivi des ventes d'exposition", "Tobias"),
    ("La boucle de contenus ne démarre pas", "Micro-influenceurs locaux à chaque lancement, moments testés en 2027", "Tobias"),
    ("Les événements gênent ou ratent la cible", "Après la fermeture, sur inscription, accord du centre commercial", "Tobias"),
]
TRAJECTOIRE = [
    ("2027", "Études", "Entretiens, test de l'humour, prototype de projection, mesure de départ des 4 KPI.", "Situation de départ mesurée"),
    ("2028", "Pilote", "6 mois dans les 3 Compact, toutes les actions testées ensemble.", "Bilan chiffré par action"),
    ("2029-2030", "Généraliser", "Dans les Compact existants ; la hausse mesurée décide du projet 2030.", "Décision « go »"),
    ("2030-2031", "Ouvrir", "Nouveaux Compact en villes étudiantes, chacun avec son atelier d'ouverture.", "Cibles atteintes au 31/12/2031"),
]
BUDGET = [  # (poste, min, max, détail) · recalculé le 18/12/2026 (coûts employeur Urssaf, pose, Sacem), puis ajusté après la faisabilité (dossier 21)
    ("Campagne", 85000, 85000, "15 micro-influenceurs × 3 000 € + 5 M d'impressions"),
    ("Chef de projet", 76257, 76257, "1 an, coût employeur"),
    ("Pièce projetée", 40011, 40011, "3 sols interactifs + licence + pose"),
    ("Études 2027", 35700, 35700, "12 entretiens, 2 groupes tests, questionnaire, prototype"),
    ("DJ sets et ateliers", 21170, 21170, "1 de chaque par trimestre et par Compact, Sacem comprise"),
    ("Coffee shop coworking", 20000, 50000, "équipement de 20 000 à 50 000 €, à Angers seulement"),
    ("Baristas", 14414, 14414, "1 CDD de 6 mois au SMIC (Angers), coût employeur"),
]
A_VERIFIER = [
    "Le frein « accès » pèse autant que le prix : aucune étude ne compare les deux pour les meubles. Les entretiens 2027 trancheront.",
    "L'achat additionnel en magasin : 33 % d'achats imprévus, mais chiffre CSA de 2017.",
    "IKEA partage ses données (âge, premiers achats, tickets) : accord à obtenir.",
    "Le passage du scan Kreativ à la projection au sol : faisabilité technique non vérifiée.",
    "Léa, Noah et Inès sont des profils de travail, pas issus d'entretiens.",
]


# ---------------------------------------------------------------- textes du backlog

def afin(us):
    m = re.search(r"afin (?:de |d')(.+?)\.?$", us)
    return m.group(1).replace(" et de ", " et ") if m else us


def gherkin(ca):
    m = re.match(r"Étant donné (?:que |qu')(.+?), quand (.+?), alors (.+)$", ca)
    return list(m.groups()) if m else None


def us_html(us):
    us = e(us)
    for k in ("En tant que", "je veux", "afin de", "afin d'"):
        k2 = e(k)
        if k2 in us:
            us = us.replace(k2, f"<b>{k2}</b>", 1)
    return us


def a11y_html(t):
    t = e(t)
    for p in POUR:
        t = t.replace(p + " :", f"<b>{p} :</b>")
    return t


def donnees_js():
    out = [dict(id=f["id"], nom=f["nom"], prio=f["prio"], valeur=f["valeur"], effort=f["effort"],
                refsNoms=[f"{r} · {REF_NOMS[r]}" for r in (x.strip() for x in f["refs"].split("·")) if r in REF_NOMS],
                us=[dict(us=us_html(u), g=gherkin(c), brut=c) for u, c in f["us"]],
                a11y=a11y_html(f["a11y"]), why=f["why"], manque=f["manque"]) for f in B.F]
    return json.dumps(out, ensure_ascii=False).replace("</", "<\\/")


# ---------------------------------------------------------------- briques

def d(ms):
    return f' style="--d:{ms}ms"'


def sec(ident, label, contenu, cls="", notes="", sources=""):
    n = f'<p class="notes">{e(notes)}</p>' if notes else ""
    s = f'<p class="src r"{d(900)}>Sources : {e(sources)}</p>' if sources else ""
    return (f'<section class="s {cls}" id="{ident}" data-label="{e(label)}" aria-label="{e(label)}">'
            f'<div class="wrap">{contenu}{s}</div>{n}</section>')


def titre(num, sur, h):
    return (f'<p class="sur r"><span class="num">{num}</span>{e(sur)}</p>'
            f'<h2 class="h r"{d(90)}>{h}</h2>')


def tag(p):
    return f'<span class="tag {p}">{p}</span>'


def compteur(v, dec, pre, suf):
    aff = (f"{v:.{dec}f}".replace(".", ",")) if dec else str(int(v))
    return f'<b class="cpt" data-to="{v}" data-dec="{dec}" data-pre="{e(pre)}" data-suf="{e(suf)}">{e(pre)}{aff}{e(suf)}</b>'


def stats(liste, base=250):
    return '<div class="stats">' + "".join(
        f'<div class="stat r"{d(base + 110 * k)}>{compteur(v, dec, pre, suf)}<p>{e(t)}</p><small>{e(src)}</small></div>'
        for k, (v, dec, pre, suf, t, src) in enumerate(liste)) + "</div>"


def lien_f(fid):
    f = next(x for x in B.F if x["id"] == fid)
    return f'<button class="fbtn {f["prio"]}" data-open="{fid}" title="{e(f["nom"])}">{fid}</button>'


def carte(f, k):
    txt = (f["id"] + " " + f["nom"] + " " + f["refs"] + " " + " ".join(u for u, _ in f["us"])).lower()
    return (f'<button class="card r r-s {f["prio"]}"{d(120 + 40 * k)} data-id="{f["id"]}" data-prio="{f["prio"]}" data-txt="{e(txt)}" '
            f'aria-label="{e(f["id"] + " " + f["nom"] + ", " + f["prio"])} : ouvrir la fiche">'
            f'<span class="card-top"><span class="card-id">{f["id"]}</span>{tag(f["prio"])}</span>'
            f'<span class="card-bas"><span class="card-nom">{e(f["nom"])}</span>'
            f'<span class="card-meta"><span>Valeur {f["valeur"].lower()} · effort {f["effort"].lower()}</span>'
            f'<span class="rond">{SVG["plus"]}</span></span></span></button>')


# ---------------------------------------------------------------- sections

def sections():
    s = []

    # Ouverture
    mots = "Faire des IKEA Compact le réflexe des 18-25 ans qui s'installent.".split()
    h1 = "".join(f'<span class="m"><span{d(250 + 60 * k)}>{e(w)}</span></span> ' for k, w in enumerate(mots))
    s.append(f'''<section class="s hero" id="ouverture" data-label="Ouverture" aria-label="Ouverture">
<div class="ovale" aria-hidden="true"></div><div class="ovale o2" aria-hidden="true"></div>
<div class="wrap">
<p class="pill-jaune r"{d(100)}>IKEA × génération Z · Brand Experience 2030</p>
<h1>{h1}</h1>
<p class="lead r"{d(1000)}>Notre projet de bout en bout : le problème, la cible, le positionnement, la proposition, la campagne et le backlog du pilote 2028 dans les IKEA Compact de Limoges, Le Mans et Angers.</p>
<div class="hero-bas r"{d(1200)}><span><b>Équipe IKÉASTRE</b> · Loris · Tobias · Eliott</span><span>B3 Chef de projet digital &amp; IA · Ynov · 17/12/2026</span></div>
</div>
<button class="scroll-hint" data-go="next" aria-label="Section suivante"><span></span></button>
</section>''')

    # 01 Brief et problème
    s.append(sec("brief", "Le brief",
                 titre("01", "Le brief", "On nous demande de rapprocher IKEA de la génération Z.")
                 + '<div class="deux">'
                 f'<div><p class="grand r"{d(250)}>Pas seulement par l\'humour : en faisant se rencontrer la marque et les jeunes, par des événements, un coffee shop coworking, des ateliers et une communication décalée.</p>'
                 f'<p class="etiq r"{d(450)}>Notre problématique</p>'
                 f'<blockquote class="r"{d(550)}>Comment IKEA peut-il renforcer sa proximité avec la génération Z en associant accessibilité, rapport qualité-prix et communication humoristique adaptée à ses codes culturels ?</blockquote></div>'
                 f'<div class="choc r r-r"{d(700)}><span>Le vrai problème</span><p>Les jeunes ne bloquent pas sur le prix.</p><p class="j">Ils bloquent sur <mark>l\'accès</mark>.</p>'
                 '<small>Une carte −10 % (l\'idée du brief) ne règle rien : IKEA a déjà baissé 450 prix.</small></div></div>',
                 notes="Le brief propose une remise ; on montre que le frein, c'est de venir et de repartir.",
                 sources="note de cadrage V1 (15/12/2026), partie 01 ; Presse-citron, 02/09/2026 (450 prix)."))

    # 02 Constat
    s.append(sec("constat", "Le constat",
                 titre("02", "Le constat", "L'accès s'ajoute au prix.") + stats(CONSTAT)
                 + f'<p class="note r"{d(800)}>Le besoin revient souvent : la mobilité résidentielle culmine vers 25 ans (Insee, 30/09/2025), et 4 jeunes sur 10 partis de chez leurs parents y reviennent au moins une fois (Insee, 12/02/2025).</p>'))

    # 03 Marché
    s.append(sec("marche", "Le marché",
                 titre("03", "Le marché", "Un marché qui recule, une occasion qui monte, un magasin qui fait acheter plus.") + stats(MARCHE)
                 + f'<p class="note r"{d(800)}>Sur le site, on achète ce qu\'on est venu chercher. En magasin, on ajoute la lampe, le plaid, les cadres. Notre projet sert à faire venir les jeunes dans les Compact.</p>'))

    # 04 Cible
    cartes_p = ""
    for k, p in enumerate(PERSONAS):
        cartes_p += (f'<article class="persona r r-s{" cible" if p["cible"] else ""}"{d(300 + 180 * k)}>'
                     + ('<span class="badge">Persona principal</span>' if p["cible"] else "")
                     + f'<div class="p-tete"><span class="av">{p["nom"][0]}</span><div><h3>{p["nom"]}, {p["age"]}</h3><p>{e(p["qui"])} · {e(p["lieu"])} · sans voiture</p></div></div>'
                     f'<p class="p-budget"><b>{p["budget"]}</b> {e(p["budget_t"])}</p>'
                     f'<ul>{"".join(f"<li>{e(x)}</li>" for x in p["cherche"])}</ul>'
                     f'<p class="p-bloque"><b>Ce qui bloque :</b> {e(p["bloque"])}</p></article>')
    s.append(sec("cible", "La cible",
                 titre("04", "La cible", "« Premier chez-moi » : les 18-25 ans qui s'installent.")
                 + f'<div class="cible-g"><div class="seg-txt r r-l"{d(200)}><p class="big">5 segments étudiés, <mark>un prioritaire</mark>.</p>'
                 '<p>Les jeunes qui s\'installent seuls, en ville, sans voiture. On exclut les projets cuisine et les chineurs par principe.</p>'
                 '<div class="anti"><b>Anti-persona : le chineur par principe.</b> On ne le vise pas : on récupère ses meubles grâce au rachat.</div></div>'
                 f'{cartes_p}</div>'
                 f'<p class="note r"{d(900)}>Profils de travail fictifs, construits à partir de sources publiques : budgets et comportements à valider en entretien (2027).</p>',
                 notes="Léa est le persona de la note de cadrage ; Noah montre le cas de la colocation."))

    # 05 Positionnement
    s.append(sec("positionnement", "Le positionnement",
                 titre("05", "Le positionnement", "Modulable, accessible, et tout est relié.")
                 + '<div class="quatre">' + "".join(
                     f'<div class="q r"{d(250 + 120 * k)}><span>{k}</span><h4>{e(a)}</h4><p>{e(b)}</p></div>' for k, (a, b) in enumerate(POSITION, 1))
                 + '</div>'
                 f'<div class="promesse r r-s"{d(850)}><small>Notre promesse</small><p>« À ta mesure, pas au prix du sur-mesure. »</p></div>',
                 sources="Ciblage et positionnement, version courte (23/11/2026) : phrase de positionnement, formule de Moore, crash-test."))

    # 06 Piliers
    s.append(sec("piliers", "Trois piliers",
                 titre("06", "La stratégie", "Trois piliers pour se rapprocher des jeunes.")
                 + '<div class="piliers">' + "".join(
                     f'<div class="pil r"{d(250 + 160 * k)}><span class="pil-n">0{k}</span><h3>{e(a)}</h3><p>{e(b)}</p></div>'
                     for k, (a, b) in enumerate(PILIERS, 1)) + "</div>",
                 notes="Physique, accessible, culturel : chaque mise en place et chaque faux produit se range dans un pilier."))

    # 07 Proposition
    tuiles = "".join(
        f'<div class="tuile r r-s"{d(200 + 90 * k)}><span class="t-n">{k:02d}</span><h4>{e(t)}</h4><p>{e(x)}</p>'
        f'<div class="t-f">{"".join(lien_f(f) for f in fs)}</div></div>' for k, (t, x, fs) in enumerate(MISES, 1))
    tuiles += (f'<div class="tuile barre-t r r-s"{d(200 + 90 * (len(MISES) + 1))}><span class="t-n">✕</span><h4><s>Vélo cargo en 2 h</s></h4>'
               '<p>Retirée le 14/12 : les Compact sont à 6-8 km de la mairie et IKEA France n\'a pas de service actif.</p></div>')
    s.append(sec("proposition", "Notre proposition",
                 titre("07", "Notre proposition", "Au Compact, on vient se projeter, s'équiper, travailler et se retrouver.")
                 + f'<div class="tuiles">{tuiles}</div>',
                 notes="Les codes F renvoient au backlog : un clic ouvre la fonctionnalité.",
                 sources="note de cadrage V1, partie 03 (périmètre du pilote 2028, ajusté après l'analyse de faisabilité, dossier 21)."))

    # 08 Pièce projetée
    etapes = [("Chez toi", "Tu scannes ta pièce avec IKEA Kreativ, meubles compris."),
              ("Au Compact", "Ta pièce est projetée au sol, à l'échelle 1, avec tes meubles actuels."),
              ("Tu choisis", "Garder ou remplacer chaque meuble ; la reprise se déduit du panier et le prix livré s'affiche.")]
    s.append(sec("piece", "La pièce projetée",
                 titre("08", "Le cœur du projet", "La pièce projetée au sol.")
                 + '<div class="piece"><div class="sol r r-s"' + d(250) + ' aria-hidden="true"><div class="grille"></div>'
                 '<div class="meuble m1"><span>garder</span></div><div class="meuble m2"><span>remplacer</span></div><div class="meuble m3 neuf"><span>IKEA</span></div>'
                 '<div class="echelle">échelle 1</div></div>'
                 '<div class="piece-txt">' + "".join(
                     f'<div class="pe r r-r"{d(400 + 180 * k)}><span>{k}</span><div><h4>{e(a)}</h4><p>{e(b)}</p></div></div>'
                     for k, (a, b) in enumerate(etapes, 1))
                 + f'<div class="mini-stats r"{d(1000)}><div>{compteur(87, 0, "", " %")}<p>des acheteurs de meubles évitent la réalité augmentée sur téléphone.</p></div>'
                   f'<div>{compteur(112, 0, "+", " %")}<p>de conversion avec la visualisation chez DFS (chiffre du prestataire).</p></div></div>'
                 + "</div></div>",
                 sources="Baymard Institute, 15/05/2024 ; DFS × Vertebrae, 07/12/2020 ; note de cadrage V1, arbitrage n° 2. Payée par IKEA (décidé)."))

    # 09 Campagne : galerie horizontale pilotée par le défilement
    items = "".join(
        f'<figure class="pdt{" carre" if img == "nomoney" else ""}"><div class="pdt-img"><img src="medias/{img}.jpg" alt="Maquette {e(nom)} : {e(leg)}" loading="lazy"></div>'
        f'<figcaption><b>{e(nom)}</b><span>{e(leg)}</span><em>{e(prix)}</em></figcaption></figure>' for img, nom, leg, prix in CAMPAGNE)
    s.append(f'''<section class="s gal" id="campagne" data-label="La campagne" aria-label="La campagne">
<div class="sticky"><div class="gal-tete wrap-l">
<p class="sur r"><span class="num">09</span>La campagne</p>
<h2 class="h r"{d(90)}>L'humour Gen Z dans les codes IKEA.</h2>
<p class="gal-lead r"{d(200)}>Le décalage vient du nom et de la légende, dans une présentation de catalogue. La mécanique se prolonge : d'autres faux produits, et la communauté peut en inventer.</p>
</div>
<div class="rail" role="list">{items}<div class="pdt fin-rail"><p>« 67 raisons de refaire ta déco. »</p><small>Trouve ton IKEA le plus proche.</small></div></div>
<div class="gal-pied"><span class="gal-barre"><i></i></span><span>Maquettes de l'équipe. Noms et prix fictifs, sans offre commerciale IKEA. Droits des visuels à vérifier avant diffusion.</span></div>
</div><p class="notes">Faire défiler : les faux produits passent un par un. Personne n'est payé pour poster : ce sont ces moments que les jeunes filment.</p></section>''')

    # 10 Vidéo
    s.append(sec("video", "La vidéo",
                 titre("10", "La campagne en vidéo", "« Des meubles pour tous les rebondissements. »")
                 + f'<div class="video r r-s"{d(250)}><video id="vid" src="medias/campagne.mp4" poster="medias/campagne.jpg" preload="metadata" playsinline controls></video>'
                 f'<button class="play" aria-label="Lire la vidéo">{SVG["play"]}</button></div>',
                 "vd", sources="vidéo de l'équipe (45 s) : Vivaldi, domaine public (Musopen) ; vidéos et bruitages Mixkit ; voix de synthèse edge-tts ; prix ikea.com relevés le 29/10/2026."))

    # 11 Viralité
    pts = "".join(f'<div class="b-pt p{k} r r-s"{d(400 + 250 * k)}><span>{k + 1}</span><h4>{e(a)}</h4><p>{e(b)}</p></div>' for k, (a, b) in enumerate(BOUCLE))
    s.append(sec("viralite", "La viralité",
                 titre("11", "Système de viralité", "La communication portée par les autres.")
                 + f'<div class="boucle"><div class="cercle r"{d(200)} aria-hidden="true"><svg viewBox="0 0 200 200"><circle cx="100" cy="100" r="88"/></svg><span class="fl">↻</span>'
                 f'<div class="c-centre"><b>2 sur 3</b><small>contenus publiés par d\'autres qu\'IKEA</small></div></div>{pts}</div>'
                 f'<p class="note r"{d(1500)}>Précédent : le son « Build the Flatpack » d\'IKEA a été repris dans plus de 41 000 TikToks. Condition : un humour lié à la marque (Kantar, 15/08/2024).</p>',
                 notes="Chaque nouveau visiteur peut devenir le prochain contenu ; chaque nouveau Compact relance la boucle."))

    # 12 Objectifs
    s.append(sec("objectifs", "Les objectifs",
                 titre("12", "Objectifs SMART · échéance 31/12/2031", "Quatre objectifs, un KPI chacun.")
                 + '<div class="objs">' + "".join(
                     f'<div class="obj r"{d(250 + 130 * k)}><small>{e(c)}</small><b>{e(g)}</b><p>{e(t)}</p><p class="kpi-l"><span>KPI</span>{e(kp)}</p><p class="rep">{e(rep)}</p></div>'
                     for k, (c, g, t, kp, rep) in enumerate(OBJECTIFS)) + "</div>"
                 + f'<p class="note r"{d(900)}>Départ mesuré en 2027 ; jalons fin 2027 et fin 2028 ; décision en 2030. Les cibles ×2 et 2/3 sont des choix d\'équipe assumés.</p>'))

    # 13 Arbitrages et périmètre
    s.append(sec("arbitrages", "Les arbitrages",
                 titre("13", "Arbitrages et périmètre", "Ce qu'on choisit, et ce qu'on laisse.")
                 + '<div class="arbs">' + "".join(
                     f'<div class="arb r"{d(250 + 160 * k)}><div class="arb-oui"><small>Retenu</small><h4>{e(a)}</h4></div><span class="vs">vs</span>'
                     f'<div class="arb-non"><small>Écarté</small><h4>{e(b)}</h4></div><p>{e(c)}</p></div>' for k, (a, b, c) in enumerate(ARBITRAGES)) + "</div>"
                 + f'<div class="exclu r"{d(800)}><b>Exclu du périmètre</b>' + "".join(f'<span><s>{e(a)}</s> {e(b)}</span>' for a, b in EXCLU) + "</div>"
                 + f'<p class="note r"{d(950)}>Différé après la faisabilité : le coworking à Limoges et au Mans, les DJ sets et ateliers mensuels. Repris si le bilan 2028 le justifie.</p>'))

    # 14 Backlog : vue d'ensemble
    barre = "".join(f'<div class="seg {p}" style="--f:{len(PAR_PRIO[p])};--d:{600 + 150 * k}ms"><b>{len(PAR_PRIO[p])}</b>{p}</div>' for k, p in enumerate(PRIOS))
    etapes_m = [("Fonctionnalité", "rattachée à un besoin B ou un objectif O"), ("User story", "En tant que… je veux… afin de…"),
                ("Critère", "Étant donné que… Quand… Alors…"), ("Accessibilité", "POUR, WCAG 2.2, RGAA"), ("Priorité", "MoSCoW × valeur / effort")]
    s.append(sec("backlog", "Le backlog",
                 titre("14", "Le backlog fonctionnel · séance 04", "Le projet traduit en fonctionnalités.")
                 + '<div class="bk-kpis">' + "".join(
                     f'<div class="kpi r"{d(200 + 100 * k)}>{compteur(n, 0, "", "")}<span>{e(t)}</span></div>'
                     for k, (n, t) in enumerate([(len(B.F), "fonctionnalités"), (NB_US, "user stories"), (NB_US, "critères d'acceptation"), (len(B.WONT), "Won't")])) + "</div>"
                 + f'<div class="barre r"{d(550)}>{barre}</div>'
                 + '<div class="etapes">' + "".join(
                     f'<div class="et r"{d(900 + 120 * k)}><span class="et-n">{k}</span><b>{e(a)}</b><p>{e(b)}</p></div>' for k, (a, b) in enumerate(etapes_m, 1)) + "</div>",
                 notes="Chaque fonctionnalité renvoie à un besoin ou un objectif de la note de cadrage."))

    # 15 Explorateur
    puces = ['<button class="chip-f on" data-f="tous" aria-pressed="true">Tout <span>15</span></button>'] + [
        f'<button class="chip-f" data-f="{p}" aria-pressed="false">{p} <span>{len(PAR_PRIO[p])}</span></button>' for p in PRIOS]
    s.append(sec("explorer", "Explorer le backlog",
                 titre("15", "Le backlog", "15 fonctionnalités : cliquez pour ouvrir la fiche.")
                 + f'<div class="outils r"{d(200)}><label class="recherche">{SVG["loupe"]}<input type="search" id="q" placeholder="Rechercher : projection, vélo, B2, O3…" aria-label="Rechercher dans le backlog"></label>'
                 f'<div class="chips" role="group" aria-label="Filtrer par priorité">{"".join(puces)}</div></div>'
                 + '<div class="cards">' + "".join(carte(f, k) for k, f in enumerate(B.F)) + '</div><p class="vide" id="vide" hidden>Aucune fonctionnalité ne correspond.</p>',
                 "xp", notes="Ouvrir F01 (pièce projetée) et F10 (code de campagne) : ce sont les deux exemples à détailler."))

    # 16 Valeur / effort
    efforts = ["Faible", "Moyen", "Fort"]
    g = '<div class="mat"><div></div>' + "".join(f'<div class="ax r"{d(200 + 80 * k)}>Effort {x.lower()}</div>' for k, x in enumerate(efforts))
    n = 0
    for v in ["Forte", "Moyenne"]:
        g += f'<div class="ax v r r-l"{d(300)}>Valeur {v.lower()}</div>'
        for x in efforts:
            g += '<div class="case">'
            for f in [f for f in B.F if f["valeur"] == v and f["effort"] == x]:
                g += f'<button class="mchip {f["prio"]} r r-s"{d(400 + 60 * n)} data-open="{f["id"]}"><b>{f["id"]}</b><small>{e(f["nom"])}</small></button>'
                n += 1
            g += "</div>"
    g += "</div>"
    s.append(sec("priorisation", "Priorisation",
                 titre("16", "La priorisation", "Presque tous les Must sont rapides à faire.") + g
                 + f'<p class="legende r"{d(1400)}>' + "".join(tag(p) for p in PRIOS)
                 + f'<span>Won\'t : {e(", ".join(a.lower() if i else a for i, (a, _) in enumerate(B.WONT)))}.</span></p>',
                 "mt", notes="Les priorités ne retirent rien au pilote 2028 : elles fixent l'ordre de conception."))

    # 17 Risques
    s.append(sec("risques", "Les risques",
                 titre("17", "Les risques", "Ce qui peut rater, et comment on l'évite.")
                 + '<div class="risques">' + "".join(
                     f'<div class="rq r"{d(200 + 80 * k)}><h4>{e(a)}</h4><p>{e(b)}</p><span class="qui {q}">{q}</span></div>' for k, (a, b, q) in enumerate(RISQUES)) + "</div>",
                 notes="Les responsables sont une proposition, à confirmer à trois."))

    # 18 Trajectoire et budget
    tl = "".join(f'<div class="jal r"{d(400 + 220 * k)}><span class="pt"></span><b>{e(a)}</b><h4>{e(t)}</h4><p>{e(x)}</p><small>◆ {e(j)}</small></div>'
                 for k, (a, t, x, j) in enumerate(TRAJECTOIRE))
    mx = max(b for _, _, b, _ in BUDGET)
    bud = "".join(f'<div class="bl r r-l"{d(1100 + 90 * k)}><span class="bl-n">{e(p)}</span><span class="bl-b"><i style="--w:{100 * a / mx:.1f}%;--w2:{100 * b / mx:.1f}%"></i></span>'
                  f'<span class="bl-v">{a:,}'.replace(",", " ") + (f" à {b:,}".replace(",", " ") if b != a else "") + " €</span></div>"
                  for k, (p, a, b, _) in enumerate(BUDGET))
    s.append(sec("trajectoire", "Trajectoire et budget",
                 titre("18", "Trajectoire 2027-2031", "On prouve avant d'investir.")
                 + f'<div class="tl"><div class="tl-ligne" aria-hidden="true"></div>{tl}</div>'
                 + f'<div class="budget"><div class="bud-tete r"{d(1000)}><small>Budget prévisionnel HT · études 2027 + pilote 2028</small><b>292 552 à 322 552 €</b>'
                   '<p>Reprise, kit et avantage étudiant à chiffrer avec IKEA. Ouvertures 2030 financées par IKEA.</p></div>'
                 + f'<div class="bud-l">{bud}</div></div>',
                 "tj", sources="note de cadrage V1, partie 08 et budget (sources [23] à [30] de la note)."))

    # 19 À vérifier
    s.append(sec("verifier", "À vérifier",
                 titre("19", "Hypothèses", "Ce qu'il reste à vérifier, et on le dit.")
                 + '<ul class="hl">' + "".join(f'<li class="r r-l"{d(250 + 110 * k)}>{e(x)}</li>' for k, x in enumerate(A_VERIFIER)) + "</ul>"
                 + f'<p class="note r"{d(900)}>Règle de l\'équipe : chaque chiffre a une source et une date, sinon on écrit « à confirmer ». Les entretiens 2027 servent à trancher ces points.</p>'))

    # Fin
    equipe = [("Loris", "Product Owner · accès, reprise"), ("Eliott", "Études, données, KPI · projection"), ("Tobias", "Création, campagne · humour, coworking, boucle")]
    s.append(f'''<section class="s hero fin" id="fin" data-label="Questions" aria-label="Questions">
<div class="ovale" aria-hidden="true"></div>
<div class="wrap">
<h1><span class="m"><span{d(150)}>Merci.</span></span><br><span class="m"><span{d(300)}>Des questions ?</span></span></h1>
<div class="equipe r"{d(600)}>{"".join(f'<div><b>{n}</b><span>{e(r)}</span></div>' for n, r in equipe)}</div>
<div class="boutons r"{d(800)}>
<button class="btn jaune" data-go="#explorer">Revoir le backlog {SVG["fleche"]}</button>
<a class="btn contour" href="{GITHUB}15%20Note%20de%20cadrage/Note%20de%20cadrage%20IKEA.pdf" target="_blank" rel="noopener">Note de cadrage (PDF)</a>
<a class="btn contour" href="{GITHUB}16%20Backlog/Backlog%20IKEA.pdf" target="_blank" rel="noopener">Backlog complet (PDF)</a>
</div>
<p class="mention r"{d(1000)}>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : site généré avec Claude à partir des livrables de l'équipe (note de cadrage, positionnement, backlog) ; idées, visuels, choix et relecture par l'équipe.</p>
</div></section>''')
    return s


# ---------------------------------------------------------------- style

CSS = r"""
:root{--bleu:#0058a3;--bleu-f:#004f93;--jaune:#ffda1a;--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;
  --rouge:#cc0008;--bleuc:#dbe8f5;--ease:cubic-bezier(.2,.8,.2,1);--ease-ikea:cubic-bezier(.4,0,.4,1);--hd:4.2rem}
*{box-sizing:border-box;margin:0;padding:0}
html{font-size:calc(min(1.25vw,2.2222vh));scrollbar-width:none}
html::-webkit-scrollbar{display:none}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#fff;-webkit-font-smoothing:antialiased;-webkit-print-color-adjust:exact;print-color-adjust:exact;overflow-x:hidden}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
:focus-visible{outline:.18rem solid var(--bleu);outline-offset:.18rem;border-radius:.3rem}
mark{background:linear-gradient(transparent 58%,var(--jaune) 58%);color:inherit;padding:0 .1em}

/* en-tête façon site IKEA */
.hd{position:fixed;inset:0 0 auto 0;height:var(--hd);z-index:50;display:flex;align-items:center;gap:1.8rem;padding:0 3rem;
  background:rgba(255,255,255,.92);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px);border-bottom:1px solid var(--filet);transition:transform .5s var(--ease)}
.hd.cache{transform:translateY(-100%)}
.hd img{height:1.8rem;display:block}
.hd nav{display:flex;gap:1.3rem;font-size:.8rem;font-weight:700}
.hd nav a{color:var(--noir);text-decoration:none;position:relative;padding:.3rem 0;opacity:.7;transition:opacity .2s}
.hd nav a::after{content:"";position:absolute;left:0;right:0;bottom:0;height:.14rem;background:var(--noir);transform:scaleX(0);transform-origin:left;transition:transform .35s var(--ease)}
.hd nav a:hover,.hd nav a.on{opacity:1}.hd nav a:hover::after,.hd nav a.on::after{transform:scaleX(1)}
.ico{width:2.6rem;height:2.6rem;border-radius:50%;display:grid;place-items:center;transition:background .2s,transform .2s;margin-left:auto}
.ico:hover{background:var(--fond)}.ico:active{transform:scale(.92)}.ico svg{width:1.3rem;fill:currentColor}
#prog{position:fixed;left:0;top:0;height:.22rem;background:var(--jaune);z-index:60;width:100%;transform:scaleX(0);transform-origin:left}

/* points de navigation */
.dots{position:fixed;right:1.2rem;top:50%;transform:translateY(-50%);z-index:40;display:flex;flex-direction:column;gap:.42rem}
.dots button{width:.5rem;height:.5rem;border-radius:1rem;background:#c4c4c4;position:relative;transition:height .4s var(--ease),background .3s}
.dots button.on{height:1.5rem;background:var(--noir)}
.dots button span{position:absolute;right:1.3rem;top:50%;transform:translate(.5rem,-50%);opacity:0;pointer-events:none;white-space:nowrap;
  background:var(--noir);color:#fff;font-size:.7rem;font-weight:700;padding:.28rem .6rem;border-radius:1rem;transition:opacity .2s,transform .3s var(--ease)}
.dots button:hover span{opacity:1;transform:translate(0,-50%)}
body.sombre .dots button{background:rgba(255,255,255,.45)}body.sombre .dots button.on{background:#fff}

/* sections */
.s{min-height:100vh;position:relative;display:flex;align-items:center}
.s:nth-of-type(even):not(.hero):not(.gal){background:var(--fond)}
.s:nth-of-type(even):not(.hero) .stat,.s:nth-of-type(even):not(.hero) .kpi,.s:nth-of-type(even):not(.hero) .obj,.s:nth-of-type(even):not(.hero) .q,
.s:nth-of-type(even):not(.hero) .rq,.s:nth-of-type(even):not(.hero) .case,.s:nth-of-type(even):not(.hero) .tuile,.s:nth-of-type(even):not(.hero) .pil{background:#fff}
.wrap{width:100%;max-width:80rem;margin:0 auto;padding:calc(var(--hd) + 1.6rem) 4.5rem 2.6rem;min-height:100vh;display:flex;flex-direction:column;justify-content:center}
.sur{display:flex;align-items:center;gap:.8rem;font-size:.95rem;font-weight:700;color:var(--doux)}
.num{font-size:.75rem;font-weight:800;background:var(--noir);color:#fff;border-radius:1rem;padding:.15rem .6rem}
.h{font-size:2.6rem;font-weight:700;letter-spacing:-.07rem;line-height:1.1;margin:.45rem 0 1.8rem;max-width:62rem}
.lead{font-size:1.3rem;line-height:1.45;max-width:50rem}
.note{margin-top:1.8rem;font-size:.95rem;color:var(--gris);line-height:1.5;border-left:.25rem solid var(--jaune);padding-left:1rem;max-width:62rem}
.src{margin-top:1.2rem;font-size:.72rem;color:var(--doux);max-width:66rem;line-height:1.45}
.tag{display:inline-block;font-size:.72rem;font-weight:800;padding:.16rem .5rem;line-height:1.3;background:#e8e8e8;color:var(--noir)}
.tag.Must{background:var(--jaune)}.tag.Should{background:var(--bleu);color:#fff}
.notes{display:none}
body.np .notes{display:block;position:fixed;left:4.5rem;right:4.5rem;bottom:1rem;z-index:45;font-size:.85rem;background:#fff7c2;padding:.5rem .9rem;border-radius:.4rem;box-shadow:0 .3rem 1rem rgba(0,0,0,.12)}
body.np .s:not(.actif) .notes{display:none}
.deux{display:grid;grid-template-columns:1.15fr 1fr;gap:3.5rem;align-items:center}

/* apparitions */
.r{opacity:0;transform:translateY(1.6rem);transition:opacity .8s var(--ease) var(--d,0ms),transform .8s var(--ease) var(--d,0ms)}
.r-l{transform:translateX(-2rem)}.r-r{transform:translateX(2rem)}.r-s{transform:translateY(1.2rem) scale(.95)}
.s.in .r{opacity:1;transform:none}

/* ouverture et fin */
.hero{background:var(--bleu);color:#fff;overflow:hidden}
.hero .wrap{position:relative;z-index:2}
.hero h1{font-size:4.4rem;line-height:1.04;font-weight:800;letter-spacing:-.16rem;max-width:64rem;margin:1.3rem 0 .4rem}
.m{display:inline-block;overflow:hidden;vertical-align:top;padding-bottom:.08em}
.m>span{display:inline-block;transform:translateY(105%);transition:transform 1s var(--ease) var(--d)}
.s.in .m>span{transform:none}
.pill-jaune{display:inline-block;align-self:flex-start;background:var(--jaune);color:var(--noir);font-weight:800;font-size:.95rem;padding:.45rem 1.1rem;border-radius:2rem}
.hero .lead{color:#d9e6f2;margin-top:1rem}
.hero-bas{margin-top:3rem;padding-top:1rem;border-top:.18rem solid var(--jaune);display:flex;justify-content:space-between;font-size:1rem;color:#d9e6f2;max-width:64rem}
.hero-bas b{color:#fff}
.ovale{position:absolute;z-index:1;width:40rem;height:24rem;border-radius:50%;background:var(--jaune);right:-17rem;top:-9rem;
  transform:translateY(var(--py,0px)) scale(.3) rotate(-14deg);opacity:0;transition:transform 1.6s var(--ease) .2s,opacity 1s .2s}
.ovale.o2{width:14rem;height:9rem;right:auto;left:-5rem;top:auto;bottom:-4rem;background:transparent;border:.25rem solid rgba(255,255,255,.25)}
.s.in .ovale{transform:translateY(var(--py,0px)) scale(1) rotate(-14deg);opacity:1;transition:transform .2s linear,opacity 1s .2s}
.scroll-hint{position:absolute;z-index:3;left:50%;bottom:2rem;width:2.8rem;height:2.8rem;margin-left:-1.4rem;border-radius:50%;border:.15rem solid rgba(255,255,255,.6);display:grid;place-items:center;transition:background .25s,transform .25s}
.scroll-hint:hover{background:rgba(255,255,255,.15);transform:scale(1.08)}
.scroll-hint span{width:.7rem;height:.7rem;border-right:.18rem solid #fff;border-bottom:.18rem solid #fff;transform:rotate(45deg) translate(-.15rem,-.15rem);animation:rebond 1.8s var(--ease-ikea) infinite}
@keyframes rebond{50%{transform:rotate(45deg) translate(.15rem,.15rem)}}
.fin h1{font-size:5.6rem}
.equipe{display:flex;gap:2.5rem;margin-top:2rem;border-top:.18rem solid var(--jaune);padding-top:1rem;max-width:60rem}
.equipe b{display:block;font-size:1.3rem}.equipe span{font-size:.85rem;color:#d9e6f2}
.boutons{display:flex;gap:.8rem;margin-top:2rem;flex-wrap:wrap}
.btn{display:inline-flex;align-items:center;gap:.6rem;height:3.2rem;padding:0 1.6rem;border-radius:2rem;font-weight:800;font-size:.95rem;text-decoration:none;
  transition:transform .2s var(--ease-ikea),background .2s,box-shadow .2s}
.btn svg{width:1.2rem;fill:currentColor;transition:transform .3s var(--ease)}
.btn:hover svg{transform:translateX(.3rem)}.btn:active{transform:scale(.96)}
.btn.jaune{background:var(--jaune);color:var(--noir)}.btn.jaune:hover{background:#fff}
.btn.contour{color:#fff;box-shadow:inset 0 0 0 .12rem rgba(255,255,255,.7)}.btn.contour:hover{box-shadow:inset 0 0 0 .18rem #fff;background:rgba(255,255,255,.08)}
.mention{margin-top:2.4rem;font-size:.78rem;color:#a9c4de;max-width:56rem;line-height:1.5}

/* brief */
.grand{font-size:1.35rem;line-height:1.5}
.etiq{margin-top:1.6rem;font-size:.75rem;font-weight:800;text-transform:uppercase;letter-spacing:.08rem;color:var(--bleu)}
blockquote{font-size:1.15rem;line-height:1.5;font-weight:600;margin-top:.5rem;padding-left:1rem;border-left:.25rem solid var(--bleu)}
.choc{background:var(--noir);color:#fff;border-radius:.6rem;padding:2rem 2.2rem}
.choc span{font-size:.75rem;font-weight:800;text-transform:uppercase;letter-spacing:.08rem;color:var(--jaune)}
.choc p{font-size:2rem;font-weight:700;line-height:1.15;letter-spacing:-.04rem;margin-top:.7rem}
.choc p.j{font-size:2.6rem}
.choc mark{background:linear-gradient(transparent 82%,var(--jaune) 82%);background-size:0 100%;background-repeat:no-repeat;transition:background-size 1s var(--ease) 1.4s}
.s.in .choc mark{background-size:100% 100%}
.choc small{display:block;margin-top:1.2rem;font-size:.85rem;color:#bbb;line-height:1.45}

/* chiffres */
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:1.1rem}
.stat{background:var(--fond);border-radius:.5rem;padding:1.4rem 1.4rem 1.2rem;position:relative;overflow:hidden;display:flex;flex-direction:column}
.stat::before{content:"";position:absolute;left:0;top:0;height:.32rem;width:100%;background:var(--bleu);transform:scaleX(0);transform-origin:left;transition:transform 1s var(--ease) calc(var(--d) + 200ms)}
.s.in .stat::before{transform:none}
.cpt{font-size:3.6rem;font-weight:800;line-height:1;letter-spacing:-.15rem;color:var(--bleu);font-variant-numeric:tabular-nums;white-space:nowrap}
.stat p{font-size:1rem;line-height:1.4;margin:.7rem 0 .8rem;font-weight:600}
.stat small{margin-top:auto;font-size:.7rem;color:var(--doux)}

/* cible */
.cible-g{display:grid;grid-template-columns:1fr 1.05fr 1.05fr;gap:1.2rem;align-items:stretch}
.seg-txt .big{font-size:1.6rem;font-weight:700;line-height:1.2;margin-bottom:.8rem}
.seg-txt p{font-size:.95rem;line-height:1.5;color:var(--gris)}
.anti{margin-top:1.2rem;font-size:.85rem;line-height:1.45;background:#fbeaea;border-left:.25rem solid var(--rouge);padding:.7rem .9rem;border-radius:0 .4rem .4rem 0}
.persona{background:#fff;border-radius:.6rem;padding:1.3rem;box-shadow:inset 0 0 0 1px var(--filet);position:relative;transition:transform .3s var(--ease),box-shadow .3s}
.persona.cible{box-shadow:inset 0 0 0 .14rem var(--bleu)}
.s.in .persona:hover{transform:translateY(-.3rem);box-shadow:inset 0 0 0 .14rem var(--noir),0 1rem 2rem rgba(0,0,0,.08)}
.badge{position:absolute;top:-.7rem;right:1rem;background:var(--jaune);font-size:.7rem;font-weight:800;padding:.2rem .6rem}
.p-tete{display:flex;gap:.9rem;align-items:center;margin-bottom:.9rem}
.av{width:3.2rem;height:3.2rem;border-radius:50%;background:var(--bleu);color:#fff;font-weight:800;font-size:1.4rem;display:grid;place-items:center;flex:none}
.persona:not(.cible) .av{background:var(--noir)}
.p-tete h3{font-size:1.3rem}.p-tete p{font-size:.78rem;color:var(--gris);line-height:1.35}
.p-budget{font-size:.85rem;color:var(--gris);margin-bottom:.6rem}.p-budget b{font-size:1.8rem;color:var(--noir);margin-right:.3rem}
.persona ul{list-style:none;font-size:.85rem;line-height:1.45}.persona li{padding:.25rem 0 .25rem 1rem;position:relative}
.persona li::before{content:"";position:absolute;left:0;top:.7rem;width:.4rem;height:.4rem;border-radius:50%;background:var(--jaune)}
.p-bloque{margin-top:.7rem;font-size:.82rem;line-height:1.45;color:var(--gris)}

/* positionnement */
.quatre{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
.q{background:var(--fond);border-radius:.5rem;padding:1.3rem}
.q span{display:grid;place-items:center;width:2.2rem;height:2.2rem;border-radius:50%;background:var(--noir);color:#fff;font-weight:800;font-size:.9rem;margin-bottom:.8rem}
.q h4{font-size:1.15rem;margin-bottom:.4rem}.q p{font-size:.92rem;line-height:1.5;color:var(--gris)}
.promesse{margin-top:1.6rem;background:var(--jaune);border-radius:.6rem;padding:1.6rem 2rem;display:flex;align-items:center;gap:2rem}
.promesse small{font-size:.75rem;font-weight:800;text-transform:uppercase;letter-spacing:.08rem;flex:none}
.promesse p{font-size:2.3rem;font-weight:800;letter-spacing:-.08rem;line-height:1.1}

/* piliers */
.piliers{display:grid;grid-template-columns:repeat(3,1fr);gap:1.2rem}
.pil{background:#fff;border-radius:.6rem;padding:1.8rem 1.6rem;position:relative;overflow:hidden;min-height:16rem;transition:transform .3s var(--ease)}
.pil::after{content:"";position:absolute;left:0;bottom:0;height:.4rem;width:100%;background:var(--bleu);transform:scaleX(0);transform-origin:left;transition:transform .9s var(--ease) calc(var(--d) + 300ms)}
.pil:nth-child(2)::after{background:var(--jaune)}.pil:nth-child(3)::after{background:var(--noir)}
.s.in .pil::after{transform:none}.s.in .pil:hover{transform:translateY(-.3rem)}
.pil-n{font-size:3.4rem;font-weight:800;color:var(--bleu);letter-spacing:-.15rem;line-height:1}
.pil h3{font-size:1.4rem;margin:1rem 0 .6rem;line-height:1.2}.pil p{font-size:.98rem;line-height:1.5;color:var(--gris)}

/* proposition */
.tuiles{display:grid;grid-template-columns:repeat(4,1fr);gap:.9rem}
.tuile{background:var(--fond);border-radius:.5rem;padding:1.1rem 1.1rem 1rem;display:flex;flex-direction:column;transition:transform .3s var(--ease),box-shadow .3s}
.s.in .tuile:hover{transform:translateY(-.25rem);box-shadow:0 .8rem 1.6rem rgba(0,0,0,.08)}
.t-n{font-size:.75rem;font-weight:800;color:var(--bleu)}
.tuile h4{font-size:1.05rem;line-height:1.25;margin:.4rem 0 .35rem}.tuile p{font-size:.82rem;line-height:1.45;color:var(--gris);margin-bottom:.7rem}
.t-f{margin-top:auto;display:flex;gap:.35rem}
.fbtn{font-size:.72rem;font-weight:800;padding:.25rem .6rem;border-radius:1rem;background:#e2e2e2;transition:transform .2s,box-shadow .2s}
.fbtn.Must{background:var(--jaune)}.fbtn.Should{background:var(--bleu);color:#fff}
.fbtn:hover{transform:translateY(-.1rem);box-shadow:0 .3rem .7rem rgba(0,0,0,.18)}
.barre-t{background:#fbeaea!important}.barre-t .t-n{color:var(--rouge)}
.barre-t s{text-decoration:none;background:linear-gradient(var(--rouge),var(--rouge)) no-repeat 0 55%/0 .14rem;transition:background-size .8s var(--ease) 1.6s}
.s.in .barre-t s{background-size:100% .14rem}

/* pièce projetée */
.piece{display:grid;grid-template-columns:1fr 1fr;gap:3rem;align-items:center}
.sol{aspect-ratio:4/3;background:#1b2430;border-radius:.6rem;position:relative;overflow:hidden;transform-style:preserve-3d}
.s.in .sol{transform:perspective(60rem) rotateX(28deg)!important}
.grille{position:absolute;inset:0;background-image:linear-gradient(rgba(255,218,26,.25) 1px,transparent 1px),linear-gradient(90deg,rgba(255,218,26,.25) 1px,transparent 1px);background-size:2rem 2rem;
  opacity:0;transition:opacity 1.2s .6s}
.s.in .grille{opacity:1;animation:balaye 4s linear 1.2s infinite}
@keyframes balaye{to{background-position:0 2rem}}
.meuble{position:absolute;border:.15rem solid #fff;border-radius:.2rem;display:grid;place-items:center;opacity:0;transform:scale(.6);transition:opacity .6s,transform .7s cubic-bezier(.3,1.6,.5,1)}
.meuble span{font-size:.7rem;font-weight:800;color:#fff;text-transform:uppercase;letter-spacing:.05rem}
.m1{left:8%;top:12%;width:34%;height:30%;transition-delay:1s}.m2{right:10%;top:15%;width:22%;height:46%;transition-delay:1.3s;border-style:dashed;opacity:.5}
.m3{left:22%;bottom:12%;width:40%;height:24%;background:rgba(0,88,163,.85);border-color:var(--jaune);transition-delay:1.8s}
.s.in .meuble{opacity:1;transform:none}.s.in .m2{opacity:.55}
.echelle{position:absolute;right:.8rem;bottom:.6rem;font-size:.7rem;color:var(--jaune);font-weight:800}
.pe{display:flex;gap:1rem;margin-bottom:1.1rem}
.pe>span{flex:none;width:2.4rem;height:2.4rem;border-radius:50%;background:var(--jaune);font-weight:800;display:grid;place-items:center}
.pe h4{font-size:1.15rem;margin-bottom:.2rem}.pe p{font-size:.95rem;color:var(--gris);line-height:1.45}
.mini-stats{display:grid;grid-template-columns:1fr 1fr;gap:1rem;margin-top:.6rem;border-top:1px solid var(--filet);padding-top:1rem}
.mini-stats .cpt{font-size:2.4rem}.mini-stats p{font-size:.8rem;color:var(--gris);line-height:1.4;margin-top:.3rem}

/* campagne : galerie horizontale */
.gal{height:520vh;display:block;background:var(--noir);color:#fff}
.sticky{position:sticky;top:0;height:100vh;overflow:hidden;display:flex;flex-direction:column;justify-content:center;padding-top:var(--hd)}
.wrap-l{padding:0 4.5rem;max-width:80rem;margin:0 auto;width:100%}
.gal .sur{color:#aaa}.gal .num{background:var(--jaune);color:var(--noir)}
.gal .h{margin-bottom:.6rem}
.gal-lead{font-size:1rem;color:#bbb;max-width:52rem;line-height:1.5}
.rail{display:flex;gap:1.4rem;padding:1.4rem 4.5rem 1rem;will-change:transform}
.pdt{flex:none;width:37rem;margin:0}
.pdt-img{height:20.8rem;border-radius:.5rem;overflow:hidden;background:#fff}
.pdt-img img{width:100%;height:100%;object-fit:cover;display:block;transform:scale(1.12);transition:transform 1.2s var(--ease)}
.pdt.vu .pdt-img img{transform:scale(1)}
.pdt.carre .pdt-img img{object-fit:contain}
.pdt figcaption{display:flex;align-items:baseline;gap:1rem;margin-top:.8rem}
.pdt figcaption b{font-size:1.3rem;font-weight:800;letter-spacing:.02rem}
.pdt figcaption span{font-size:.9rem;color:#bbb;flex:1}
.pdt figcaption em{font-style:normal;font-weight:800;font-size:1.3rem;background:var(--jaune);color:var(--noir);padding:.05rem .5rem}
.fin-rail{width:26rem;height:20.8rem;border-radius:.5rem;background:var(--jaune);color:var(--noir);display:flex;flex-direction:column;justify-content:center;padding:2.4rem}
.fin-rail p{font-size:2.6rem;font-weight:800;letter-spacing:-.08rem;line-height:1.05}.fin-rail small{font-size:1rem;font-weight:700;margin-top:1rem}
.gal-pied{display:flex;align-items:center;gap:1.4rem;padding:0 4.5rem;font-size:.72rem;color:#888}
.gal-barre{width:12rem;height:.2rem;background:#333;flex:none}.gal-barre i{display:block;height:100%;background:var(--jaune);transform-origin:left;transform:scaleX(0)}

/* vidéo */
.vd .wrap{align-items:center;text-align:center}.vd .h{margin-left:auto;margin-right:auto}.vd .sur{justify-content:center}
.video{position:relative;width:min(56rem,100%);aspect-ratio:16/9;border-radius:.6rem;overflow:hidden;background:#000;box-shadow:0 2rem 4rem rgba(0,0,0,.18)}
.video video{width:100%;height:100%;display:block;object-fit:cover}
.play{position:absolute;inset:0;margin:auto;width:5.5rem;height:5.5rem;border-radius:50%;background:var(--jaune);display:grid;place-items:center;transition:transform .3s var(--ease),opacity .3s}
.play svg{width:2.4rem;fill:var(--noir);margin-left:.3rem}
.play::before{content:"";position:absolute;inset:0;border-radius:50%;border:.2rem solid var(--jaune);animation:pulse 2s var(--ease) infinite}
@keyframes pulse{to{transform:scale(1.6);opacity:0}}
.play:hover{transform:scale(1.08)}.video.joue .play{opacity:0;pointer-events:none;transform:scale(.6)}
.vd .src{margin-left:auto;margin-right:auto}

/* viralité */
.boucle{position:relative;height:30rem;max-width:62rem;margin:0 auto;width:100%}
.cercle{position:absolute;left:50%;top:50%;width:12.5rem;height:12.5rem;margin:-6.25rem 0 0 -6.25rem}
.cercle svg{width:100%;height:100%;transform:rotate(-90deg)}
.cercle circle{fill:none;stroke:var(--bleu);stroke-width:2;stroke-dasharray:553;stroke-dashoffset:553;transition:stroke-dashoffset 2.4s var(--ease) .4s}
.s.in .cercle circle{stroke-dashoffset:0}
.fl{position:absolute;left:50%;top:-.9rem;margin-left:-.8rem;font-size:1.6rem;color:var(--bleu);font-weight:800}
.c-centre{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.c-centre b{font-size:2.2rem;font-weight:800;color:var(--bleu);letter-spacing:-.1rem}.c-centre small{font-size:.8rem;max-width:9rem;color:var(--gris)}
.s.in .cercle{animation:tourne 30s linear 3s infinite}.s.in .cercle .c-centre{animation:tourne 30s linear 3s infinite reverse}
@keyframes tourne{to{transform:rotate(360deg)}}
.b-pt{position:absolute;width:19rem;background:#fff;border-radius:.5rem;padding:1rem 1.1rem;box-shadow:0 .6rem 1.6rem rgba(0,0,0,.07)}
.b-pt span{display:inline-grid;place-items:center;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--jaune);font-weight:800;font-size:.85rem;margin-bottom:.4rem}
.b-pt h4{font-size:1.05rem;margin-bottom:.25rem}.b-pt p{font-size:.82rem;line-height:1.45;color:var(--gris)}
.p0{left:50%;top:0;transform:translate(-50%,0)}.p1{right:2rem;top:50%;margin-top:-4rem}.p2{left:50%;bottom:0;margin-left:-9.5rem}.p3{left:2rem;top:50%;margin-top:-4rem}
.s .p0.r{transform:translate(-50%,1.2rem) scale(.95)}.s.in .p0.r{transform:translate(-50%,0)}

/* objectifs */
.objs{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
.obj{background:var(--fond);border-radius:.5rem;padding:1.3rem;display:flex;flex-direction:column;border-top:.35rem solid var(--bleu)}
.obj:nth-child(2){border-color:var(--jaune)}.obj:nth-child(3){border-color:var(--noir)}.obj:nth-child(4){border-color:#9bb8d6}
.obj small{font-size:.72rem;font-weight:800;text-transform:uppercase;letter-spacing:.08rem;color:var(--doux)}
.obj b{font-size:3.6rem;font-weight:800;color:var(--bleu);letter-spacing:-.15rem;line-height:1.1;margin:.3rem 0}
.obj>p{font-size:.95rem;line-height:1.4;font-weight:600}
.kpi-l{margin-top:.8rem;font-size:.78rem;color:var(--gris);line-height:1.4}.kpi-l span{font-size:.65rem;font-weight:800;background:var(--noir);color:#fff;padding:.08rem .35rem;margin-right:.35rem}
.rep{margin-top:auto;padding-top:.8rem;font-size:.72rem;color:var(--doux);line-height:1.4}

/* arbitrages */
.arbs{display:flex;flex-direction:column;gap:.8rem}
.arb{display:grid;grid-template-columns:1fr auto 1fr 1.5fr;gap:1rem;align-items:center;background:#fff;border-radius:.5rem;padding:1rem 1.2rem}
.arb small{font-size:.65rem;font-weight:800;text-transform:uppercase;letter-spacing:.08rem}
.arb-oui small{color:var(--bleu)}.arb-non small{color:var(--rouge)}
.arb h4{font-size:1rem;line-height:1.3}.arb-non h4{color:var(--doux);text-decoration:line-through;text-decoration-color:var(--rouge)}
.vs{width:2.2rem;height:2.2rem;border-radius:50%;background:var(--noir);color:#fff;font-size:.75rem;font-weight:800;display:grid;place-items:center;transform:scale(0) rotate(-90deg);transition:transform .6s cubic-bezier(.3,1.6,.5,1) calc(var(--d) + 400ms)}
.s.in .vs{transform:none}
.arb p{font-size:.82rem;line-height:1.45;color:var(--gris)}
.exclu{margin-top:1.2rem;display:flex;flex-wrap:wrap;gap:.6rem 1.4rem;font-size:.85rem;align-items:baseline}
.exclu b{font-size:.75rem;text-transform:uppercase;letter-spacing:.08rem;color:var(--rouge)}
.exclu span{color:var(--gris)}.exclu s{color:var(--noir);font-weight:700;text-decoration-color:var(--rouge)}

/* backlog */
.bk-kpis{display:grid;grid-template-columns:repeat(4,1fr);gap:1rem}
.kpi{background:var(--fond);padding:1.1rem 1.3rem;border-radius:.5rem}
.kpi .cpt{font-size:3.4rem}.kpi span{display:block;font-size:1rem;font-weight:700;color:var(--gris);margin-top:.2rem}
.barre{display:flex;gap:.3rem;margin-top:1.1rem;height:3rem}
.seg{flex:var(--f);display:flex;align-items:center;justify-content:center;gap:.5rem;font-weight:700;font-size:1rem;border-radius:.4rem;transform:scaleX(0);transform-origin:left;transition:transform 1s var(--ease) var(--d)}
.s.in .seg{transform:none}
.seg b{font-size:1.4rem}.seg.Must{background:var(--jaune)}.seg.Should{background:var(--bleu);color:#fff}.seg.Could{background:#e2e2e2}
.etapes{display:grid;grid-template-columns:repeat(5,1fr);gap:1rem;margin-top:1.8rem}
.et-n{display:grid;place-items:center;width:2.3rem;height:2.3rem;border-radius:50%;background:var(--jaune);font-weight:800;margin-bottom:.6rem;transform:scale(0);transition:transform .6s cubic-bezier(.3,1.6,.5,1) var(--d)}
.s.in .et-n{transform:none}
.et b{display:block;font-size:1.05rem;margin-bottom:.2rem}.et p{font-size:.85rem;color:var(--gris);line-height:1.4}

/* explorateur */
.xp .h{margin-bottom:1.2rem}
.outils{display:flex;gap:1rem;align-items:center;margin-bottom:1rem}
.recherche{flex:1;display:flex;align-items:center;gap:.7rem;height:2.9rem;background:var(--fond);border-radius:2rem;padding:0 1.2rem;transition:box-shadow .2s,background .2s}
.recherche:hover{background:#ececec}.recherche:focus-within{box-shadow:inset 0 0 0 .12rem var(--bleu);background:#fff}
.recherche svg{width:1.2rem;fill:var(--gris);flex:none}
.recherche input{flex:1;border:0;background:none;font:inherit;font-size:.9rem;outline:none;color:var(--noir)}
.chips{display:flex;gap:.5rem}
.chip-f{height:2.9rem;padding:0 1.1rem;border-radius:2rem;font-weight:700;font-size:.88rem;box-shadow:inset 0 0 0 1px var(--filet);background:#fff;transition:background .25s,color .25s,box-shadow .25s,transform .15s}
.chip-f span{font-size:.75rem;color:var(--doux);margin-left:.2rem}
.chip-f:hover{box-shadow:inset 0 0 0 1px var(--noir)}.chip-f:active{transform:scale(.95)}
.chip-f.on{background:var(--noir);color:#fff;box-shadow:none}.chip-f.on span{color:#bbb}
.cards{display:grid;grid-template-columns:repeat(5,1fr);gap:.8rem;align-content:start;min-height:22rem}
.card{display:flex;flex-direction:column;text-align:left;border-radius:.4rem;overflow:hidden;background:#fff;box-shadow:inset 0 0 0 1px var(--filet);
  transition:opacity .8s var(--ease) var(--d),transform .8s var(--ease) var(--d),box-shadow .25s}
.card.vu{transition:opacity .35s var(--ease),transform .45s var(--ease),box-shadow .25s}
.card-top{display:flex;justify-content:space-between;align-items:center;padding:.5rem .8rem;height:3rem;background:var(--fond)}
.card-id{font-size:1.6rem;font-weight:800;letter-spacing:-.08rem;line-height:1;transition:transform .35s var(--ease)}
.card.Must .card-top{background:#fff6c7}.card.Should .card-top{background:var(--bleuc)}.card.Should .card-id{color:var(--bleu)}
.card-bas{padding:.5rem .8rem .55rem;display:flex;flex-direction:column;gap:.3rem;flex:1;min-height:4.9rem}
.card-nom{font-size:.85rem;font-weight:700;line-height:1.28}
.card-meta{margin-top:auto;display:flex;justify-content:space-between;align-items:center;font-size:.65rem;color:var(--doux);font-weight:700;padding-top:.2rem}
.rond{width:1.9rem;height:1.9rem;border-radius:50%;background:var(--bleu);display:grid;place-items:center;flex:none;transition:transform .35s var(--ease),background .2s}
.rond svg{width:1.1rem;fill:#fff}
.card:hover{box-shadow:inset 0 0 0 1px var(--noir),0 .6rem 1.4rem rgba(0,0,0,.1)}
.s.in .card.vu:hover{transform:translateY(-.25rem)}
.card:hover .card-id{transform:scale(1.08) translateX(.1rem)}.card:hover .rond{transform:rotate(90deg);background:var(--bleu-f)}
.card:hover .card-nom{text-decoration:underline;text-underline-offset:.15rem}
.card.cache{display:none}.vide{font-size:1rem;color:var(--doux);padding:2rem 0}

/* matrice */
.mat{display:grid;grid-template-columns:8rem repeat(3,1fr);gap:.6rem}
.ax{font-weight:800;font-size:.95rem;color:var(--gris);display:flex;align-items:center;justify-content:center}.ax.v{justify-content:flex-start}
.case{background:var(--fond);border-radius:.5rem;padding:.6rem;display:flex;flex-wrap:wrap;align-content:flex-start;gap:.45rem;min-height:6rem}
.mchip{display:inline-flex;flex-direction:column;text-align:left;border-radius:.35rem;padding:.35rem .6rem;background:#e2e2e2;max-width:100%;
  transition:opacity .7s var(--ease) var(--d),transform .7s var(--ease) var(--d),box-shadow .2s}
.mchip.vu{transition:opacity .3s,transform .25s var(--ease),box-shadow .2s}
.mchip b{font-size:.9rem}.mchip small{font-size:.72rem;font-weight:600;line-height:1.25}
.mchip.Must{background:var(--jaune)}.mchip.Should{background:var(--bleu);color:#fff}
.s.in .mchip.vu:hover{transform:translateY(-.15rem);box-shadow:0 .4rem 1rem rgba(0,0,0,.15)}
.legende{display:flex;gap:.6rem;align-items:center;margin-top:.9rem;flex-wrap:wrap}.legende span:last-child{font-size:.8rem;color:var(--gris);margin-left:.6rem}

/* risques */
.risques{display:grid;grid-template-columns:repeat(4,1fr);gap:.8rem}
.rq{background:var(--fond);border-radius:.5rem;padding:1rem 1.1rem;display:flex;flex-direction:column;position:relative;overflow:hidden}
.rq::before{content:"";position:absolute;left:0;top:0;bottom:0;width:.25rem;background:var(--rouge);transform:scaleY(0);transform-origin:top;transition:transform .7s var(--ease) calc(var(--d) + 300ms)}
.s.in .rq::before{transform:none}
.rq h4{font-size:.98rem;line-height:1.3;margin-bottom:.4rem}.rq p{font-size:.8rem;line-height:1.45;color:var(--gris);margin-bottom:.7rem}
.qui{margin-top:auto;align-self:flex-start;font-size:.7rem;font-weight:800;padding:.15rem .6rem;border-radius:1rem;background:var(--noir);color:#fff}
.qui.Loris{background:var(--bleu)}.qui.Tobias{background:var(--jaune);color:var(--noir)}

/* trajectoire */
.tl{display:grid;grid-template-columns:repeat(4,1fr);gap:1.2rem;position:relative;padding-top:1.4rem}
.tl-ligne{position:absolute;left:0;right:0;top:1.95rem;height:.2rem;background:var(--noir);transform:scaleX(0);transform-origin:left;transition:transform 1.6s var(--ease) .3s}
.s.in .tl-ligne{transform:none}
.jal .pt{display:block;width:1.3rem;height:1.3rem;border-radius:50%;background:var(--jaune);border:.2rem solid var(--noir);margin-bottom:.8rem;position:relative}
.jal b{font-size:1.6rem;font-weight:800;color:var(--bleu);letter-spacing:-.05rem}
.jal h4{font-size:1.1rem}.jal p{font-size:.85rem;color:var(--gris);line-height:1.45;margin:.3rem 0}.jal small{font-size:.75rem;font-weight:700}
.budget{display:grid;grid-template-columns:1fr 1.6fr;gap:2rem;margin-top:2rem;align-items:start}
.bud-tete small{font-size:.72rem;font-weight:800;text-transform:uppercase;letter-spacing:.06rem;color:var(--doux)}
.bud-tete b{display:block;font-size:2.2rem;font-weight:800;letter-spacing:-.08rem;margin:.3rem 0}
.bud-tete p{font-size:.82rem;color:var(--gris);line-height:1.45}
.bl{display:grid;grid-template-columns:11rem 1fr 9rem;gap:.8rem;align-items:center;font-size:.82rem;padding:.22rem 0}
.bl-n{font-weight:700}.bl-v{text-align:right;color:var(--gris);font-variant-numeric:tabular-nums}
.bl-b{height:.7rem;background:#e8e8e8;border-radius:1rem;position:relative;overflow:hidden}
.bl-b i{position:absolute;left:0;top:0;bottom:0;width:var(--w2);background:linear-gradient(90deg,var(--bleu) 0 calc(100% * var(--w) / var(--w2)),#9bb8d6 0);
  border-radius:1rem;transform:scaleX(0);transform-origin:left;transition:transform 1.1s var(--ease) var(--d)}
.s.in .bl-b i{transform:none}

/* hypothèses */
.hl{list-style:none;max-width:62rem}
.hl li{font-size:1.08rem;line-height:1.45;padding:.8rem 0 .8rem 2.3rem;border-bottom:1px solid var(--filet);position:relative}
.hl li::before{content:"?";position:absolute;left:0;top:.8rem;width:1.5rem;height:1.5rem;border-radius:50%;background:var(--bleu);color:#fff;font-size:.8rem;font-weight:800;display:grid;place-items:center}

/* fiche latérale */
.voile{position:fixed;inset:0;background:rgba(17,17,17,.45);z-index:80;opacity:0;pointer-events:none;transition:opacity .4s var(--ease-ikea)}
.fiche{position:fixed;top:0;right:0;bottom:0;width:min(44rem,92vw);background:#fff;z-index:90;transform:translateX(102%);transition:transform .55s var(--ease),visibility 0s .55s;
  display:flex;flex-direction:column;box-shadow:-1rem 0 3rem rgba(0,0,0,.15);visibility:hidden}
body.fiche-on .voile{opacity:1;pointer-events:auto}body.fiche-on .fiche{transform:none;visibility:visible;transition:transform .55s var(--ease)}
.fiche-hd{display:flex;align-items:center;gap:.8rem;padding:1.1rem 1.6rem;border-bottom:1px solid var(--filet)}
.fiche-hd .t{display:flex;align-items:center;gap:.6rem}
.fiche-hd .ico{background:var(--fond)}.fiche-hd .ico:hover{background:#e6e6e6}
.fiche-corps{flex:1;overflow-y:auto;padding:1.4rem 1.8rem 1.8rem;overscroll-behavior:contain}
.fiche-corps>*{animation:entre .6s var(--ease) both}
.fiche-corps>*:nth-child(2){animation-delay:.05s}.fiche-corps>*:nth-child(3){animation-delay:.1s}.fiche-corps>*:nth-child(n+4){animation-delay:.15s}
@keyframes entre{from{opacity:0;transform:translateY(1rem)}}
.fiche h3{font-size:1.75rem;line-height:1.15;letter-spacing:-.04rem;margin:.1rem 0 .5rem}
.ve{font-size:.85rem;color:var(--gris);margin-bottom:.4rem}
.refs-l{display:flex;flex-wrap:wrap;gap:.4rem;margin:.6rem 0}
.refs-l span{font-size:.72rem;background:var(--fond);border-radius:1rem;padding:.25rem .7rem;font-weight:600}
.fiche h5{font-size:.72rem;text-transform:uppercase;letter-spacing:.06rem;color:var(--doux);margin:1.2rem 0 .5rem}
.usl{font-size:.95rem;line-height:1.5;margin-bottom:.55rem}.usl b{color:var(--bleu)}
.usid{display:inline-block;background:var(--noir);color:#fff;font-size:.7rem;font-weight:800;padding:.12rem .5rem;border-radius:1rem;margin-right:.55rem;vertical-align:.1rem}
.gk{border-radius:.5rem;background:var(--fond);padding:.55rem .9rem .55rem 1.15rem;position:relative;overflow:hidden}
.gk::before{content:"";position:absolute;left:0;top:0;bottom:0;width:.25rem;background:var(--jaune)}
.gk-l{display:grid;grid-template-columns:8.6rem 1fr;gap:.8rem;font-size:.9rem;line-height:1.42;padding:.28rem 0}.gk-l b{color:var(--bleu)}
.gk-brut{font-size:.9rem;background:var(--fond);padding:.7rem;border-radius:.5rem}
.info{border-left:.25rem solid var(--bleu);padding:.1rem 0 .1rem 1rem;margin-top:1rem}.info.rouge{border-color:var(--rouge)}
.info h5{color:var(--bleu);margin:0 0 .3rem}.info.rouge h5{color:var(--rouge)}
.info p{font-size:.86rem;line-height:1.5;color:var(--gris)}.info p b{color:var(--noir)}
.fiche-pied{display:flex;justify-content:space-between;padding:1rem 1.6rem;border-top:1px solid var(--filet)}
.btn-s{display:inline-flex;align-items:center;gap:.5rem;height:2.7rem;padding:0 1.2rem;border-radius:2rem;font-weight:700;font-size:.85rem;box-shadow:inset 0 0 0 1px var(--doux);transition:box-shadow .2s,transform .15s,background .2s}
.btn-s:hover{box-shadow:inset 0 0 0 .12rem var(--noir)}.btn-s:active{transform:scale(.96)}
.btn-s svg{width:1rem;fill:currentColor;transition:transform .3s var(--ease)}.btn-s.prec svg{transform:scaleX(-1)}
.btn-s.suiv:hover svg{transform:translateX(.25rem)}.btn-s.prec:hover svg{transform:scaleX(-1) translateX(.25rem)}
.btn-s.noir{background:var(--noir);color:#fff;box-shadow:none}.btn-s.noir:hover{background:#333}

/* téléphone */
@media (max-aspect-ratio:1/1){
  html{font-size:2.6vw}.wrap,.wrap-l{padding-left:1.6rem;padding-right:1.6rem}
  .hd nav,.dots{display:none}
  .stats,.quatre,.objs,.risques,.tuiles,.cards,.bk-kpis{grid-template-columns:1fr 1fr}
  .deux,.cible-g,.piliers,.piece,.budget,.tl,.etapes{grid-template-columns:1fr}
  .arb{grid-template-columns:1fr}.boucle{height:auto;display:grid;gap:1rem}.b-pt{position:static;width:auto;margin:0!important;transform:none!important}.cercle{display:none}
  .pdt{width:80vw}.pdt-img{height:45vw}.outils{flex-direction:column;align-items:stretch}
}

/* moins de mouvement */
@media (prefers-reduced-motion:reduce){
  *,*::before,*::after{animation:none!important;transition-duration:.01ms!important;transition-delay:0ms!important}
}

/* impression / PDF */
@media print{
  @page{size:1280px 720px;margin:0}
  html{font-size:16px}
  .hd,#prog,.dots,.voile,.fiche,.scroll-hint,.outils,.notes,.play,.gal-pied{display:none!important}
  .s{min-height:0;height:720px;width:1280px;break-after:page;page-break-after:always;overflow:hidden}
  .wrap{min-height:0;height:720px;padding-top:2.4rem}
  *,*::before,*::after{transition:none!important;animation:none!important}
  .r,.m>span,.seg,.et-n,.tr i,.stat::before,.pil::after,.vs,.rq::before,.tl-ligne,.bl-b i,.meuble,.grille,.pdt-img img{opacity:1!important;transform:none!important}
  .s .sol{transform:perspective(60rem) rotateX(28deg)!important}.m2{opacity:.55!important}
  .cercle circle{stroke-dashoffset:0}.ovale{opacity:1!important;transform:rotate(-14deg)!important}
  .choc mark{background-size:100% 100%}.barre-t s{background-size:100% .14rem}
  .gal{height:720px}.sticky{position:static;height:720px;padding-top:2rem;justify-content:flex-start}
  .rail{display:grid;grid-template-columns:repeat(3,1fr);gap:.8rem;padding:1rem 4.5rem;transform:none!important}
  .pdt{width:auto}.pdt-img{height:9.5rem}.pdt figcaption{margin-top:.3rem}.pdt figcaption b,.pdt figcaption em{font-size:.9rem}.pdt figcaption span{font-size:.7rem}
  .fin-rail{display:none}
}
"""

# ---------------------------------------------------------------- comportement

JS = r"""
const $=(s,c=document)=>c.querySelector(s),$$=(s,c=document)=>[...c.querySelectorAll(s)];
const S=$$('.s'),hd=$('.hd'),prog=$('#prog'),reduit=matchMedia('(prefers-reduced-motion: reduce)').matches;
const F=JSON.parse($('#data').textContent);let cur=0;
const gal=$('.gal'),rail=$('.rail'),pdts=$$('.pdt'),NPDT=pdts.length;

/* points de navigation */
const dots=$('.dots');
S.forEach((s,i)=>{const b=document.createElement('button');b.setAttribute('aria-label',s.dataset.label);
  b.innerHTML='<span>'+s.dataset.label+'</span>';b.onclick=()=>versY(S[i].offsetTop);dots.appendChild(b)});

/* arrêts : le haut de chaque section, plus un arrêt par visuel dans la galerie */
function arrets(){const a=[];S.forEach(s=>{a.push(s.offsetTop);
  if(s===gal){const course=s.offsetHeight-innerHeight;for(let k=1;k<NPDT;k++)a.push(Math.round(s.offsetTop+course*k/(NPDT-1)))}});return a}
let cible=null;addEventListener('scrollend',()=>cible=null);
function versY(y){cible=y;scrollTo({top:y,behavior:reduit?'auto':'smooth'})}
function pas(sens){const y=cible===null?scrollY:cible,a=arrets();
  if(sens>0){const n=a.find(v=>v>y+8);if(n!==undefined)versY(n)}
  else{const p=a.filter(v=>v<y-8).pop();versY(p===undefined?0:p)}}

/* compteurs */
function compte(el){const to=+el.dataset.to,dec=+el.dataset.dec,pre=el.dataset.pre,suf=el.dataset.suf;
  const fmt=v=>pre+(dec?v.toFixed(dec).replace('.',','):Math.round(v))+suf;if(reduit){el.textContent=fmt(to);return}
  const t0=performance.now()+300,dur=1200;el.textContent=fmt(0);
  const tic=t=>{const k=Math.max(0,Math.min(1,(t-t0)/dur));el.textContent=fmt(to*(1-Math.pow(1-k,3)));if(k<1)requestAnimationFrame(tic)};requestAnimationFrame(tic)}

/* apparitions */
const io=new IntersectionObserver(es=>es.forEach(en=>{if(!en.isIntersecting||(en.intersectionRatio<.3&&en.intersectionRect.height<innerHeight*.6))return;const s=en.target;
  if(s.classList.contains('in'))return;s.classList.add('in');$$('.cpt',s).forEach(compte);
  setTimeout(()=>$$('.card,.mchip',s).forEach(c=>c.classList.add('vu')),2200)}),{threshold:[0,.1,.2,.3,.5]});
S.forEach(s=>io.observe(s));

/* défilement : section active, progression, parallaxe, galerie */
let tic=false;
function maj(){tic=false;const y=scrollY,h=innerHeight,max=document.documentElement.scrollHeight-h;
  prog.style.transform=`scaleX(${max>0?y/max:0})`;
  let i=0;S.forEach((s,k)=>{if(s.offsetTop<=y+h*.45)i=k});
  if(i!==cur||!S[i].classList.contains('actif')){cur=i;S.forEach((s,k)=>s.classList.toggle('actif',k===i));
    $$('.dots button').forEach((b,k)=>b.classList.toggle('on',k===i));
    const s=S[i];document.body.classList.toggle('sombre',s.classList.contains('hero')||s===gal);
    hd.classList.toggle('cache',s.classList.contains('hero'));
    $$('.hd nav a').forEach(a=>a.classList.toggle('on',(a.dataset.g||'').split(' ').includes(s.id)))}
  $$('.hero').forEach(s=>{const r=s.getBoundingClientRect();$$('.ovale',s).forEach((o,k)=>o.style.setProperty('--py',(-r.top*(k?.15:.35))+'px'))});
  if(gal){const r=gal.getBoundingClientRect(),course=gal.offsetHeight-h,p=Math.max(0,Math.min(1,-r.top/course));
    const dx=rail.scrollWidth-innerWidth;rail.style.transform=`translateX(${-p*dx}px)`;$('.gal-barre i').style.transform=`scaleX(${p})`;
    pdts.forEach((el,k)=>{const b=el.getBoundingClientRect();if(b.left<innerWidth*.85&&r.top<h*.5)el.classList.add('vu')})}}
addEventListener('scroll',()=>{if(!tic){tic=true;requestAnimationFrame(maj)}},{passive:true});addEventListener('resize',maj);

/* clics */
document.addEventListener('click',ev=>{
  const g=ev.target.closest('[data-go]');if(g){ev.preventDefault();const v=g.dataset.go;if(v==='next')pas(1);else versY($(v).offsetTop);return}
  const a=ev.target.closest('.hd nav a');if(a){ev.preventDefault();versY($('#'+a.dataset.s).offsetTop);return}
  const o=ev.target.closest('[data-open]');if(o){ouvre(o.dataset.open);return}
  const c=ev.target.closest('.card');if(c)ouvre(c.dataset.id)});

/* clavier */
addEventListener('keydown',ev=>{if(ev.target.matches('input,video'))return;
  const k=ev.key,on=document.body.classList.contains('fiche-on');
  if(on){if(k==='Escape')ferme();else if(k==='ArrowRight'){ev.preventDefault();voisin(1)}else if(k==='ArrowLeft'){ev.preventDefault();voisin(-1)}return}
  if(['ArrowDown','ArrowRight','PageDown',' '].includes(k)){if(k===' '&&ev.target.matches('button'))return;ev.preventDefault();pas(1)}
  else if(['ArrowUp','ArrowLeft','PageUp'].includes(k)){ev.preventDefault();pas(-1)}
  else if(k==='Home'){ev.preventDefault();versY(0)}else if(k==='End'){ev.preventDefault();versY(document.documentElement.scrollHeight)}
  else if(k==='f'||k==='F')plein();else if(k==='n'||k==='N')document.body.classList.toggle('np')});
function plein(){document.fullscreenElement?document.exitFullscreen():document.documentElement.requestFullscreen()}
$('#plein').onclick=plein;

/* vidéo */
const vid=$('#vid'),vbox=$('.video');
$('.play').onclick=()=>{vid.play();vbox.classList.add('joue')};
vid.addEventListener('play',()=>vbox.classList.add('joue'));vid.addEventListener('ended',()=>vbox.classList.remove('joue'));

/* filtres et recherche (animation FLIP) */
const cards=$$('.card'),q=$('#q');let filtre='tous';
function applique(){const avant=new Map(cards.map(c=>[c,c.getBoundingClientRect()]));const t=q.value.trim().toLowerCase();let n=0;
  cards.forEach(c=>{const ok=(filtre==='tous'||c.dataset.prio===filtre)&&(!t||c.dataset.txt.includes(t));c.classList.toggle('cache',!ok);c.classList.add('vu');if(ok)n++});
  $('#vide').hidden=n>0;if(reduit)return;
  cards.forEach(c=>{if(c.classList.contains('cache'))return;const a=avant.get(c),b=c.getBoundingClientRect();
    c.animate(a.width===0?[{opacity:0,transform:'scale(.85)'},{opacity:1,transform:'none'}]:[{transform:`translate(${a.left-b.left}px,${a.top-b.top}px)`},{transform:'none'}],
      {duration:500,easing:'cubic-bezier(.2,.8,.2,1)'})})}
$$('.chip-f').forEach(b=>b.onclick=()=>{filtre=b.dataset.f;$$('.chip-f').forEach(x=>{x.classList.toggle('on',x===b);x.setAttribute('aria-pressed',x===b)});applique()});
q.addEventListener('input',applique);

/* fiche latérale */
const fiche=$('.fiche'),corps=$('.fiche-corps');let fid=null,retour=null;
const esc=t=>t.replace(/[&<>"]/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}[c]));
function ouvre(id){const f=F.find(x=>x.id===id);if(!f)return;fid=id;if(!document.body.classList.contains('fiche-on'))retour=document.activeElement;
  $('.fiche-hd .t').innerHTML=`<span class="tag ${f.prio}">${f.prio}</span><b>${f.id}</b>`;
  let h=`<h3>${esc(f.nom)}</h3><p class="ve">Valeur ${f.valeur.toLowerCase()} · effort ${f.effort.toLowerCase()}</p><div class="refs-l">${f.refsNoms.map(r=>`<span>${esc(r)}</span>`).join('')}</div>`;
  f.us.forEach((u,k)=>{h+=`<div><h5>User story ${k+1}</h5><p class="usl"><span class="usid">US ${f.id}.${k+1}</span>${u.us}</p>`+
    (u.g?`<div class="gk">${['Étant donné que','Quand','Alors'].map((m,j)=>`<div class="gk-l"><b>${m}</b><span>${esc(u.g[j])}</span></div>`).join('')}</div>`:`<p class="gk-brut">${esc(u.brut)}</p>`)+`</div>`});
  h+=`<div class="info" style="margin-top:1.4rem"><h5>Pourquoi ${f.prio}</h5><p>${esc(f.why)}</p></div><div class="info"><h5>Accessibilité · POUR</h5><p>${f.a11y}</p></div>
      <div class="info rouge"><h5>À vérifier</h5><p>${esc(f.manque)}</p></div>`;
  corps.innerHTML=h;corps.scrollTop=0;const i=F.indexOf(f);
  $('.prec').style.visibility=i===0?'hidden':'';$('.suiv').style.visibility=i===F.length-1?'hidden':'';
  document.body.classList.add('fiche-on');fiche.setAttribute('aria-hidden','false');$('.fiche-hd .ico').focus({preventScroll:true})}
function ferme(){document.body.classList.remove('fiche-on');fiche.setAttribute('aria-hidden','true');if(retour)retour.focus({preventScroll:true})}
function voisin(d){const i=F.findIndex(x=>x.id===fid)+d;if(F[i])ouvre(F[i].id)}
$('.voile').onclick=ferme;$('.fiche-hd .ico').onclick=ferme;$('.prec').onclick=()=>voisin(-1);$('.suiv').onclick=()=>voisin(1);
fiche.addEventListener('keydown',ev=>{if(ev.key!=='Tab')return;const f=$$('button',fiche).filter(x=>x.style.visibility!=='hidden');
  const a=f[0],z=f[f.length-1];if(ev.shiftKey&&document.activeElement===a){ev.preventDefault();z.focus()}else if(!ev.shiftKey&&document.activeElement===z){ev.preventDefault();a.focus()}});

if(location.hash&&$(location.hash))scrollTo({top:$(location.hash).offsetTop,behavior:'instant'});
maj();
"""


def page():
    nav = [("brief", "Problème", "brief constat marche"), ("cible", "Cible", "cible positionnement piliers"),
           ("proposition", "Proposition", "proposition piece"), ("campagne", "Campagne", "campagne video viralite"),
           ("objectifs", "Objectifs", "objectifs arbitrages"), ("backlog", "Backlog", "backlog explorer priorisation"),
           ("risques", "Risques et trajectoire", "risques trajectoire verifier")]
    liens = "".join(f'<a href="#{i}" data-s="{i}" data-g="{g}">{e(t)}</a>' for i, t, g in nav)
    return f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="theme-color" content="#0058a3">
<title>IKÉASTRE · IKEA × génération Z</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body>
<div id="prog"></div>
<header class="hd"><img src="{LOGO}" alt="IKEA"><nav aria-label="Parties">{liens}</nav>
<button class="ico" id="plein" aria-label="Plein écran (F)" title="Plein écran (F)">{SVG["ecran"]}</button></header>
<div class="dots" aria-label="Sections"></div>
<main>{''.join(sections())}</main>
<div class="voile"></div>
<aside class="fiche" role="dialog" aria-modal="true" aria-label="Fiche de la fonctionnalité" aria-hidden="true">
<div class="fiche-hd"><span class="t"></span><button class="ico" aria-label="Fermer (Échap)">{SVG["croix"]}</button></div>
<div class="fiche-corps"></div>
<div class="fiche-pied"><button class="btn-s prec">{SVG["fleche"]} Précédente</button><button class="btn-s noir suiv">Suivante {SVG["fleche"]}</button></div>
</aside>
<script type="application/json" id="data">{donnees_js()}</script>
<script>{JS}</script></body></html>"""


if __name__ == "__main__":
    h = ICI / "index.html"
    h.write_text(page(), encoding="utf-8")
    print("Site :", h.name)
    print("PDF :", B.pdf(h, ICI / f"{NOM}.pdf").name)
