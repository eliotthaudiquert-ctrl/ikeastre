"""Récap du projet en une page, pour l'expliquer simplement (à la prof, à l'oral).

Pas de backlog ni de détail technique : vision, problématique, constat, cible, promesse, ce qu'on met en place,
campagne, objectifs et trajectoire. Contenu repris de la note de cadrage V1 (15) et du positionnement (11) ;
les visuels sont les maquettes de l'équipe (18 Présentation du projet/medias).
Usage : python build.py  →  recap.html + « Récap projet IKEA.pdf » (A4, une page)
"""
import base64
import importlib.util
from pathlib import Path

ICI = Path(__file__).resolve().parent
RACINE = ICI.parent
NOM = "Récap projet IKEA"

spec = importlib.util.spec_from_file_location("backlog", RACINE / "16 Backlog" / "build.py")
B = importlib.util.module_from_spec(spec)
spec.loader.exec_module(B)  # sert seulement pour la fonction pdf() (Chrome sans fenêtre)


def img64(chemin):
    return "data:image/" + ("png" if chemin.suffix == ".png" else "jpeg") + ";base64," + base64.b64encode(chemin.read_bytes()).decode()


LOGO = img64(RACINE / "assets" / "ikea-logo.png")
MEDIAS = RACINE / "18 Présentation du projet" / "medias"
VISUELS = [("aurafarm", "AURÅFÄRM", "6,7 €"), ("nomoney", "NÖMÖNËY", "0,67 €"), ("blokus", "BLÖKÜS", "76 €")]

MISES = [
    ("Pièce projetée au sol", "on scanne sa pièce chez soi, elle est projetée à taille réelle au Compact : on garde ou on remplace ses meubles."),
    ("Prix livré chez soi", "le coût complet à son adresse, avant de payer."),
    ("Reprise immédiate", "son ancien meuble IKEA estimé au comptoir et déduit du panier."),
    ("Coffee shop + coworking", "sur des meubles d'exposition, revendus avec réduction ; à Angers d'abord."),
    ("DJ sets et ateliers", "de personnalisation, un atelier différent à chaque ouverture."),
    ("Kit premier appart et avantage étudiant", "pour s'équiper en un seul achat."),
    ("Venir et repartir sans voiture", "itinéraire bus et tram, point relais, location d'utilitaire."),
]
OBJECTIFS = [("×2", "nouveaux clients 18-25 ans par Compact et par an"), ("25 %", "des nouveaux clients 18-25 ans viennent de la campagne"),
             ("85 %", "des 18-25 ans satisfaits de leur passage"), ("2/3", "des contenus sur les Compact publiés par d'autres qu'IKEA")]
TRAJ = [("2027", "Études", "entretiens, tests, prototype"), ("2028", "Pilote", "6 mois, 3 Compact"),
        ("2029-30", "Généraliser", "si le pilote marche"), ("2030-31", "Ouvrir", "Compact en villes étudiantes")]

CSS = """
:root{--bleu:#0058a3;--jaune:#ffda1a;--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;--rouge:#cc0008}
*{box-sizing:border-box;margin:0;padding:0}
@page{size:A4;margin:0}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);font-size:9.3px;line-height:1.42;-webkit-print-color-adjust:exact;print-color-adjust:exact;background:#e9e9e9}
.page{width:210mm;height:297mm;margin:0 auto;background:#fff;display:flex;flex-direction:column;overflow:hidden}
@media print{body{background:#fff}}
.tete{background:var(--bleu);color:#fff;padding:9mm 11mm 7mm;position:relative;overflow:hidden}
.tete::after{content:"";position:absolute;width:62mm;height:38mm;border-radius:50%;background:var(--jaune);right:-20mm;top:-16mm;transform:rotate(-14deg)}
.l1{display:flex;align-items:center;gap:8px;position:relative;z-index:1}
.l1 img{height:15px}.l1 span{font-size:8.5px;font-weight:700;color:#d9e6f2}
.tete h1{font-size:23px;line-height:1.1;font-weight:800;letter-spacing:-.5px;margin:5mm 0 2.5mm;max-width:150mm;position:relative;z-index:1}
.tete p{font-size:10px;color:#d9e6f2;max-width:160mm;position:relative;z-index:1}
.tete p b{color:#fff}
.corps{padding:6mm 11mm 0;display:flex;flex-direction:column;gap:5.6mm;flex:1}
.lab{font-size:7.5px;font-weight:800;text-transform:uppercase;letter-spacing:.8px;color:var(--bleu);margin-bottom:1.5mm;display:flex;align-items:center;gap:5px}
.lab i{font-style:normal;background:var(--noir);color:#fff;border-radius:8px;padding:0 5px;font-size:7px}
.deux{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
.prob{font-size:11px;font-weight:600;line-height:1.4;border-left:3px solid var(--bleu);padding-left:3mm}
.choc{background:var(--noir);color:#fff;border-radius:4px;padding:3.5mm 4mm}
.choc p{font-size:12.5px;font-weight:700;line-height:1.2}.choc p.j{font-size:14.5px;margin-top:1mm}
.choc mark{background:linear-gradient(transparent 78%,var(--jaune) 78%);color:#fff}
.choc small{display:block;margin-top:2mm;font-size:8px;color:#bbb}
.chiffres{display:grid;grid-template-columns:repeat(3,1fr);gap:3mm;margin-top:2.5mm}
.chiffres div{background:var(--fond);border-radius:3px;padding:2mm 2.5mm}
.chiffres b{display:block;font-size:17px;font-weight:800;color:var(--bleu);line-height:1.1}
.chiffres span{font-size:8px;color:var(--gris);line-height:1.3;display:block}
.cible p{font-size:9.5px}.cible b{color:var(--noir)}
.promesse{background:var(--jaune);border-radius:4px;padding:3mm 4mm;margin-top:2.5mm}
.promesse small{font-size:7px;font-weight:800;text-transform:uppercase;letter-spacing:.8px}
.promesse p{font-size:13.5px;font-weight:800;letter-spacing:-.3px;line-height:1.15;margin-top:.5mm}
.mises{display:grid;grid-template-columns:1fr 1fr;gap:1.8mm 5mm;list-style:none}
.mises li{display:flex;gap:2.2mm;font-size:9px;line-height:1.38}
.mises li span{flex:none;width:4.6mm;height:4.6mm;border-radius:50%;background:var(--jaune);font-weight:800;font-size:7.5px;display:grid;place-items:center;margin-top:.2mm}
.mises li b{font-weight:700}
.mises li.exclu{color:var(--doux)}.mises li.exclu span{background:#f4d6d6;color:var(--rouge)}
.camp{display:grid;grid-template-columns:1.05fr 1fr;gap:5mm;align-items:center}
.vis{display:grid;grid-template-columns:repeat(3,1fr);gap:2mm}
.vis figure{margin:0}.vis .im{height:20mm;border-radius:3px;overflow:hidden;background:#fff;border:1px solid var(--filet)}
.vis img{width:100%;height:100%;object-fit:cover;display:block}.vis figure:nth-child(2) img{object-fit:contain}
.vis figcaption{display:flex;justify-content:space-between;font-size:7.5px;font-weight:800;margin-top:.8mm}
.vis figcaption em{font-style:normal;background:var(--jaune);padding:0 2px}
.camp p{font-size:9px;line-height:1.45}.camp p+p{margin-top:1.5mm}
.objs{display:grid;grid-template-columns:repeat(4,1fr);gap:3mm}
.objs div{border-top:2.5px solid var(--bleu);background:var(--fond);padding:2mm 2.5mm;border-radius:0 0 3px 3px}
.objs div:nth-child(2){border-color:var(--jaune)}.objs div:nth-child(3){border-color:var(--noir)}.objs div:nth-child(4){border-color:#9bb8d6}
.objs b{display:block;font-size:18px;font-weight:800;color:var(--bleu);line-height:1.1}.objs span{font-size:8px;color:var(--gris);line-height:1.3;display:block}
.traj{display:grid;grid-template-columns:repeat(4,1fr);position:relative;padding-top:3mm}
.traj::before{content:"";position:absolute;left:1mm;right:8mm;top:4.2mm;height:1.5px;background:var(--noir)}
.traj div{position:relative;padding-right:3mm}
.traj div::before{content:"";display:block;width:3mm;height:3mm;border-radius:50%;background:var(--jaune);border:1.5px solid var(--noir);margin-bottom:1.5mm;position:relative}
.traj b{font-size:10.5px;color:var(--bleu);font-weight:800}.traj strong{font-size:9.5px;margin-left:3px}.traj span{display:block;font-size:8px;color:var(--gris)}
.budget{font-size:8.5px;color:var(--gris);margin-top:2mm}.budget b{color:var(--noir)}
.pied{margin-top:auto;padding:3mm 11mm 6mm;border-top:2px solid var(--noir);display:flex;justify-content:space-between;gap:6mm;font-size:7.3px;color:var(--gris);line-height:1.45}
.pied b{color:var(--noir);font-size:8.5px}
"""


def page():
    mises = "".join(f"<li><span>{k}</span><div><b>{t}</b> : {d}</div></li>" for k, (t, d) in enumerate(MISES, 1))
    mises += '<li class="exclu"><span>✕</span><div><b>Écarté :</b> la livraison en vélo cargo (Compact à 6-8 km du centre, pas de service IKEA).</div></li>'
    vis = "".join(f'<figure><div class="im"><img src="{img64(MEDIAS / (f + ".jpg"))}" alt="{n}"></div><figcaption>{n}<em>{p}</em></figcaption></figure>' for f, n, p in VISUELS)
    objs = "".join(f"<div><b>{g}</b><span>{t}</span></div>" for g, t in OBJECTIFS)
    traj = "".join(f"<div><b>{a}</b><strong>{t}</strong><span>{d}</span></div>" for a, t, d in TRAJ)
    return f"""<!DOCTYPE html><html lang="fr"><head><meta charset="utf-8"><title>Récap projet · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">

<header class="tete">
<div class="l1"><img src="{LOGO}" alt="IKEA"><span>Projet IKÉASTRE · IKEA × génération Z · Brand Experience 2030</span></div>
<h1>Faire des IKEA Compact le réflexe des 18-25 ans qui s'installent.</h1>
<p><b>Notre vision :</b> un magasin en ville où l'on vient se projeter chez soi avant d'acheter, s'équiper simplement sans voiture, et aussi travailler, créer et se retrouver.</p>
</header>

<main class="corps">
<div class="deux">
<section><p class="lab"><i>1</i>La problématique</p>
<p class="prob">Comment IKEA peut-il renforcer sa proximité avec la génération Z en associant accessibilité, rapport qualité-prix et communication humoristique adaptée à ses codes culturels ?</p>
<div class="chiffres"><div><b>29 %</b><span>des 18-26 ans n'ont pas le permis</span></div><div><b>1/3</b><span>des moins de 30 ans sans voiture</span></div><div><b>1,4/5</b><span>IKEA sur Trustpilot : livraison, montage</span></div></div></section>
<section><p class="lab"><i>2</i>Ce qu'on a compris</p>
<div class="choc"><p>Les jeunes ne bloquent pas sur le prix.</p><p class="j">Ils bloquent sur <mark>l'accès</mark>.</p>
<small>Une carte −10 % (l'idée du brief) ne règle rien : IKEA a déjà baissé 450 prix. Il faut rapprocher IKEA des jeunes et simplifier tout ce qui vient après l'achat.</small></div></section>
</div>

<div class="deux">
<section class="cible"><p class="lab"><i>3</i>La cible</p>
<p><b>« Premier chez-moi » : les 18-25 ans qui s'installent pour la première fois</b>, seuls, en ville, souvent sans voiture, dans un petit logement. Persona : <b>Léa, 23 ans</b>, alternante, studio de 24 m², 700 € pour s'installer.</p></section>
<section><p class="lab"><i>4</i>Notre positionnement</p>
<p style="font-size:9px">Des meubles modulables à petit prix, et tout un écosystème pour les choisir, les faire venir et les revendre.</p>
<div class="promesse"><small>Notre promesse</small><p>« À ta mesure, pas au prix du sur-mesure. »</p></div></section>
</div>

<section><p class="lab"><i>5</i>Ce qu'on met en place · pilote de 6 mois en 2028 dans les IKEA Compact de Limoges, Le Mans et Angers</p>
<ul class="mises">{mises}</ul></section>

<section><p class="lab"><i>6</i>La campagne : l'humour Gen Z dans les codes IKEA</p>
<div class="camp"><div class="vis">{vis}</div>
<div><p>De <b>faux produits aux noms décalés</b>, présentés comme dans le catalogue, à retrouver aussi en rayon. Plus une vidéo, « Des meubles pour tous les rebondissements ».</p>
<p><b>La com' portée par les autres :</b> on crée des moments qu'on a envie de filmer (sa pièce projetée, un DJ set, son meuble customisé). Les jeunes postent par envie, sans concours ni réduction ; IKEA reposte.</p></div></div></section>

<section><p class="lab"><i>7</i>Nos objectifs au 31/12/2031</p><div class="objs">{objs}</div></section>

<section><p class="lab"><i>8</i>La trajectoire : on prouve avant d'investir</p><div class="traj">{traj}</div>
<p class="budget">Budget estimé pour les études 2027 et le pilote 2028 : <b>292 552 à 322 552 € HT</b>. Les ouvertures de 2030 sont financées par IKEA, qui prévoit déjà 10 Compact de plus en France.</p></section>
</main>

<footer class="pied"><div><b>Équipe IKÉASTRE</b> · Loris Demeaux, Tobias Ringot, Eliott Haudiquert<br>B3 Chef de projet digital &amp; IA · Ynov · 17/12/2026</div>
<div style="text-align:right">Sources : note de cadrage V1 (15/12/2026), positionnement (23/11/2026) ; chiffres sourcés et datés dans ces documents.<br>
Concept académique indépendant, non affilié à IKEA. Visuels : maquettes de l'équipe, noms et prix fictifs.<br>Usage de l'IA : mise en page et résumé faits avec Claude à partir de nos livrables ; contenu relu par l'équipe.</div></footer>
</div></body></html>"""


if __name__ == "__main__":
    h = ICI / "recap.html"
    h.write_text(page(), encoding="utf-8")
    print("PDF :", B.pdf(h, ICI / f"{NOM}.pdf").name)
