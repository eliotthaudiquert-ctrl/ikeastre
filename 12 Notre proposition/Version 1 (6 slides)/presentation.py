"""Mini présentation « Notre proposition » (6 slides, DA de groupe, 16:9).
Contenu repris du positionnement court de Loris (23/11/2026, version A3) et de la veille Session 1.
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


# 1. Couverture
slide("Couverture", '''
<div class="cover-grid"><div>
<span class="badge bleu">Notre proposition</span>
<h1 class="xl mt16">Réussir son premier chez-soi.</h1>
<p class="lead">Pour les jeunes qui s'installent seuls en ville, souvent sans voiture : des meubles qui s'adaptent à leur petit logement, et un seul endroit pour <b>choisir, faire venir et revendre</b>.</p>
<p class="small mt24">Équipe IKÉASTRE · Loris, Tobias, Eliott · B3CPD · novembre 2026</p>
</div>
<div class="box jaune big"><p class="small" style="color:var(--noir)"><b>Notre promesse</b></p>
<p class="promesse mt8">« À ta mesure, pas au prix du <span style="white-space:nowrap">sur-mesure.</span> »</p></div></div>''', classe="cover")

# 2. Le vrai problème
slide("Le vrai problème", '''
<div class="eyebrow bleu">Le vrai problème</div>
<h1 class="h2">Le frein, ce n'est pas le prix. C'est tout ce qui vient après.</h1>
<div class="trio mt32">
<div><span class="n">01</span><h3>Une remise ne suffit pas</h3><p>Le brief proposait une carte à −10 %. Même remisé, le neuf reste plus cher que l'occasion, qui pèse déjà <b>environ 1 meuble sur 4</b> vendu en France.</p></div>
<div><span class="n">02</span><h3>IKEA a déjà baissé ses prix</h3><p><b>450 références</b> baissées de 16 à 25 % en septembre 2026. Billy est passé de 49,99 € à 34,99 €.</p></div>
<div><span class="n">03</span><h3>Ça coince après le clic</h3><p><b>1,4/5</b> sur Trustpilot (31 411 avis). Les plaintes portent sur la livraison (« 80 € de livraison »), les colis incomplets et le montage.</p></div>
</div>
<div class="box bleu mt32"><p><b>Notre lecture :</b> les jeunes n'ont pas besoin de payer encore moins. Ils ont besoin de réussir à équiper leur logement.</p></div>''',
      "Xerfi citant l'IPEA, 31/08/2026 · Presse-citron, 02/09/2026 · Trustpilot, consulté le 23/11/2026")

# 3. Pour qui
slide("Pour qui", '''
<div class="eyebrow bleu">Pour qui</div>
<h1 class="h2">Les jeunes qui s'installent seuls, en ville, sans voiture.</h1>
<div class="kpis3 mt32">
''' + chiffre("79", "%", "des ménages de moins de 30 ans vivent dans leur logement depuis moins de 4 ans : ils se rééquipent souvent.") +
      chiffre("1/3", "", "Plus d'un ménage de moins de 30 ans sur trois n'a pas de voiture.", "noir") +
      chiffre("24", "m²", "Léa, 23 ans, notre persona : un studio où il faut dormir, travailler et ranger.") + '''
</div>
<div class="box mt32"><p><b>À savoir :</b> Léa est un profil de travail construit à partir de sources publiques, pas une personne interrogée. Le « pour qui » reste à valider en entretiens.</p></div>''',
      "Insee, 21/01/2026 et 25/06/2026 · Persona : dossier de l'équipe (hypothèse)")

# 4. Ce qu'on propose
slide("Ce qu'on propose", '''
<div class="eyebrow bleu">Ce qu'on propose</div>
<h1 class="h2">Trois idées simples, reliées entre elles.</h1>
<div class="trio mt32">
<div class="box"><span class="n">A</span><h3>Des meubles qui suivent</h3><p class="mt8">Des meubles combinables qui tiennent dans 24 m², puis se recomposent dans le logement suivant.</p></div>
<div class="box"><span class="n">B</span><h3>Le prix livré, avant de payer</h3><p class="mt8">Meuble + transport affichés d'entrée, pour savoir combien coûte vraiment son installation.</p><p class="mt8"><span class="tag conq">Notre proposition, à construire</span></p></div>
<div class="box"><span class="n">C</span><h3>Tout au même endroit</h3><p class="mt8">Choisir en ligne ou en magasin, faire livrer ou retirer, acheter d'occasion IKEA, revendre ses meubles IKEA.</p></div>
</div>
<div class="box jaune mt32"><p><b>Ce qui nous distingue :</b> l'occasion n'est pas modulable et rien ne suit après l'achat, l'ultra-discount ne relie rien, le sur-mesure est trop cher.</p></div>''')

# 5. Pourquoi y croire
slide("Pourquoi y croire", '''
<div class="eyebrow bleu">Pourquoi y croire</div>
<h1 class="h2">IKEA a déjà les briques. Il faut les relier.</h1>
<div class="kpis3 mt32">
''' + chiffre("10", "", "magasins compacts de plus visés d'ici 2030, après Limoges (ouvert le 27/05/2026).") +
      chiffre("450", "", "prix baissés en septembre 2026 : l'entrée de gamme est déjà accessible.", "noir") +
      chiffre("2", "", "services déjà en place : l'occasion IKEA et le rachat de meubles contre bon d'achat.") + '''
</div>
<div class="box mt32"><p><b>Ce qu'on ne promet pas :</b> le montage (c'est un service à part) ni le « sur-mesure » (IKEA vend du standard combinable). Et on ne parle des compacts que là où ils existent.</p></div>''',
      "Le Journal des Entreprises, 01/06/2026 · Presse-citron, 02/09/2026 · ikea.com/fr, consulté le 23/11/2026")

# 6. Choix et suite
slide("Nos choix", '''
<div class="eyebrow bleu">Nos choix et la suite</div>
<h1 class="h2">Ce qu'on laisse de côté, ce qu'on doit encore prouver.</h1>
<div class="row mt32" style="gap:40px; align-items:stretch">
<div style="flex:1"><h3>On renonce à</h3>
<ul class="q mt8"><li><b>La carte −10 %</b> du brief : plus chère que l'occasion, et redondante avec la baisse de 450 prix.</li>
<li><b>Le territoire éco-responsable</b> : déjà disputé (Vinted, Leboncoin) et risqué sans preuve chiffrée.</li>
<li><b>Les chineurs par principe</b> : on récupère leurs meubles via le rachat, sans les viser.</li></ul></div>
<div style="flex:1"><h3>On doit encore tester</h3>
<ul class="q mt8"><li><b>12 entretiens</b> (6 en premier studio, 6 en colocation) pour valider la cible.</li>
<li><b>Le prix livré affiché</b> : est-ce qu'il décide vraiment à acheter ?</li>
<li><b>L'indicateur clé</b> : le retour des 18-29 ans chez IKEA à 12-24 mois.</li></ul></div>
</div>
<div class="box bleu mt32"><p><b>En une phrase :</b> IKEA, le premier chez-soi à sa mesure sans le prix du sur-mesure, avec tout pour choisir, faire venir et revendre.</p></div>''')

CSS = """
.slide .body { padding-top: 0; padding-bottom: 24px; justify-content: center; }
h1.h2 { font-size: 46px; letter-spacing: -.8px; max-width: 1100px; }
.cover .body { justify-content: center; }
.cover .lead { font-size: 19px; }
.cover-grid { display: grid; grid-template-columns: 1.45fr 1fr; gap: 56px; align-items: center; }
.box.big { padding: 36px 32px; }
.box p.promesse { font-size: 40px; font-weight: 800; line-height: 1.12; letter-spacing: -.8px; color: var(--noir) !important; }
.kpi .val { font-size: 76px; font-weight: 800; letter-spacing: -2px; line-height: 1; display: inline-flex; align-items: flex-start; }
.kpi .val sup { font-size: 26px; margin: 6px 0 0 3px; letter-spacing: 0; }
.kpi.bleu .val { color: var(--bleu); } .kpi.noir .val { color: var(--noir); }
.kpi p { font-size: 16.5px; margin-top: 10px; max-width: 330px; }
.kpis3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px; }
.kpis3 > div { border-top: 4px solid var(--jaune); padding-top: 14px; }
.trio { display: grid; grid-template-columns: repeat(3, 1fr); gap: 32px; }
.trio > div:not(.box) { border-top: 4px solid var(--noir); padding-top: 12px; }
.trio .n { font-size: 12px; font-weight: 700; color: var(--gris-doux); }
.trio h3 { font-size: 20px; margin: 2px 0 6px; }
.trio p { font-size: 16px; }
.trio .tag { font-size: 14px; }
.box p { font-size: 17px; }
.box { padding: 20px 22px; }
.row h3 { font-size: 20px; }
ul.q { padding-left: 20px; }
ul.q li { font-size: 16.5px; margin-bottom: 10px; }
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
