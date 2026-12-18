"""Matrice complète + matrice de traçabilité (cours Cadrage stratégique & roadmap, séance 05).

Base : le backlog (16 Backlog/build.py, F01-F15) et la note de cadrage (15 Note de cadrage).
Matrice complète : chaque fonctionnalité, rangée par domaine (parcours client, compte client, relation client),
avec sa priorité, les dimensions à vérifier (technique, organisation, budget, délai, réglementaire),
le point principal à vérifier et une conclusion. Aucune valeur chiffrée : ce sont des points à vérifier.
Matrice de traçabilité : Besoin → Objectif → Fonctionnalité → Critère de vérification.
Usage : python build.py  →  « Matrices IKEA.xlsx » + matrices.html + « Matrices IKEA.pdf »
F16 (obtenir de l'aide) = ajout proposé le 17/12 par Tobias, absent du backlog : à valider à trois.
"""
import html
import platform
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Matrices IKEA"
DIMS = ["Technique", "Organisation", "Budget", "Délai", "Réglementaire"]
T, O, B, D, R = DIMS

# Domaine, ID, nom, priorité (backlog), dimensions à vérifier, point principal à vérifier, conclusion
DOMAINES = [
    ("Parcours client", "Venir, se projeter, choisir, payer, repartir", [
        ("F01", "Pièce projetée au sol", "Must", [T, B, D, R],
         "Passage du scan IKEA Kreativ vers la projection au sol non vérifié ; matériel et pose à chiffrer ; le scan du logement est une donnée personnelle.", "Tester (prototype 2027)"),
        ("F02", "Prix livré chez soi", "Must", [T, O],
         "Tarifs de livraison des 3 Compact à obtenir d'IKEA ; le prix affiché doit être celui du ticket.", "Maintenir"),
        ("F03", "Venir sans voiture : itinéraire bus et tram", "Must", [O],
         "Qui met à jour la page de chaque Compact quand les horaires changent.", "Maintenir"),
        ("F04", "Repartir sans voiture : point relais, utilitaire", "Should", [O, B],
         "Services déjà proposés dans les 3 Compact et points relais partenaires à recenser.", "Maintenir (services existants)"),
        ("F06", "Kit premier appart / coloc", "Should", [O],
         "Composition et prix du kit à définir avec IKEA.", "Maintenir"),
        ("F15", "Faux produits à trouver en rayon", "Could", [O, B],
         "Humour à tester en groupes tests en 2027 ; place en rayon dans un petit magasin.", "Tester (groupes tests 2027)"),
    ]),
    ("Compte client", "Compte IKEA Family et appli IKEA existante", [
        ("F12", "Consentement aux données (RGPD)", "Must", [T, R],
         "Base légale, durée de conservation et accord de partage des données avec IKEA avant toute mesure.", "Maintenir (condition du commanditaire)"),
        ("F10", "Code de campagne par canal, relevé en caisse", "Must", [T, R],
         "Relevé du code en caisse ; contrepartie pour le jeune à définir ; suivi du code = donnée personnelle.", "Maintenir"),
        ("F11", "Questionnaire de satisfaction dans l'appli", "Must", [T, R],
         "IKEA doit partager l'âge des répondants ; questionnaire à intégrer dans l'appli existante.", "Maintenir"),
        ("F08", "Coworking sur réservation (IKEA Family)", "Should", [O, B, D],
         "Place disponible à côté du café et de la projection ; barista et réservation à organiser. Ajusté le 18/12 : Angers seulement pendant le pilote.", "Adapter (Angers seulement, dossier 21)"),
        ("F07", "Avantage étudiant", "Could", [B, R],
         "Nature et montant à fixer avec IKEA ; le justificatif étudiant est une donnée personnelle de plus.", "Adapter (règles à définir)"),
    ]),
    ("Relation client", "Aide, reprise, événements, contenus", [
        ("F16", "Obtenir de l'aide : conseiller dans l'appli et en magasin", "Should", [O],
         "Qui répond, sur quels canaux et à quelles heures ; services d'aide IKEA existants à recenser. Ajout proposé, absent du backlog.", "Adapter (à valider à trois)"),
        ("F05", "Reprise immédiate déduite du panier", "Should", [T, O, B],
         "Grille de rachat IKEA existante, contrôle qualité en caisse et stockage des meubles repris.", "Adapter (grille existante)"),
        ("F13", "Récupérer la vidéo de son moment", "Should", [T, R],
         "Captation en magasin et droit à l'image des autres clients filmés.", "Tester (prototype 2027)"),
        ("F14", "Repost des contenus des jeunes, avec leur accord", "Should", [O, R],
         "Qui demande l'accord, modère et reposte ; droits d'usage des vidéos.", "Maintenir"),
        ("F09", "Inscription aux DJ sets et aux ateliers", "Could", [O, B, R],
         "Accord du centre commercial, horaires après la fermeture, sécurité du public. Ajusté le 18/12 : 1 par trimestre et par Compact.", "Adapter (1 par trimestre, dossier 21)"),
    ]),
]
WONT = [("—", "Livraison en vélo cargo en 2 h", "Won't", [],
         "Retirée le 14/12 : Compact à 6-8 km de la mairie, aucun service IKEA France actif.", "Abandonner (ajustement A1, dossier 21)")]

# Traçabilité : besoin (verbe, point de vue du jeune), puis lignes (objectif, fonctionnalité, critère de vérification)
TRACE = [
    ("Connaître", "Savoir si les meubles rentrent avant d'acheter", "B1", [
        ("O1 · O3", "F01 Pièce projetée au sol",
         "Au prototype 2027, un jeune voit sa pièce scannée au sol à l'échelle 1 et remplace un meuble sans aide ; pendant le pilote, part des acheteurs 18-25 ans ayant utilisé la projection suivie chaque mois."),
    ]),
    ("Connaître", "Connaître le prix total livré avant de payer", "B1 · B3", [
        ("O1", "F02 Prix livré chez soi",
         "Le prix livré s'affiche avant la validation et correspond au ticket de caisse sur des adresses tests autour des 3 Compact."),
    ]),
    ("Connaître", "Savoir comment venir sans voiture", "B2", [
        ("O1", "F03 Itinéraire bus et tram",
         "La page de chaque Compact donne les lignes depuis la gare et le campus ; la question « accès » du questionnaire (F11) baisse comme frein entre 2027 et le bilan 2028."),
    ]),
    ("Obtenir de l'aide", "Être aidé pour choisir, mesurer et monter", "B1 · B2", [
        ("O3", "F16 Conseiller dans l'appli et en magasin (ajout proposé)",
         "Une demande d'aide reçoit une réponse aux heures annoncées ; la note « aide reçue » du questionnaire (F11) est suivie chaque mois."),
        ("O3", "F04 Point relais et location d'utilitaire",
         "Un jeune sans voiture trouve dans l'appli une solution pour ramener un gros meuble (relais ou utilitaire) avant de payer."),
    ]),
    ("S'équiper", "S'équiper vite avec un budget serré", "B3", [
        ("O1", "F05 Reprise immédiate",
         "Le montant de reprise, fixé par la grille de contrôle qualité, est déduit du panier en caisse et apparaît sur le ticket."),
        ("O1", "F06 Kit premier appart / coloc",
         "Le kit s'achète en un seul ajout au panier ; un colocataire peut retirer les articles qu'il a déjà."),
        ("O1", "F07 Avantage étudiant",
         "Après validation du justificatif, l'avantage s'applique en caisse et apparaît sur le ticket."),
    ]),
    ("Se retrouver", "S'inspirer et rencontrer la marque", "B4", [
        ("O3 · O1", "F08 Coworking sur réservation",
         "Une place réservée est disponible à l'heure dite ; les ventes des meubles d'exposition du coworking sont suivies pendant le pilote à Angers."),
        ("O4", "F09 DJ sets et ateliers",
         "Inscription confirmée avant l'événement ; nombre de contenus publiés par d'autres qu'IKEA après chaque événement (écoute sociale)."),
        ("O4", "F15 Faux produits en rayon",
         "Les groupes tests 2027 comprennent et apprécient l'humour ; les faux produits apparaissent dans des contenus de jeunes."),
    ]),
    ("Partager", "Partager ses moments, s'il en a envie", "B4", [
        ("O4", "F13 Récupérer la vidéo de son moment",
         "La vidéo arrive sur le téléphone du jeune après la projection ou l'atelier, sans contrepartie demandée."),
        ("O4", "F14 Repost avec accord",
         "Aucun contenu n'est reposté sans accord écrit du créateur ; part des contenus non produits par IKEA mesurée chaque mois (cible 2 sur 3)."),
    ]),
    ("Donner son avis", "Dire ce qui a marché ou non", "B2 · B4", [
        ("O3", "F11 Questionnaire dans l'appli",
         "Le questionnaire se remplit en moins d'une minute ; part des notes de 4 ou 5 sur 5 calculée chaque mois (cible 85 %)."),
    ]),
    ("Garder la main", "Garder la main sur ses données", "C1", [
        ("O1 · O2 · O3", "F12 Consentement aux données",
         "Scan, âge et suivi du code s'acceptent ou se refusent séparément ; aucune mesure ne démarre avant l'accord données signé avec IKEA."),
        ("O2", "F10 Code de campagne relevé en caisse",
         "Chaque nouveau client 18-25 ans qui a un code le voit relevé en caisse ; part des nouveaux clients venus par la campagne calculée chaque mois (cible 25 %)."),
    ]),
]

OBJ = [("O1", "Business : ×2 nouveaux clients 18-25 ans par Compact et par an"),
       ("O2", "Marketing : 1 nouveau client 18-25 ans sur 4 arrive par la campagne"),
       ("O3", "Expérience : 85 % des 18-25 ans satisfaits"),
       ("O4", "Notoriété : 2 contenus sur 3 publiés par d'autres qu'IKEA")]

CONCL = {"Tester": "#fff3b0", "Maintenir": "#d6e6f5", "Adapter": "#e8f0f8", "Différer": "#ffe2c2", "Abandonner": "#f4d6d6"}


def couleur(c):
    return next(v for k, v in CONCL.items() if c.startswith(k))


def lignes():
    return [(dom, f) for dom, _, fs in DOMAINES for f in fs]


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter
    BLEU = "0058A3"
    base, gras = Font(name="Noto Sans", size=10), Font(name="Noto Sans", size=10, bold=True)
    wrap, centre = Alignment(wrap_text=True, vertical="top"), Alignment(horizontal="center", vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))

    def entete(ws, r, cols):
        for i, (t, w) in enumerate(cols, 1):
            c = ws.cell(r, i, t)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
            c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
            ws.column_dimensions[get_column_letter(i)].width = w

    wb = Workbook()
    ws = wb.active
    ws.title = "Matrice complète"
    ws["A1"] = "Matrice complète · IKÉASTRE"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    ws["A2"] = "● = dimension à vérifier · conclusions fondées sur des points à vérifier, sans valeur chiffrée"
    ws["A2"].font = Font(name="Noto Sans", size=10, color="484848")
    entete(ws, 4, [("Domaine", 16), ("ID", 6), ("Fonctionnalité", 40), ("Priorité", 10)] + [(d, 13) for d in DIMS]
           + [("Point principal à vérifier", 70), ("Conclusion", 28)])
    r = 4
    for dom, (fid, nom, prio, dims, point, concl) in lignes() + [("Hors périmètre", w) for w in WONT]:
        r += 1
        vals = [dom, fid, nom, prio] + ["●" if d in dims else "" for d in DIMS] + [point, concl]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font, c.alignment, c.border = base, wrap, filet
            if 5 <= i <= 9:
                c.alignment, c.font = centre, Font(name="Noto Sans", size=12, bold=True, color="C8102E")
        ws.cell(r, 3).font = gras
        ws.cell(r, 11).font = gras
        ws.cell(r, 11).fill = PatternFill("solid", fgColor=couleur(concl)[1:])
    ws.freeze_panes = "D5"

    w = wb.create_sheet("Traçabilité")
    w["A1"] = "Matrice de traçabilité · Besoin → Objectif → Fonctionnalité → Critère de vérification"
    w["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    entete(w, 3, [("Famille", 16), ("Besoin (du jeune)", 36), ("Réf. note", 10), ("Objectif", 12), ("Fonctionnalité", 40),
                  ("Critère de vérification", 90)])
    r = 3
    for fam, besoin, ref, rows in TRACE:
        for obj, f, crit in rows:
            r += 1
            for i, v in enumerate([fam, besoin, ref, obj, f, crit], 1):
                c = w.cell(r, i, v)
                c.font, c.alignment, c.border = base, wrap, filet
            w.cell(r, 1).font = gras
            w.cell(r, 5).font = Font(name="Noto Sans", size=10, bold=True, color=BLEU)
    r += 2
    for code, txt in OBJ:
        w.cell(r, 1, code).font = gras
        w.cell(r, 2, txt).font = base
        r += 1
    w.freeze_panes = "C4"
    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


def e(s):
    return html.escape(s, quote=False)


def page():
    rows = []
    for dom, sous, fs in DOMAINES:
        rows.append(f'<tr class="dom"><td colspan="{len(DIMS) + 4}">{e(dom)} <span>· {e(sous)}</span></td></tr>')
        for fid, nom, prio, dims, point, concl in fs:
            rows.append(f'<tr><td class="f"><b>{fid}</b> {e(nom)}</td><td class="p {prio[:2].lower()}">{prio}</td>'
                        + "".join(f'<td class="d">{"●" if d in dims else ""}</td>' for d in DIMS)
                        + f'<td>{e(point)}</td><td class="c" style="background:{couleur(concl)}">{e(concl)}</td></tr>')
    rows.append('<tr class="dom"><td colspan="9">Hors périmètre <span>· Won\'t de la note de cadrage</span></td></tr>')
    for fid, nom, prio, dims, point, concl in WONT:
        rows.append(f'<tr><td class="f">{e(nom)}</td><td class="p wo">{prio}</td>' + '<td class="d"></td>' * len(DIMS)
                    + f'<td>{e(point)}</td><td class="c" style="background:{couleur(concl)}">{e(concl)}</td></tr>')

    tr = []
    for fam, besoin, ref, lst in TRACE:
        for k, (obj, f, crit) in enumerate(lst):
            tete = (f'<td class="fam" rowspan="{len(lst)}"><b>{e(fam)}</b>{e(besoin)}<i>{ref}</i></td>' if k == 0 else "")
            tr.append(f'<tr>{tete}<td class="o">{obj}</td><td class="f">{e(f)}</td><td>{e(crit)}</td></tr>')

    leg = "".join(f'<span><b>{c}</b> {e(t)}</span>' for c, t in OBJ)
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>Matrices · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>
:root{{--noir:#111;--gris:#484848;--doux:#767676;--filet:#dfdfdf;--bleu:#0058a3;--jaune:#ffda1a;--rouge:#c8102e}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;font-size:8.6px;line-height:1.3;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
@page{{size:A4 landscape;margin:6mm 8mm}}
.page{{background:#fff;max-width:1120px;margin:20px auto;padding:0 0 14px}}
@media print{{body{{background:#fff}}.page{{margin:0;max-width:none}}}}
.topbar{{height:22px;background:var(--noir);color:#fff;font-size:9px;display:flex;align-items:center;justify-content:space-between;padding:0 16px}}
.topbar .ctr::before{{content:"";display:inline-block;width:7px;height:7px;border-radius:50%;background:var(--jaune);margin-right:6px}}
.nav{{display:flex;align-items:center;gap:16px;padding:5px 16px 0}}.nav img{{height:20px}}.crumbs{{font-size:10px;color:var(--gris)}}.crumbs b{{color:var(--noir)}}
.intro{{padding:2px 16px 4px}}.eyebrow{{color:var(--bleu);font-weight:700;font-size:10px}}
h1{{font-size:17px;font-weight:800;letter-spacing:-.3px;margin:0 0 2px}}.lead{{font-size:9.8px;color:var(--gris)}}
.lead .pt{{color:var(--rouge);font-weight:800}}
section{{padding:0 16px}}
table{{width:100%;border-collapse:collapse}}thead{{display:table-header-group}}tr{{break-inside:avoid}}
th{{background:var(--bleu);color:#fff;text-align:left;padding:3px 5px;font-weight:700;font-size:8.4px}}
th.d{{text-align:center}}
td{{border-bottom:1px solid var(--filet);padding:2.5px 5px;vertical-align:top}}
td.f{{font-weight:600}}td.f b{{color:var(--bleu);font-weight:800}}
td.d{{text-align:center;color:var(--rouge);font-size:13px;line-height:1;vertical-align:middle}}
td.p{{font-weight:800;white-space:nowrap}}td.p.mu{{background:var(--jaune)}}td.p.sh{{background:#d6e6f5}}td.p.co{{background:#eee}}td.p.wo{{background:#f4d6d6}}
td.c{{font-weight:800;font-size:8.8px}}
tr.dom td{{background:#f5f5f5;font-weight:800;font-size:9.4px;color:var(--bleu);border-bottom:2px solid var(--bleu);padding:3px 5px}}
tr.dom span{{color:var(--doux);font-weight:600;font-size:9px}}
td.fam{{width:19%;background:#fafafa;border-right:1px solid var(--filet)}}td.fam b{{display:block;color:var(--bleu);font-size:9.6px;font-weight:800}}
td.fam i{{display:block;font-style:normal;color:var(--doux);font-size:8.4px;margin-top:2px}}
td.o{{font-weight:800;white-space:nowrap}}
.leg{{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:8.8px;color:var(--gris);margin:6px 0 0}}.leg b{{color:var(--bleu)}}
.note{{font-size:8.6px;color:var(--doux);margin-top:5px}}
.pb{{break-before:page}}
.sign{{margin:6px 16px 0;display:flex;justify-content:space-between;gap:12px;border-top:2px solid var(--noir);padding-top:6px;font-size:8.6px;break-inside:avoid}}
</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z · Brand Experience 2030</span><span>Cadrage stratégique &amp; roadmap · séance 05 · 17/12/2026</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>Matrice complète</b></span></div>
<div class="intro"><div class="eyebrow">Matrice complète · pilote 2028 dans les 3 IKEA Compact</div>
<h1>Ce qu'il faut vérifier avant de lancer chaque fonctionnalité.</h1>
<p class="lead"><span class="pt">●</span> = dimension à vérifier · conclusions fondées sur des points à vérifier, sans valeur chiffrée. Fonctionnalités du backlog (dossier 16), rangées par domaine puis par priorité MoSCoW.</p></div>
<section><table>
<thead><tr><th style="width:22%">Fonctionnalité</th><th style="width:6%">Priorité</th>{''.join(f'<th class="d" style="width:6.2%">{d}</th>' for d in DIMS)}<th>Point principal à vérifier</th><th style="width:14%">Conclusion</th></tr></thead>
{''.join(rows)}
</table>
<p class="note"><b>Tester</b> : à prouver en 2027 ou pendant le pilote avant de s'engager · <b>Maintenir</b> : gardé tel quel · <b>Adapter</b> : gardé, en s'appuyant sur l'existant ou des règles à définir · <b>Différer</b> : pas dans ce lot · <b>Abandonner</b> : retiré du projet. Priorités = proposition du backlog, à valider à trois.</p>
</section>

<div class="pb"></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>Matrice de traçabilité</b></span></div>
<div class="intro"><div class="eyebrow">Matrice de traçabilité · Besoin → Objectif → Fonctionnalité → Critère de vérification</div>
<h1>Chaque fonctionnalité répond à un besoin et sert un objectif.</h1>
<p class="lead">Besoins vus par le jeune (persona Léa), repris de la note de cadrage (B1-B4, condition RGPD C1). Le critère de vérification dit comment on saura que c'est atteint.</p></div>
<section><table>
<thead><tr><th>Besoin</th><th style="width:8%">Objectif</th><th style="width:22%">Fonctionnalité</th><th>Critère de vérification</th></tr></thead>
{''.join(tr)}
</table>
<div class="leg">{leg}</div>
<p class="note">Cibles des objectifs : note de cadrage, partie 02 (échéance 31/12/2031). F16 « obtenir de l'aide » est un ajout proposé le 17/12, absent du backlog : à valider à trois.</p>
</section>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital &amp; IA, Ynov</div>
<div style="text-align:right">Version du 18/12/2026 (périmètre ajusté, dossier 21) · à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : mise en forme faite avec Claude à partir du backlog et de la note de cadrage ; décisions et relecture par l'équipe.</div></div>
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
    h = ICI / "matrices.html"
    h.write_text(page(), encoding="utf-8")
    out = ICI / f"{NOM}.pdf"
    subprocess.run([chrome(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", h.as_uri()], check=True, capture_output=True)
    print("PDF :", out.name)
