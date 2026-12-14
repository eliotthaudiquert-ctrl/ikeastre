"""Présentation « Notre proposition, et pourquoi » (version 3, 9 slides : 4 mises en place, DA de groupe, 16:9).
Chaque slide = ce qu'on propose + pourquoi (preuve chiffrée et sourcée).
Sources : positionnement A3 de Loris (23/11/2026), veille Session 1, et recherches du 24/11/2026 (voir SOURCES.md).
Usage : python presentation.py  →  presentation.html + « Notre proposition IKEA.pdf »"""
import subprocess
import sys
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Notre proposition IKEA"
SLIDES = []


def slide(crumb, corps, sources="", classe=""):
    SLIDES.append((crumb, corps, sources, classe))


def chiffre(valeur, unite, texte, couleur="bleu"):
    return (f'<div class="kpi {couleur}"><div class="val">{valeur}<sup>{unite}</sup></div>'
            f'<p>{texte}</p></div>')




def mise_en_place(num, titre, accroche, etapes, pourquoi, existe, apport):
    """Gabarit commun : ce qu'on propose (étapes) · pourquoi (preuve) · existe déjà → notre apport."""
    items = "".join(f"<li>{x}</li>" for x in etapes)
    return f'''
<div class="eyebrow bleu">Mise en place {num} / 4</div>
<h1 class="h2">{titre}</h1>
<p class="accroche">{accroche}</p>
<div class="duo mt24">
<div class="col-prop"><div class="lab">Comment ça marche</div><ol class="pas">{items}</ol></div>
<div class="col-why"><div class="lab">Pourquoi</div>{pourquoi}</div>
</div>
<div class="bande mt24"><div><span class="ex">existe déjà</span><p>{existe}</p></div>
<div class="fl">→</div><div><span class="nv">notre apport</span><p>{apport}</p></div></div>'''


# 1. Couverture
slide("Couverture", '''
<div class="cover-grid"><div>
<span class="badge bleu">Notre proposition</span>
<h1 class="xl mt16">4 mises en place pour faire venir les jeunes au Compact.</h1>
<ol class="trois mt24">
<li><span><b>La pièce projetée</b></span></li>
<li><span><b>Le prix chez toi</b></span></li>
<li><span><b>La reprise immédiate</b></span></li>
<li><span><b>Le vélo cargo en 2 h</b></span></li>
</ol>
<p class="small mt24">Équipe IKÉASTRE · Loris, Tobias, Eliott · B3CPD · novembre 2026</p>
</div>
<div class="box jaune big"><p class="small" style="color:var(--noir)"><b>Notre promesse aux jeunes</b></p>
<p class="promesse mt8">« À ta mesure, pas au prix du <span style="white-space:nowrap">sur-mesure.</span> »</p></div></div>''', classe="cover")

# 2. Le point de départ
slide("Le point de départ", '''
<div class="eyebrow bleu">Le point de départ</div>
<h1 class="h2">Les jeunes ne bloquent pas sur le prix. Ils bloquent sur l'accès.</h1>
<div class="kpis3 mt32">
''' + chiffre("1/3", "", "Plus d'un ménage de moins de 30 ans sur trois n'a pas de voiture.", "noir") +
      chiffre("79", "%", "des ménages de moins de 30 ans ont emménagé il y a moins de 4 ans : ils se rééquipent souvent.") +
      chiffre("1,4", "/5", "IKEA sur Trustpilot : les plaintes portent sur la livraison (« 80 € de livraison »), les colis et le montage.", "noir") + '''
</div>
<div class="box bleu mt32"><p><b>Donc :</b> une carte −10 % (l'idée du brief) ne règle rien, d'autant qu'IKEA a déjà baissé 450 prix. Il faut rapprocher IKEA des jeunes et simplifier tout ce qui vient après l'achat.</p></div>''',
      "Insee, 25/06/2026 et 21/01/2026 · Trustpilot, consulté le 23/11/2026 · Presse-citron, 02/09/2026")

# 3. Pourquoi des Compact : l'achat additionnel
slide("Pourquoi des Compact", '''
<div class="eyebrow bleu">Pourquoi miser sur les IKEA Compact</div>
<h1 class="h2">En magasin, on repart avec plus que prévu.</h1>
<div class="kpis3 mt32">
''' + chiffre("≈60", "%", "des achats chez IKEA ne sont pas sur la liste de courses des clients, selon le chercheur Alan Penn (UCL).") +
      chiffre("+27", "%", "de dépenses en magasin chez les clients qui mélangent web et magasin, contre +5 % en ligne. Étude France.", "noir") +
      chiffre("72", "%", "des ventes IKEA dans le monde se font encore hors ligne : 28 % seulement passent par le web.") + '''
</div>
<div class="box jaune mt32"><p><b>Ce qu'on en tire :</b> sur le site, on achète ce qu'on est venu chercher. En magasin, on ajoute la lampe, le plaid, les cadres. IKEA prévoit 10 Compact de plus d'ici 2030 : nos 4 mises en place servent à y faire venir les jeunes.</p></div>''',
      "Deseret News, 30/01/2012 (A. Penn) · Criteo Shopper Story France, 2017 · Inter IKEA, 16/10/2025 · IKEA France, 01/06/2026")

# 4. La pièce projetée (14/12/2026 : + garder / remplacer avec la reprise déduite)
slide("1 · La pièce projetée", mise_en_place(1, "La pièce projetée.",
    "Ta pièce à taille réelle, avec tes meubles : tu gardes ou tu remplaces.",
    ["Chez toi, tu scannes ta pièce avec l'appli IKEA, meubles compris.",
     "Au Compact, elle est projetée au sol, à l'échelle 1, avec tes meubles actuels.",
     "Tu choisis quoi garder ou remplacer : la reprise de tes meubles IKEA remplacés se déduit du panier."],
    chiffre("≈60", "%", "des achats IKEA ne sont pas prévus : voir sa pièce en vrai, c'est voir aussi ce qui manque autour.") +
    '<p class="note mt8">La reprise est déduite tout de suite, sur place : elle se dépense dans le magasin.</p>',
    "Des plans projetés à taille réelle (showrooms Lifesize Plans), des tapis projetés au sol chez IKEA (2018), Kreativ qui efface tes meubles, le rachat IKEA.",
    "Tout relier : ta vraie pièce au sol, tu choisis quoi remplacer, la reprise se déduit en direct. Pas trouvé ailleurs dans nos recherches."),
      "App Store, appli IKEA France, 24/11/2026 · Engadget, 22/06/2022 · Lifesize Plans · AV Interactive, 08/05/2018 · ikea.com/fr, page Reprise")

# 5. Le prix chez toi
slide("2 · Le prix chez toi", mise_en_place(2, "Le prix chez toi.",
    "Le vrai prix, livré à ton adresse, dès le rayon.",
    ["En rayon, tu scannes un produit avec l'appli.",
     "Elle affiche le prix livré à ton adresse, montage en option.",
     "Ton panier montre le coût complet, sans surprise à la fin."],
    chiffre("1,4", "/5", "sur Trustpilot : « 80 € de livraison » et des prix qui changent au panier reviennent dans les avis.", "noir") +
    '<p class="note mt8">Connaître le coût complet tôt, c\'est oser compléter son panier.</p>',
    "Le scan en rayon et le passage rapide en caisse dans l'appli. Des tarifs de livraison à partir de 2 € en point relais.",
    "Afficher le coût complet à ton adresse avant de payer, produit par produit."),
      "Trustpilot, consulté le 23/11/2026 · App Store, appli IKEA France, 24/11/2026 · ikea.com/fr, consulté le 24/11/2026")

# 6. La reprise immédiate
slide("3 · La reprise immédiate", mise_en_place(3, "La reprise immédiate.",
    "Tu rapportes un meuble IKEA, tu repars avec un bon à dépenser sur place.",
    ["Tu viens à pied au Compact avec ton ancien meuble IKEA.",
     "On l'estime sur place, au comptoir.",
     "Tu reçois ton bon d'achat tout de suite, à utiliser dans le magasin."],
    chiffre("1/4", "", "des meubles vendus en France serait d'occasion : la reprise garde le jeune chez IKEA au lieu de Leboncoin.", "noir") +
    '<p class="note mt8">Le bon se dépense dans la foulée : c\'est de l\'achat additionnel.</p>',
    "Le rachat des produits IKEA contre un bon d'achat, au service Échanges et Retours, avec une estimation en ligne.",
    "Le faire au Compact, en ville, sans voiture ni démarche avant, avec un bon utilisable tout de suite."),
      "Xerfi citant l'IPEA, 31/08/2026 · ikea.com/fr, page Reprise, consultée le 24/11/2026")

# 7. Le vélo cargo en 2 h
slide("4 · Le vélo cargo en 2 h", mise_en_place(4, "Le vélo cargo en 2 h.",
    "Tu achètes au Compact, c'est chez toi dans 2 heures.",
    ["Tu fais tes achats au Compact, sans te soucier du transport.",
     "Un vélo cargo te livre dans le quartier en 2 h.",
     "Prix fixe, affiché à l'avance."],
    chiffre("1/3", "", "des ménages de moins de 30 ans n'a pas de voiture. Livrés, ils ne sont plus limités à ce qu'ils peuvent porter.") +
    '<p class="note mt8">En face, Leboncoin livre les meubles entre particuliers dès 19,49 €.</p>',
    "IKEA utilise déjà des vélos cargo pour ses magasins de centre-ville, avec l'opérateur Olvo.",
    "L'étendre à chaque Compact, avec un créneau de 2 h et un prix fixe connu avant l'achat."),
      "Insee, 25/06/2026 · Neozone, mis à jour le 22/12/2025 · Ecommerce Nation, 05/05/2025")

# 8. Mesurer et nos limites
slide("Mesurer et tester", '''
<div class="eyebrow bleu">Mesurer et tester</div>
<h1 class="h2">Ce qu'on suivra, et ce qu'il reste à prouver.</h1>
<div class="row mt32" style="gap:40px; align-items:stretch">
<div style="flex:1"><h3>Ce qu'on mesure</h3>
<ul class="q mt8"><li><b>Le panier moyen</b> au Compact, comparé au site.</li>
<li><b>La part des bons de reprise</b> dépensés le jour même.</li>
<li><b>Les ventes</b> après une séance de pièce projetée.</li>
<li><b>Le retour des 18-29 ans</b> chez IKEA à 12-24 mois.</li></ul></div>
<div style="flex:1"><h3>Nos limites, dites franchement</h3>
<ul class="q mt8"><li>Le ≈60 % est une estimation ancienne d'un chercheur (rapportée en 2012).</li>
<li>Une étude Criteo (France, 2017) trouve les achats impulsifs presque aussi fréquents en ligne qu'en magasin : à vérifier pour le meuble.</li>
<li>Coûts non chiffrés : projection, vélos cargo, comptoir de reprise (prochaine étape : le budget).</li>
<li>Nos personas ne viennent pas d'entretiens : 12 entretiens prévus.</li></ul></div>
</div>''', "Deseret News, 30/01/2012 · Criteo Shopper Story France, 2017")

# 9. En résumé
slide("En résumé", '''
<div class="eyebrow bleu">En résumé</div>
<h1 class="h2">4 mises en place, 4 raisons.</h1>
<table class="recap mt24"><thead><tr><th style="width:30%">On met en place</th><th>Pourquoi</th></tr></thead><tbody>
<tr><td><b>1. La pièce projetée</b></td><td>On voit sa pièce en vrai, on choisit quoi remplacer et la reprise se déduit : en magasin, on achète plus que prévu.</td></tr>
<tr><td><b>2. Le prix chez toi</b></td><td>La livraison est le premier irritant (1,4/5). Le coût complet connu tôt, c'est un panier qu'on ose compléter.</td></tr>
<tr><td><b>3. La reprise immédiate</b></td><td>1 meuble sur 4 est d'occasion. Le bon se dépense sur place, dans la foulée.</td></tr>
<tr><td><b>4. Le vélo cargo en 2 h</b></td><td>Un tiers des jeunes ménages n'a pas de voiture. Livrés, ils ne sont plus limités à ce qu'ils portent.</td></tr>
</tbody></table>
<div class="box jaune mt24"><p><b>En une phrase :</b> l'appli prépare chez soi, le Compact fait voir, reprendre et livrer, et les jeunes repartent avec plus.</p></div>''')


CSS = """
.accroche { font-size: 20px; color: var(--gris-texte); margin-top: 6px; }
ol.pas { list-style: none; counter-reset: p; }
ol.pas li { counter-increment: p; font-size: 17px; line-height: 1.4; padding: 9px 0 9px 40px; border-bottom: 1px solid var(--filet); position: relative; color: var(--noir); }
ol.pas li::before { content: counter(p); position: absolute; left: 0; top: 8px; width: 26px; height: 26px; border-radius: 50%; background: var(--bleu); color: #fff; font-weight: 800; font-size: 13px; display: flex; align-items: center; justify-content: center; }
.bande { display: grid; grid-template-columns: 1fr 40px 1fr; background: var(--fond-gris); border-radius: 8px; padding: 14px 20px; align-items: start; }
.bande p { font-size: 15px; margin-top: 4px; color: var(--noir); }
.bande .fl { font-size: 24px; font-weight: 800; color: var(--bleu); text-align: center; align-self: center; }
.col-why .kpi .val { font-size: 64px; }
.slide .body { padding-top: 0; padding-bottom: 24px; justify-content: center; }
h1.h2 { font-size: 46px; letter-spacing: -.8px; max-width: 1120px; }
.cover .body { justify-content: center; }
.cover-grid { display: grid; grid-template-columns: 1.45fr 1fr; gap: 56px; align-items: center; }
ol.trois { list-style: none; counter-reset: t; }
ol.trois li { counter-increment: t; font-size: 22px; color: var(--gris-texte); margin-bottom: 10px; display: flex; align-items: center; gap: 14px; }
ol.trois li::before { content: counter(t); width: 34px; height: 34px; border-radius: 50%; background: var(--bleu); color: #fff; font-weight: 800; font-size: 16px; display: inline-flex; align-items: center; justify-content: center; flex: none; }
.box.big { padding: 36px 32px; }
.box p.promesse { font-size: 40px; font-weight: 800; line-height: 1.12; letter-spacing: -.8px; color: var(--noir); }
.kpi .val { font-size: 76px; font-weight: 800; letter-spacing: -2px; line-height: 1; display: inline-flex; align-items: flex-start; }
.kpi .val sup { font-size: 26px; margin: 6px 0 0 3px; letter-spacing: 0; }
.kpi.bleu .val { color: var(--bleu); } .kpi.noir .val { color: var(--noir); }
.kpi p { font-size: 16.5px; margin-top: 10px; max-width: 340px; }
.kpis3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px; }
.kpis3 > div { border-top: 4px solid var(--jaune); padding-top: 14px; }
.box p { font-size: 17px; }
.box { padding: 20px 22px; }
.duo { display: grid; grid-template-columns: 1.25fr 1fr; gap: 48px; }
.lab { font-size: 13px; font-weight: 800; text-transform: uppercase; letter-spacing: .6px; padding-bottom: 8px; margin-bottom: 14px; border-bottom: 4px solid var(--noir); }
.col-why .lab { border-color: var(--jaune); }
ul.liste { list-style: none; }
ul.liste li { font-size: 18px; line-height: 1.45; padding: 10px 0; border-bottom: 1px solid var(--filet); }
.note { font-size: 16px; }
.etapes { display: grid; grid-template-columns: 1fr 36px 1fr 36px 1fr; align-items: stretch; }
.etape { background: var(--fond-gris); border-radius: 8px; padding: 20px; }
.etape .n { font-size: 12.5px; font-weight: 700; color: var(--bleu); }
.etape h3 { font-size: 22px; margin: 4px 0 10px; }
.etape p { font-size: 15.5px; color: var(--noir); padding: 8px 0; border-top: 1px solid var(--filet); }
.fleche { display: flex; align-items: center; justify-content: center; font-size: 26px; font-weight: 800; color: var(--bleu); }
.ex, .nv { font-size: 11.5px; font-weight: 700; padding: 2px 6px; border-radius: 3px; white-space: nowrap; }
.ex { background: #e3e3e3; color: var(--gris-texte); }
.nv { background: var(--jaune); color: var(--noir); }
.legende { font-size: 14px; color: var(--gris-texte); }
.row h3 { font-size: 20px; }
ul.q { padding-left: 20px; }
ul.q li { font-size: 16.5px; margin-bottom: 10px; }
table.recap td { font-size: 17px; padding: 16px 12px; line-height: 1.45; }
table.recap th { font-size: 14px; }
.foot { height: auto; min-height: 34px; padding: 8px 0; }
.foot .src { line-height: 1.4; }
"""


def rendre():
    total = len(SLIDES)
    out = []
    for i, (crumb, corps, sources, classe) in enumerate(SLIDES, 1):
        top = ('<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span>'
               '<span class="ctr">IKEA × génération Z</span><span>Présentation</span></div>'
               '<div class="nav"><img src="ikea-logo.png" alt="Logo IKEA"><div class="crumbs"><span>IKEA × Gen Z</span>'
               f'<span>Notre proposition</span><span>{crumb}</span></div><span class="num">{i:02d} / {total:02d}</span></div>')
        pied = (f'Sources : {sources}' if sources else
                "Concept académique indépendant, non affilié à IKEA. Préparé avec l'aide de l'IA, relu par l'équipe.")
        out.append(f'<section class="slide {classe}">{top}<div class="body">{corps}</div>'
                   f'<div class="foot"><span class="src">{pied}</span></div></section>')
    return ('<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Notre proposition · IKÉASTRE</title>'
            '<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">'
            f'<link rel="stylesheet" href="style.css"><style>{CSS}</style></head><body>{"".join(out)}</body></html>')


def pdf(src, out):
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    return out


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    h = ICI / "presentation.html"
    h.write_text(rendre(), encoding="utf-8")
    print("PDF :", pdf(h, ICI / f"{NOM}.pdf").name)
