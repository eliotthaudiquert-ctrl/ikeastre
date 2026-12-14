"""Présentation « Notre proposition, et pourquoi » (version 2, 9 slides, DA de groupe, 16:9).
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


def proposition(num, titre, ce_que_cest, pourquoi):
    """Gabarit commun : à gauche ce qu'on propose, à droite pourquoi."""
    items = "".join(f"<li>{x}</li>" for x in ce_que_cest)
    return f'''
<div class="eyebrow bleu">Proposition {num} / 3</div>
<h1 class="h2">{titre}</h1>
<div class="duo mt32">
<div class="col-prop"><div class="lab">Ce qu'on propose</div><ul class="liste">{items}</ul></div>
<div class="col-why"><div class="lab">Pourquoi</div>{pourquoi}</div>
</div>'''


# 1. Couverture
slide("Couverture", '''
<div class="cover-grid"><div>
<span class="badge bleu">Notre proposition</span>
<h1 class="xl mt16">Ce qu'on propose à IKEA, et pourquoi.</h1>
<ol class="trois mt24">
<li><span><b>Des IKEA Compact</b> en ville</span></li>
<li><span><b>Une appli</b> qui relie tout</span></li>
<li><span><b>Des meubles</b> qui suivent</span></li>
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

# 3. Proposition 1 : IKEA Compact
slide("1 · IKEA Compact", proposition(1, "Des IKEA Compact, plus près des jeunes.", [
    "<b>Un petit magasin</b> de proximité, en complément des grands magasins et du site.",
    "<b>Des milliers de produits à emporter</b> tout de suite, et toute la gamme sur commande.",
    "<b>Des espaces d'inspiration</b> et de l'aide pour concevoir son logement.",
    "<b>On l'ouvre là où vivent les jeunes</b>, accessible sans voiture."],
    chiffre("10", "", "IKEA Compact de plus visés en France d'ici 2030. Le premier a ouvert à Limoges le 27/05/2026.") +
    '<p class="note mt16">Le format existe, mais à Limoges il est dans un retail park. Notre apport : l\'implanter là où vivent les jeunes et le relier à l\'appli.</p>'),
      "Altarea, communiqué du 27/05/2026 · IKEA France, communiqué ChooseFrance, 01/06/2026")

# 4. Pourquoi un magasin : l'achat additionnel
slide("Pourquoi un magasin", '''
<div class="eyebrow bleu">Pourquoi un magasin, et pas seulement le site</div>
<h1 class="h2">En magasin, on repart avec plus que prévu.</h1>
<div class="kpis3 mt32">
''' + chiffre("≈60", "%", "des achats chez IKEA ne sont pas sur la liste de courses des clients, selon le chercheur Alan Penn (UCL).") +
      chiffre("+27", "%", "de dépenses en magasin chez les clients qui mélangent web et magasin, contre +5 % en ligne. Étude France.", "noir") +
      chiffre("72", "%", "des ventes IKEA dans le monde se font encore hors ligne : 28 % seulement passent par le web.") + '''
</div>
<div class="box jaune mt32"><p><b>Ce qu'on en tire :</b> sur le site, on achète ce qu'on est venu chercher. En magasin, on voit, on touche, et on ajoute la lampe, le plaid, les cadres. Chaque visite dans un Compact, c'est du panier en plus.</p></div>''',
      "Deseret News, 30/01/2012 (A. Penn) · Criteo Shopper Story France, 2017 · Inter IKEA, ventes FY25, 16/10/2025")

# 5. Proposition 2 : l'appli
slide("2 · L'appli", '''
<div class="eyebrow bleu">Proposition 2 / 3</div>
<h1 class="h2">Une appli qui relie la maison et le magasin.</h1>
<div class="etapes mt32">
<div class="etape"><span class="n">Avant · chez soi</span><h3>Je prépare</h3>
<p>Je scanne ma pièce et j'y place les meubles <span class="ex">existe</span></p>
<p>Je fais ma liste <span class="ex">existe</span></p>
<p>Je vois le prix livré total avant de payer <span class="nv">on l'ajoute</span></p></div>
<div class="fleche">→</div>
<div class="etape"><span class="n">Pendant · au Compact</span><h3>Je viens</h3>
<p>Je retire ma commande au Compact <span class="nv">on l'ajoute</span></p>
<p>Je scanne en rayon et je passe vite en caisse <span class="ex">existe</span></p>
<p>L'appli me montre ce qui va avec ma liste <span class="nv">on l'ajoute</span></p></div>
<div class="fleche">→</div>
<div class="etape"><span class="n">Après · au déménagement</span><h3>Je fais suivre</h3>
<p>Je retrouve mes meubles et mes mesures <span class="nv">on l'ajoute</span></p>
<p>Je revends mes meubles à IKEA <span class="ex">existe</span></p></div>
</div>
<p class="legende mt24"><span class="ex">existe</span> déjà dans l'appli ou chez IKEA en France · <span class="nv">on l'ajoute</span> = notre proposition</p>''',
      "App Store, appli IKEA France, consultée le 24/11/2026 · ikea.com/fr, consulté le 23/11/2026")

# 6. Pourquoi le digital
slide("Pourquoi l'appli", '''
<div class="eyebrow bleu">Pourquoi l'appli</div>
<h1 class="h2">Le digital fait venir. Le magasin fait vendre plus.</h1>
<div class="kpis3 mt32">
''' + chiffre("67", "%", "des clients qui retirent une commande en magasin achètent autre chose sur place. Étude États-Unis.") +
      chiffre("+37", "%", "de visites sur le site d'une enseigne quand elle ouvre un magasin. Le magasin nourrit aussi le web.", "noir") +
      chiffre("80", "€", "de livraison cités dans les avis : afficher le prix livré tôt évite la mauvaise surprise au panier.") + '''
</div>
<div class="box bleu mt32"><p><b>Ce qu'on en tire :</b> l'appli ne remplace pas le magasin, elle y amène. On prépare chez soi, on retire au Compact, et c'est là qu'on ajoute des articles.</p></div>''',
      "ICSC, 07/03/2019 (1 004 personnes) · ICSC, The Halo Effect, 15/10/2018 · Trustpilot, consulté le 23/11/2026")

# 7. Proposition 3 : meubles qui suivent
slide("3 · Des meubles qui suivent", proposition(3, "Des meubles qui suivent, d'un logement à l'autre.", [
    "<b>Des meubles combinables</b> qui tiennent dans un studio de 24 m² puis se recomposent ailleurs.",
    "<b>Revendre à IKEA</b> ce qui ne sert plus, contre un bon d'achat.",
    "<b>Acheter d'occasion IKEA</b> pour s'équiper moins cher."],
    chiffre("1/4", "", "des meubles vendus en France serait d'occasion : c'est le vrai concurrent du neuf pour un jeune.", "noir") +
    '<p class="note mt16">Le rachat et l\'occasion existent déjà chez IKEA. On les met au cœur de l\'offre pour les jeunes, qui déménagent souvent.</p>'),
      "Xerfi citant l'IPEA, 31/08/2026 · ikea.com/fr, consulté le 23/11/2026")

# 8. Ce qu'on mesure et nos limites
slide("Mesurer et tester", '''
<div class="eyebrow bleu">Mesurer et tester</div>
<h1 class="h2">Ce qu'on suivra, et ce qu'il reste à prouver.</h1>
<div class="row mt32" style="gap:40px; align-items:stretch">
<div style="flex:1"><h3>Ce qu'on mesure</h3>
<ul class="q mt8"><li><b>Le panier moyen</b> au Compact, comparé au site.</li>
<li><b>La part des retraits</b> où le client achète autre chose.</li>
<li><b>Le retour des 18-29 ans</b> chez IKEA à 12-24 mois.</li></ul></div>
<div style="flex:1"><h3>Nos limites, dites franchement</h3>
<ul class="q mt8"><li>Le ≈60 % est une estimation ancienne d'un chercheur (rapportée en 2012). Le 67 % et le +37 % sont des études américaines.</li>
<li>Une étude Criteo (France, 2017) trouve les achats impulsifs presque aussi fréquents en ligne qu'en magasin : à vérifier pour le meuble.</li>
<li>Nos personas ne viennent pas d'entretiens : 12 entretiens prévus.</li></ul></div>
</div>''', "Deseret News, 30/01/2012 · ICSC, 2018 et 2019 · Criteo Shopper Story France, 2017")

# 9. En résumé
slide("En résumé", '''
<div class="eyebrow bleu">En résumé</div>
<h1 class="h2">Trois propositions, trois raisons.</h1>
<table class="recap mt24"><thead><tr><th style="width:36%">On propose</th><th>Pourquoi</th></tr></thead><tbody>
<tr><td><b>1. Des IKEA Compact en ville</b></td><td>Un tiers des jeunes ménages n'a pas de voiture, et en magasin on achète plus que prévu (72 % des ventes IKEA se font hors ligne).</td></tr>
<tr><td><b>2. Une appli qui relie tout</b></td><td>Elle fait venir au magasin : 67 % de ceux qui retirent une commande achètent autre chose sur place. Et le prix livré affiché tôt évite les mauvaises surprises.</td></tr>
<tr><td><b>3. Des meubles qui suivent</b></td><td>Les jeunes déménagent souvent et l'occasion pèse 1 meuble sur 4 : IKEA doit les garder d'un logement à l'autre.</td></tr>
</tbody></table>
<div class="box jaune mt24"><p><b>En une phrase :</b> le digital fait venir les jeunes au Compact, et le Compact les fait repartir avec plus.</p></div>''')

CSS = """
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
