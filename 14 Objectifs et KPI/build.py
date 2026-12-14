"""Tableau objectifs / KPI (cours Cadrage stratégique & roadmap, séance 02).

Version 2 (14/12/2026) : cap 2030 sur les 18-25 ans (brief). Version 1 dans « Version 1 (pilote 6 mois) ».\nUsage : python build.py  →  « Objectifs et KPI IKEA.xlsx » + objectifs-kpi.html + « Objectifs et KPI IKEA.pdf »
Les cibles sont des choix de l'équipe (à valider à trois), pas des données.
"""
import html
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Objectifs et KPI IKEA"

INTRO = ("PFR Brand Experience 2030. Cap tiré du brief : devenir le réflexe des 18-25 ans à chaque emménagement, en les faisant venir "
         "dans les IKEA Compact (3 ouverts aujourd'hui, 10 de plus prévus d'ici 2030). « À mesurer » = aucune donnée publique fiable : "
         "on la relève en 2027 sur les Compact ouverts. Les cibles sont des choix de l'équipe, à négocier avec Ingka.")

CAP = [
    ("Actions pour les 18-25 ans", "nos 4 mises en place (pièce projetée garder / remplacer, prix chez toi, reprise immédiate, vélo cargo en 2 h), "
     "des événements en magasin, un kit premier appart / coloc à prix fixe, un avantage étudiant."),
    ("Communication décalée", "positionnement « À ta mesure, pas au prix du sur-mesure », ton humoristique aux codes Gen Z : "
     "TikTok / Reels, posts décalés sur X, carrousel des faux produits."),
]

OBJ = [
    {
        "dim": "Business",
        "objectif": "D'ici le 31/12/2030, doubler le nombre de nouveaux clients de 18 à 25 ans par IKEA Compact et par an, par rapport à 2027. Jalon : premier bilan fin 2027 sur les 3 Compact ouverts.",
        "kpi": "Nouveaux clients 18-25 ans par Compact et par an",
        "formule": "Nombre de comptes IKEA (âge déclaré 18-25 ans) dont le premier achat chez IKEA a lieu dans un Compact ÷ nombre de Compact ouverts toute l'année",
        "complementaire": "Taux de réachat à 12 mois : part de ces nouveaux clients qui rachètent dans l'année (indicateur prévu dans notre brief déconstruit)",
        "depart": "À mesurer : année 2027, sur Limoges, Le Mans et Angers. IKEA ne publie pas ce chiffre.",
        "cible": "×2 en 2030 (cible d'équipe, à négocier avec Ingka). Le besoin revient souvent : 79 % des ménages de moins de 30 ans ont emménagé il y a moins de 4 ans, ce qui fait un vivier qui se renouvelle.",
        "echeance": "31/12/2030 (jalon 31/12/2027)",
        "source": "Comptes IKEA et tickets de caisse des Compact. Trimestriel.",
        "pourquoi": "« Ramener plus de jeunes » se lit dans les premiers achats, pas dans les visites. Le ratio par Compact évite de compter comme un succès la simple ouverture de nouveaux magasins.",
        "refs": [1, 2, 3],
    },
    {
        "dim": "Marketing",
        "objectif": "D'ici le 31/12/2030, 1 nouveau client de 18 à 25 ans sur 4 dans les Compact arrive par la campagne décalée « À ta mesure, pas au prix du sur-mesure ».",
        "kpi": "Part des nouveaux clients 18-25 ans venus par la campagne (%)",
        "formule": "Nouveaux clients 18-25 ans ayant activé en caisse un code de la campagne (un code par canal : TikTok, X, Instagram) ÷ nouveaux clients 18-25 ans × 100",
        "complementaire": "Taux de partage des contenus : partages ÷ vues (indicateur prévu dans notre brief déconstruit)",
        "depart": "0 : la campagne n'existe pas encore (donnée fiable).",
        "cible": "25 % en 2030 (cible d'équipe). Les grands IKEA en bord de route font office de panneau publicitaire ; un Compact, plus petit, n'a pas cet avantage : la campagne doit faire une part du travail.",
        "echeance": "31/12/2030 (jalon 31/12/2027)",
        "source": "Codes de campagne relevés en caisse et statistiques des réseaux sociaux. Mensuel.",
        "pourquoi": "Le code par canal relie un contenu à un achat en magasin : on mesure si l'humour fait venir, pas seulement s'il fait rire. Le taux de partage dit si le ton prend.",
        "refs": [3, 4],
    },
    {
        "dim": "Expérience utilisateur",
        "objectif": "D'ici le 31/12/2030, 85 % des 18-25 ans interrogés après leur passage dans un Compact se disent satisfaits (note de 4 ou 5 sur 5).",
        "kpi": "Taux de satisfaction des 18-25 ans (%)",
        "formule": "Réponses de 18-25 ans notant 4 ou 5 sur 5 ÷ réponses de 18-25 ans × 100 (questionnaire court envoyé par l'appli après l'achat)",
        "complementaire": "Part des 18-25 ans ayant utilisé au moins une action jeunes (pièce projetée, kit, événement, avantage étudiant)",
        "depart": "À mesurer : premier questionnaire en 2027. La seule note publique, 1,4/5 sur Trustpilot, porte sur tous les clients et sur tout IKEA.",
        "cible": "85 % (cible d'équipe). Les plaintes visibles portent sur la livraison et le service : nos actions visent ces irritants (prix livré connu tôt, vélo cargo en 2 h, reprise immédiate).",
        "echeance": "31/12/2030 (jalon 31/12/2027)",
        "source": "Questionnaire dans l'appli IKEA après l'achat. Mensuel.",
        "pourquoi": "Un jeune qui revient, c'est un jeune satisfait du passage en magasin. Le taux de satisfaction dit si les actions tiennent leur promesse, l'indicateur complémentaire dit si elles sont utilisées.",
        "refs": [5, 6],
    },
]

SOURCES = [
    "Équipe IKÉASTRE, Atelier « brief déconstruit » (objectif business et indicateurs à mesurer) — dépôt, 06 Atelier brief déconstruit/Atelier brief déconstruit.pdf",
    "IKEA France, communiqué ChooseFrance 2026, 01/06/2026 — https://www.ikea.com/fr/fr/files/pdf/1f/03/1f03faa1/fr_pressrelease_choosefrance_fy26.pdf",
    "Insee, Conditions de logement début 2024 (Insee Première n° 2090), 21/01/2026 — https://www.insee.fr/fr/statistiques/8727513",
    "eMarketer, « Ikea's small-format strategy gets a reality check », 05/10/2026 — https://www.emarketer.com/content/ikea-small-format-store-closures-retail-strategy",
    "Trustpilot, page IKEA, consultée le 23/11/2026 — https://fr.trustpilot.com/review/www.ikea.com",
    "Trustpilot, avis « IKEA /TRUSK 2 lapins de suite », 12/12/2026 — https://fr.trustpilot.com/reviews/6b1d1b27f511096568d146e0",
]


def refs(o):
    return ", ".join(f"[{i}]" for i in o["refs"])


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    BLEU, JAUNE = "0058A3", "FFDB00"
    base = Font(name="Noto Sans", size=10)
    wrap = Alignment(wrap_text=True, vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))
    wb = Workbook()
    ws = wb.active
    ws.title = "Objectifs et KPI"
    ws["A1"] = "Tableau objectifs / KPI · IKÉASTRE"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    ws["A2"] = INTRO
    ws["A2"].font = Font(name="Noto Sans", size=10, color="484848")
    for k, (t, v) in enumerate(CAP):
        ws.cell(3 + k, 1, f"{t} : {v}").font = Font(name="Noto Sans", size=10)
    cols = [("Dimension", 14), ("Objectif SMART", 45), ("KPI principal", 26), ("Formule", 40),
            ("Indicateur complémentaire", 28), ("Départ", 28), ("Cible", 42), ("Échéance", 12),
            ("Source / fréquence", 30), ("Pourquoi ce KPI", 40), ("Sources", 10)]
    r0 = 6
    for i, (t, w) in enumerate(cols, 1):
        c = ws.cell(r0, i, t)
        c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
        c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
        ws.column_dimensions[get_column_letter(i)].width = w
    for r, o in enumerate(OBJ, r0 + 1):
        vals = [o["dim"], o["objectif"], o["kpi"], o["formule"], o["complementaire"], o["depart"],
                o["cible"], o["echeance"], o["source"], o["pourquoi"], refs(o)]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font, c.alignment, c.border = base, wrap, filet
        ws.cell(r, 1).font = Font(name="Noto Sans", size=10, bold=True)
        ws.cell(r, 1).fill = PatternFill("solid", fgColor=JAUNE)
        ws.cell(r, 3).font = Font(name="Noto Sans", size=10, bold=True, color=BLEU)
    ws.freeze_panes = ws.cell(r0 + 1, 3)
    w2 = wb.create_sheet("Sources")
    w2.column_dimensions["A"].width = 6
    w2.column_dimensions["B"].width = 140
    for i, s in enumerate(SOURCES, 1):
        w2.cell(i, 1, f"[{i}]").font = Font(name="Noto Sans", size=10, bold=True)
        w2.cell(i, 2, s).font = base
    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


CSS = """
:root{--noir:#111;--gris-texte:#484848;--gris-doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;--bleu:#0058a3;--jaune:#ffdb00}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 landscape;margin:10mm 10mm 12mm}
.page{background:#fff;max-width:1180px;margin:24px auto;padding:0 0 24px}
@media print{body{background:#fff}.page{margin:0;max-width:none;zoom:.8}}
.topbar{height:26px;background:var(--noir);color:#fff;font-size:10.5px;display:flex;align-items:center;justify-content:space-between;padding:0 24px}
.topbar .ctr{display:flex;align-items:center;gap:8px}.topbar .ctr::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--jaune)}
.nav{display:flex;align-items:center;gap:22px;padding:12px 24px 4px}
.nav img{height:24px}.crumbs{font-size:11.5px;color:var(--gris-texte)}.crumbs b{color:var(--noir)}
.intro{padding:6px 24px 12px}
.eyebrow{color:var(--bleu);font-weight:700;font-size:12px}
h1{font-size:26px;font-weight:800;letter-spacing:-.4px;margin:3px 0 5px}
.lead{font-size:12px;color:var(--gris-texte);max-width:1000px;line-height:1.45}
.cap{margin-top:8px;background:#fff8cc;border-left:4px solid var(--jaune);padding:7px 11px;font-size:11px;line-height:1.45;max-width:1080px}
.cap b{color:var(--bleu)}
.grille{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;padding:0 24px}
.carte{border:1px solid var(--filet);border-radius:6px;overflow:hidden;break-inside:avoid;display:flex;flex-direction:column}
.carte .tete{background:var(--bleu);color:#fff;padding:9px 12px}
.carte .tete .dim{display:inline-block;background:var(--jaune);color:var(--noir);font-size:10px;font-weight:800;padding:2px 7px;border-radius:3px;text-transform:uppercase;letter-spacing:.3px}
.carte .tete p{font-size:11.5px;font-weight:700;line-height:1.4;margin-top:6px}
.carte dl{padding:4px 12px 10px;font-size:10px;line-height:1.4}
.carte dt{font-weight:700;color:var(--bleu);margin-top:7px;font-size:9.5px;text-transform:uppercase;letter-spacing:.3px}
.carte dd{color:var(--noir)}
.carte dd.kpi{font-weight:700;font-size:11px}
.carte dd.formule{background:var(--fond);padding:5px 7px;border-radius:4px;font-size:9.8px}
.src{color:var(--gris-doux);font-size:9.5px}
.sources{margin:12px 24px 0;font-size:8.8px;color:var(--gris-texte);line-height:1.5}
.sources b{color:var(--noir)}
.sources a{color:var(--bleu);text-decoration:none;word-break:break-all}
.foot{margin:10px 24px 0;font-size:9px;color:var(--gris-doux);border-top:1px solid var(--filet);padding-top:6px}
"""


def lien(t):
    if " — http" in t:
        a, u = t.split(" — ", 1)
        return f'{html.escape(a)} — <a href="{html.escape(u)}">{html.escape(u)}</a>'
    return html.escape(t)


def page():
    e = html.escape
    cartes = []
    for i, o in enumerate(OBJ, 1):
        champs = [("KPI principal", o["kpi"], "kpi"), ("Formule", o["formule"], "formule"),
                  ("Indicateur complémentaire", o["complementaire"], ""), ("Départ", o["depart"], ""),
                  ("Cible", o["cible"], ""), ("Échéance", o["echeance"], ""),
                  ("Source / fréquence", o["source"], ""), ("Pourquoi ce KPI", o["pourquoi"], "")]
        dl = "".join(f'<dt>{e(t)}</dt><dd class="{c}">{e(v)}</dd>' for t, v, c in champs)
        cartes.append(f'<div class="carte"><div class="tete"><span class="dim">Objectif {i} · {e(o["dim"])}</span>'
                      f'<p>{e(o["objectif"])}</p></div><dl>{dl}<dt>Sources</dt><dd class="src">{refs(o)}</dd></dl></div>')
    cap = '<div class="cap">' + "".join(f"<p><b>{e(t)} :</b> {e(v)}</p>" for t, v in CAP) + "</div>"
    srcs = " · ".join(f"<b>[{i}]</b> {lien(s)}" for i, s in enumerate(SOURCES, 1))
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{NOM} · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z</span><span>Cadrage stratégique · séance 02</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Notre proposition › <b>Objectifs et KPI</b></span></div>
<div class="intro"><div class="eyebrow">Tableau objectifs / KPI</div><h1>Plus de 18-25 ans dans les IKEA Compact d'ici 2030.</h1>
<p class="lead">{e(INTRO)}</p>{cap}</div>
<div class="grille">{''.join(cartes)}</div>
<div class="sources">{srcs}</div>
<div class="foot">Cibles = choix de l'équipe, à valider à trois et à caler avec le budget. Concept académique indépendant, non affilié à IKEA. Préparé avec l'aide de l'IA, relu par l'équipe.</div>
</div></body></html>"""


def pdf(src, out):
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    return out


if __name__ == "__main__":
    try:
        print("Excel :", excel().name)
    except PermissionError:
        print("Excel ouvert ailleurs : fermez-le puis relancez build.py pour le mettre à jour")
    h = ICI / "objectifs-kpi.html"
    h.write_text(page(), encoding="utf-8")
    print("PDF :", pdf(h, ICI / f"{NOM}.pdf").name)
