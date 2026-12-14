"""Tableau objectifs / KPI (cours Cadrage stratégique & roadmap, séance 02).

Usage : python build.py  →  « Objectifs et KPI IKEA.xlsx » + objectifs-kpi.html + « Objectifs et KPI IKEA.pdf »
Les cibles sont des choix de l'équipe (à valider à trois), pas des données.
"""
import html
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Objectifs et KPI IKEA"

INTRO = ("Pilote dans un IKEA Compact (par exemple Angers) de mars à août 2027. Trois objectifs, un par dimension du projet. "
         "« À mesurer » = aucune donnée publique fiable aujourd'hui : on la relève le mois avant le lancement.")

OBJ = [
    {
        "dim": "Business",
        "objectif": "D'ici le 31/08/2027, dans le Compact pilote, le panier moyen des 18-29 ans qui font une séance de pièce projetée est supérieur de 15 % à celui des 18-29 ans qui n'en font pas.",
        "kpi": "Écart de panier moyen (%)",
        "formule": "(panier moyen des 18-29 ans avec séance − panier moyen des 18-29 ans sans séance) ÷ panier moyen des 18-29 ans sans séance × 100",
        "complementaire": "Montant de reprise déduit et dépensé le jour même (€)",
        "depart": "À mesurer (février 2027, groupe sans séance). Aucun chiffre public sur le panier moyen d'un Compact.",
        "cible": "+15 %. À négocier avec Ingka. Ordre de grandeur : les clients web + magasin dépensent +27 % en magasin (Criteo, France, 2017). On vise la moitié pour rester prudents.",
        "echeance": "31/08/2027",
        "source": "Tickets de caisse reliés au compte IKEA scanné en début de séance. Mensuel.",
        "pourquoi": "Notre pari, c'est l'achat additionnel en magasin. Comparer à un groupe témoin du même magasin isole l'effet de la séance.",
        "refs": [1],
    },
    {
        "dim": "Marketing",
        "objectif": "D'ici le 31/08/2027, 1 000 jeunes de 18 à 29 ans différents ont utilisé la pièce projetée dans le Compact pilote.",
        "kpi": "Nombre de 18-29 ans distincts ayant fait au moins une séance",
        "formule": "Nombre de comptes IKEA distincts (âge déclaré 18-29 ans) ayant lancé au moins une séance de projection",
        "complementaire": "Part des séances venant d'un compte créé dans le mois (nouveaux clients, %)",
        "depart": "0 (service nouveau, fiable).",
        "cible": "1 000, soit environ 40 par semaine ou 6 à 7 par jour d'ouverture. Modeste face au passage en magasin : 7 000 à 8 500 visiteurs le jour de l'ouverture à Limoges et au Mans (chiffres annoncés par IKEA).",
        "echeance": "31/08/2027",
        "source": "Données de l'appli IKEA (scan lancé au Compact). Hebdomadaire.",
        "pourquoi": "Le risque d'un petit format, c'est de ne pas attirer assez de monde (fermetures aux États-Unis). Ce KPI dit si le service fait venir les jeunes.",
        "refs": [2, 3],
    },
    {
        "dim": "Expérience utilisateur",
        "objectif": "Du 01/03 au 31/08/2027, 90 % des livraisons en vélo cargo du Compact pilote arrivent dans le créneau de 2 h annoncé à l'achat.",
        "kpi": "Taux de ponctualité des livraisons (%)",
        "formule": "Livraisons arrivées dans le créneau annoncé ÷ livraisons prévues (annulations comprises) × 100",
        "complementaire": "Note de satisfaction après livraison (sur 5), envoyée par l'appli",
        "depart": "À mesurer. IKEA ne publie pas sa ponctualité de livraison.",
        "cible": "90 %, à négocier avec Olvo dans le contrat. La livraison est le premier irritant client : note de 1,4/5 sur Trustpilot, rendez-vous annulés sans prévenir.",
        "echeance": "31/08/2027",
        "source": "Suivi des livraisons du partenaire (Olvo). Hebdomadaire.",
        "pourquoi": "La promesse « chez toi en 2 h » ne vaut que si elle est tenue. Compter les annulations comme des retards évite un taux flatteur.",
        "refs": [4, 5, 6],
    },
]

SOURCES = [
    "Criteo, Shopper Story France, 2017 — https://www.criteo.com/fr/wp-content/uploads/sites/4/2017/12/ShopperStory-ExecSummary-FR.pdf",
    "Ouest-France / Le Maine Libre, « Ikea : 8 500 visiteurs lors de la journée d'ouverture du magasin du Mans », 09/07/2026 — https://www.ouest-france.fr/economie/entreprises/ikea/ikea-8-500-visiteurs-lors-de-la-journee-douverture-du-magasin-du-mans-765b7a34-7b66-11f1-a705-e1977a1c2ed8",
    "eMarketer, « Ikea's small-format strategy gets a reality check », 05/10/2026 — https://www.emarketer.com/content/ikea-small-format-store-closures-retail-strategy",
    "Trustpilot, page IKEA, consultée le 23/11/2026 — https://fr.trustpilot.com/review/www.ikea.com",
    "Trustpilot, avis « IKEA /TRUSK 2 lapins de suite », 12/12/2026 — https://fr.trustpilot.com/reviews/6b1d1b27f511096568d146e0",
    "Neozone, vélos cargo IKEA avec Olvo, mis à jour le 22/12/2025 — https://www.neozone.org/ecologie-planete/ikea-la-livraison-en-velo-cargo-pour-reduire-son-empreinte-carbone/",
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
    cols = [("Dimension", 14), ("Objectif SMART", 45), ("KPI principal", 26), ("Formule", 40),
            ("Indicateur complémentaire", 28), ("Départ", 28), ("Cible", 42), ("Échéance", 12),
            ("Source / fréquence", 30), ("Pourquoi ce KPI", 40), ("Sources", 10)]
    r0 = 4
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
@media print{body{background:#fff}.page{margin:0;max-width:none;zoom:.84}}
.topbar{height:26px;background:var(--noir);color:#fff;font-size:10.5px;display:flex;align-items:center;justify-content:space-between;padding:0 24px}
.topbar .ctr{display:flex;align-items:center;gap:8px}.topbar .ctr::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--jaune)}
.nav{display:flex;align-items:center;gap:22px;padding:12px 24px 4px}
.nav img{height:24px}.crumbs{font-size:11.5px;color:var(--gris-texte)}.crumbs b{color:var(--noir)}
.intro{padding:6px 24px 12px}
.eyebrow{color:var(--bleu);font-weight:700;font-size:12px}
h1{font-size:26px;font-weight:800;letter-spacing:-.4px;margin:3px 0 5px}
.lead{font-size:12px;color:var(--gris-texte);max-width:1000px;line-height:1.45}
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
    srcs = " · ".join(f"<b>[{i}]</b> {lien(s)}" for i, s in enumerate(SOURCES, 1))
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{NOM} · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z</span><span>Cadrage stratégique · séance 02</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Notre proposition › <b>Objectifs et KPI</b></span></div>
<div class="intro"><div class="eyebrow">Tableau objectifs / KPI</div><h1>3 objectifs SMART, un KPI chacun.</h1>
<p class="lead">{e(INTRO)}</p></div>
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
    print("Excel :", excel().name)
    h = ICI / "objectifs-kpi.html"
    h.write_text(page(), encoding="utf-8")
    print("PDF :", pdf(h, ICI / f"{NOM}.pdf").name)
