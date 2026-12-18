"""Écologie, inclusion, accessibilité, droits et conformité (cours Cadrage stratégique & roadmap, séance 06 du 18/12 ;
partie 06 du dossier final).

Format du support S06 (p. 32) : pour chaque enjeu, repères, fonctionnalités concernées, mesure ou vérification à
planifier, personne compétente qui vérifie. « On repère, on ne certifie pas. »
Ajouts : inventaire des droits des contenus déjà produits par l'équipe, points de conformité applicables, sources.
Usage : python build.py  →  « Écologie, inclusion et droits IKEA.xlsx » + ecologie-droits.html + PDF
"""
import html
import platform
import re
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Écologie, inclusion et droits IKEA"


def R(*n):
    return '<span class="ref">' + "".join(f"[{k}]" for k in n) + "</span>"


# Enjeu, sous-titre (repères du cours), lignes : (repère, fonctionnalités, mesure ou vérification, à vérifier avec)
ENJEUX = [
    ("Écologie", "Utilité des fonctionnalités, poids des pages et des médias, hébergement, durée de vie des terminaux", [
        ("Utilité", "Toutes",
         "Pas de nouvelle appli : on enrichit l'appli IKEA existante (refonte exclue du périmètre). Projection seulement dans les 3 Compact du pilote, généralisée si le bilan le justifie.",
         "Chef de projet"),
        ("Durée de vie des terminaux", "F01",
         f"Le scan Kreativ marche aussi sans capteur LiDAR, en mode photo {R(8)} : pas besoin d'un téléphone récent. Repli prévu : plan de pièce saisi à la main.",
         "Équipe digitale IKEA"),
        ("Matériel et énergie", "F01",
         "Sols interactifs éteints hors des heures d'ouverture ; matériel réutilisé lors de la généralisation. Consommation à demander au prestataire.",
         "Prestataire des sols, magasin"),
        ("Poids des médias", "F13 F14 F03",
         "Vidéo du moment envoyée par lien, courte, supprimée après une durée fixée avec le DPO ; page itinéraire en texte, sans carte lourde.",
         "Équipe digitale, DPO"),
        ("Seconde vie", "F05 F08",
         f"Reprise des meubles IKEA et revente des meubles d'exposition du coworking par le circuit seconde vie existant {R(9)}.",
         "Direction du magasin"),
        ("Hébergement et écoconception", "F02 F10 F11 F12",
         f"Appliquer aux évolutions de l'appli le référentiel d'écoconception RGESN 2024 (78 critères) {R(3)}. Hébergement : celui d'IKEA, à vérifier.",
         "Équipe digitale IKEA"),
    ]),
    ("Inclusion", "Diversité des publics, faible débit, handicaps, langues", [
        ("Budget serré", "F05 F06 F07",
         "Reprise déduite du panier, kit premier appart, avantage étudiant : s'équiper sans dépasser son budget (persona Léa).",
         "Direction marketing IKEA"),
        ("Sans voiture", "F03 F04",
         "Itinéraire bus et tram depuis la gare et le campus ; point relais et location d'utilitaire pour les gros meubles.",
         "Équipe digitale IKEA"),
        ("Jeunes actifs", "F07",
         "Point de vigilance : un avantage réservé aux étudiants exclut les 18-25 ans en emploi ou en alternance (comme Léa). À trancher : l'ouvrir à tous les 18-25 ans ?",
         "Direction marketing IKEA"),
        ("Faible débit", "F03 F11",
         "Pages légères, questionnaire en moins d'une minute, itinéraire lisible sans charger de carte.",
         "Équipe digitale IKEA"),
        ("Langues", "F03 F12",
         "Étudiants internationaux : besoin d'une version anglaise de l'itinéraire et des consentements, à vérifier dans les entretiens 2027.",
         "Institut d'études"),
    ]),
    ("Accessibilité", "Contraste, clavier, formulaires, lecteurs d'écran : critères du backlog", [
        ("Numérique", "F02 F07 F08 F09 F10 F11 F12",
         f"Critères WCAG 2.2 / RGAA écrits pour chaque fonctionnalité dans le backlog (dossier 16) {R(2)} : contraste de 4,5:1, tout au clavier, étiquettes visibles, messages lus par les lecteurs d'écran. "
         f"Les services de commerce électronique doivent être accessibles depuis le 28/06/2025 (directive européenne) {R(1)}.",
         "Équipe digitale, audit RGAA"),
        ("Projection au sol", "F01",
         "Commandes du poste à hauteur d'un fauteuil roulant et utilisables au clavier ; dimensions et prix aussi écrits à l'écran, pas seulement au sol.",
         "Prestataire des sols, magasin"),
        ("Vidéos et événements", "F09 F13 F14",
         "Sous-titres sur toute vidéo parlée ; lieux des soirées et ateliers accessibles en fauteuil ; inscription possible sans QR code.",
         "Chef de projet, centre commercial"),
    ]),
    ("Droits et autorisations", "Images, photos, vidéos, textes, sons : sources, droits, conditions de diffusion", [
        ("Image des personnes", "F13 F01",
         f"La vidéo du moment peut filmer d'autres clients : cadrage sur le poste, accord écrit avant toute diffusion. Diffuser l'image d'une personne sans son accord est puni par la loi {R(5)}.",
         "Juridique, DPO"),
        ("Contenus des jeunes", "F14",
         "Aucun repost sans accord écrit du créateur ; droits d'usage (durée, réseaux) précisés dans l'accord.",
         "Juridique"),
        ("Micro-influenceurs", "Campagne",
         f"Mention « Publicité » ou « Collaboration commerciale » visible pendant toute la promotion {R(6)} ; contrat écrit avec chaque créateur.",
         "Juridique, direction marketing"),
        ("Musique", "F09, campagne",
         f"DJ sets déclarés à la Sacem {R(11)} ; sons utilisés sur TikTok et Reels par le compte de la marque : droits à vérifier.",
         "Juridique"),
    ]),
    ("Données et conformité", "Données personnelles (RGPD), usages d'IA (AI Act si applicable), lieux et événements", [
        ("RGPD", "F01 F02 F07 F10 F11 F12",
         "Scan du logement, adresse, âge, justificatif étudiant, code de campagne : base légale, durée de conservation, consentements séparés, accord de partage avec IKEA. Analyse d'impact (AIPD) : à vérifier.",
         "DPO IKEA"),
        ("IA", "F01, vidéo de campagne",
         f"Contenus générés par IA à signaler (obligations de transparence de l'AI Act, en vigueur depuis le 02/08/2026) {R(4)} : voix de synthèse de notre vidéo ; scan Kreativ s'il utilise de l'IA.",
         "Juridique"),
        ("Soirées", "F09",
         f"Niveau sonore limité à 102 dB(A) sur 15 minutes {R(10)} ; après la fermeture dans un centre commercial : règles de sécurité du public et assurance à vérifier.",
         "Prestataire DJ, centre commercial, juridique"),
        ("Café", "F08",
         f"Formation en hygiène alimentaire obligatoire en restauration commerciale (une personne formée) {R(12)} : champ d'application à vérifier pour un café.",
         "Direction du magasin, DDPP"),
    ]),
]

# Droits des contenus déjà produits : contenu, source, droit, vérification à faire
CONTENUS = [
    ("Vidéo de campagne : images", "6 vidéos Mixkit (25578, 46377, 45735, 39536, 41325, 42245) " + R(13),
     "Licence Mixkit gratuite, usage commercial sans attribution, mais certaines vidéos sont en licence restreinte " + R(7),
     "Vérifier la licence de chacun des 6 clips avant toute diffusion publique."),
    ("Vidéo de campagne : musique", "Vivaldi, L'Été III, Modena Chamber Orchestra (Musopen) " + R(13),
     "Marqué domaine public sur Wikimedia Commons",
     "Relire la fiche Wikimedia Commons de l'enregistrement."),
    ("Vidéo de campagne : bruitages", "Mixkit " + R(13), "Licence Mixkit " + R(7), "Même vérification que les images."),
    ("Vidéo de campagne : voix", "Voix de synthèse edge-tts " + R(13),
     "Conditions d'utilisation du service à vérifier ; contenu généré par IA",
     "Indiquer « voix de synthèse » dans la vidéo " + R(4) + "."),
    ("Polices", "Archivo, Archivo Black, Noto Sans (Google Fonts)", "Licence libre SIL OFL", "Aucune."),
    ("Faux produits (6 visuels)", "Maquettes de l'équipe (AURÅFÄRM… BLÖKÜS)", "Origine des photos de départ non relevée",
     "Relever la source de chaque photo de départ ; sinon, refaire le visuel à partir d'une photo libre de droits."),
    ("Logo et nom IKEA", "assets/ikea-logo.png, nom des produits", "Marques d'IKEA",
     "Usage académique avec la mention « non affilié à IKEA » ; toute diffusion publique demanderait l'accord d'IKEA."),
    ("Autres images des dossiers 02 à 12", "Dossiers de l'équipe", "À relever dossier par dossier",
     "Lister la source de chaque image avant le dépôt du 19/01/2027."),
]

SOURCES = [
    "DGCCRF, « Professionnels : vos produits et services doivent être conformes à la directive accessibilité », économie.gouv.fr : exigences applicables depuis le 28/06/2025, dont le commerce électronique (directive (UE) 2019/882, loi n° 2023-171 du 09/03/2023)",
    "W3C, WCAG 2.2, recommandation du 05/10/2023 ; DINUM, RGAA 4.1.2 — accessibilite.numerique.gouv.fr (repris du backlog, dossier 16)",
    "Arcep et Arcom, Référentiel général de l'écoconception des services numériques (RGESN), version 2024 publiée le 17/05/2024, 78 critères — arcep.fr",
    "Règlement (UE) 2024/1689 sur l'IA, article 50 (transparence) : applicable depuis le 02/08/2026 (Morgan Lewis, « EU AI Act's transparency rules: what went into effect on 2 August », 08/2026)",
    "CNIL, « Demander le retrait de votre image en ligne » : droit à l'image (article 9 du Code civil), article 226-1 du Code pénal — cnil.fr",
    "Loi n° 2023-451 du 09/06/2023 (influence commerciale), article 5 : mention « Publicité » ou « Collaboration commerciale » ; modifiée par l'ordonnance n° 2024-978 du 06/11/2024, texte à jour à relire sur Légifrance — vie-publique.fr",
    "Mixkit, licence : licence gratuite (usage commercial, sans attribution) et licence restreinte pour certaines vidéos — mixkit.co (pages de licence)",
    "IKEA, « How do I scan a room on IKEA Kreativ? », consulté le 18/12/2026 : « By default, Wide-Angle Photo Scanning will be used » (téléphones sans LiDAR) — ikea.com",
    "IKEA France, Espace seconde vie, consulté le 15/12/2026 : « des modèles d'exposition » « à prix réduit » — ikea.com/fr/fr/second-hand",
    "Décret n° 2017-1244 du 07/08/2017, sons amplifiés : 102 dB(A) et 118 dB(C) sur 15 minutes au plus (code de l'environnement, art. R.571-25 à R.571-28)",
    "Grille Sacem 2025-2026 relayée par PlaySafe (vérifiée le 07/10/2026), à confirmer sur devis Sacem — playsafe.fm",
    "Décret n° 2011-731 du 24/06/2011 : formation en hygiène alimentaire en restauration commerciale ; Service-public.fr, fiche F32189",
    "Équipe IKÉASTRE, « Sources et crédits.txt » de la vidéo « Des meubles pour tous les rebondissements », dossier 05 Campagne, 29/10/2026",
]


def net(s):
    return html.unescape(re.sub(r"<[^>]+>", "", s))


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    BLEU = "0058A3"
    base, gras = Font(name="Noto Sans", size=10), Font(name="Noto Sans", size=10, bold=True)
    wrap = Alignment(wrap_text=True, vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))

    def entete(ws, r, cols):
        for i, (t, w) in enumerate(cols, 1):
            c = ws.cell(r, i, t)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
            c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
            ws.column_dimensions[get_column_letter(i)].width = w

    def ligne(ws, r, vals):
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, net(v))
            c.font, c.alignment, c.border = base, wrap, filet
        return r + 1

    wb = Workbook()
    ws = wb.active
    ws.title = "Enjeux"
    ws["A1"] = "Écologie, inclusion, accessibilité, droits · IKÉASTRE"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    entete(ws, 3, [("Enjeu", 20), ("Repère", 24), ("Fonctionnalités", 20), ("Mesure ou vérification à planifier", 100), ("À vérifier avec", 30)])
    r = 4
    for enj, _, rows in ENJEUX:
        for k, (rep, f, m, avec) in enumerate(rows):
            r = ligne(ws, r, [enj if k == 0 else "", rep, f, m, avec])
            ws.cell(r - 1, 1).font = gras
    w = wb.create_sheet("Droits des contenus")
    entete(w, 1, [("Contenu", 30), ("Source", 50), ("Droit ou licence", 50), ("Vérification à faire", 70)])
    r = 2
    for row in CONTENUS:
        r = ligne(w, r, list(row))
    s = wb.create_sheet("Sources")
    for k, src in enumerate(SOURCES, 1):
        s.cell(k, 1, f"[{k}]").font = gras
        s.cell(k, 2, src).font = base
    s.column_dimensions["B"].width = 160
    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


def e(s):
    return html.escape(s, quote=False)


def page():
    rows = []
    for enj, sous, lst in ENJEUX:
        rows.append(f'<tr class="dom"><td colspan="4">{e(enj)} <span>· {e(sous)}</span></td></tr>')
        for rep, f, m, avec in lst:
            rows.append(f'<tr><td class="f">{e(rep)}</td><td class="fn">{e(f)}</td><td>{m}</td><td class="av">{e(avec)}</td></tr>')
    cont = "".join(f'<tr><td class="f">{e(c)}</td><td>{s}</td><td>{d}</td><td>{v}</td></tr>' for c, s, d, v in CONTENUS)
    src = "".join(f"<p><b>[{k}]</b> {e(s)}</p>" for k, s in enumerate(SOURCES, 1))
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Écologie, inclusion et droits · IKÉASTRE</title>
<meta name="robots" content="noindex">
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;font-size:8.6px;line-height:1.28;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
@page{{size:A4 landscape;margin:6mm 8mm}}
.page{{background:#fff;max-width:1120px;margin:20px auto;padding:0 0 14px}}
@media print{{body{{background:#fff}}.page{{margin:0;max-width:none}}}}
.topbar{{height:22px;background:var(--noir);color:#fff;font-size:9px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}}
.topbar .ctr::before{{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--jaune);margin-right:6px}}
.nav{{display:flex;align-items:center;gap:16px;padding:5px 16px 0}}.nav img{{height:20px}}.crumbs{{font-size:10px;color:var(--gris)}}.crumbs b{{color:var(--noir)}}
.intro{{padding:2px 16px 6px}}.eyebrow{{color:var(--bleu);font-weight:700;font-size:10px}}
h1{{font-size:17px;font-weight:800;letter-spacing:-.3px;margin:0 0 2px}}.lead{{font-size:9.8px;color:var(--gris);max-width:980px}}
h2{{font-size:10.5px;font-weight:800;color:var(--bleu);margin:8px 0 3px}}
section{{padding:0 16px}}
.ref{{color:var(--bleu);font-weight:700;font-size:7.6px}}
table{{width:100%;border-collapse:collapse}}thead{{display:table-header-group}}tr{{break-inside:avoid}}
th{{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.6px}}
td{{border-bottom:1px solid var(--filet);padding:2.2px 5px;vertical-align:top}}
td.f{{font-weight:700}}td.fn{{font-weight:700;color:var(--bleu)}}td.av{{color:var(--gris)}}
tr.dom td{{background:#f5f5f5;font-weight:800;font-size:9.6px;color:var(--bleu);border-bottom:2px solid var(--bleu);padding:3px 5px}}
tr.dom span{{color:var(--doux);font-weight:600;font-size:8.8px}}
.note{{font-size:8.6px;color:var(--doux);margin-top:5px}}
.src p{{font-size:7.8px;color:var(--gris);margin-bottom:1px}}.src b{{color:var(--bleu)}}
.pb{{break-before:page}}
.sign{{margin:8px 16px 0;display:flex;justify-content:space-between;gap:12px;border-top:2px solid var(--noir);padding-top:6px;font-size:8.6px;break-inside:avoid}}
.sign>div:first-child{{flex:none;width:300px}}
</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span><span>Cadrage stratégique &amp; roadmap · séance 06 · 18/12/2026</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>Écologie, inclusion, accessibilité, droits</b></span></div>
<div class="intro"><div class="eyebrow">06 · Écologie, inclusion, accessibilité, droits et autorisations</div>
<h1>Pensés dans les choix du projet, pas ajoutés à la fin.</h1>
<p class="lead">Pour chaque enjeu : une mesure concrète ou une vérification à planifier, et la personne compétente qui la valide. Nous repérons les points sensibles, nous ne certifions pas : la vérification revient au DPO, au juridique et aux magasins.</p></div>
<section><table>
<thead><tr><th style="width:14%">Repère</th><th style="width:12%">Fonctionnalités</th><th>Mesure ou vérification à planifier</th><th style="width:15%">À vérifier avec</th></tr></thead>
{''.join(rows)}
</table></section>

<div class="pb"></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>Droits des contenus</b></span></div>
<div class="intro"><div class="eyebrow">Droits et autorisations · les contenus déjà produits par l'équipe</div>
<h1>Chaque image, son et texte a une source et une vérification.</h1>
<p class="lead">Inventaire des contenus de la campagne et des visuels du dossier. Ce qui n'est pas encore vérifié est écrit tel quel, avec l'action à mener avant toute diffusion publique.</p></div>
<section><table>
<thead><tr><th style="width:17%">Contenu</th><th style="width:25%">Source</th><th style="width:25%">Droit ou licence</th><th>Vérification à faire</th></tr></thead>
{cont}
</table>
<h2>Sources</h2><div class="src">{src}</div>
</section>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital &amp; IA, Ynov</div>
<div style="text-align:right">Version du 18/12/2026 · à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : recherche des textes de référence et mise en page faites avec Claude ; points juridiques repérés, à faire vérifier par des personnes compétentes ; relecture par l'équipe.</div></div>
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
    h = ICI / "ecologie-droits.html"
    h.write_text(page(), encoding="utf-8")
    out = ICI / f"{NOM}.pdf"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", h.as_uri()], check=True, capture_output=True)
    print("PDF :", out.name)
