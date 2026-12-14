"""Parties prenantes du projet IKÉASTRE.

Données : parties_prenantes.json (seule source à modifier).
Usage : python build.py  →  « Parties prenantes IKEA.xlsx » + parties-prenantes.html + « Parties prenantes IKEA.pdf »
"""
import html
import json
import subprocess
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Parties prenantes IKEA"
D = json.loads((ICI / "parties_prenantes.json").read_text(encoding="utf-8"))

# Numéro de chaque source, dans l'ordre de première citation
ORDRE = []
for a in D["acteurs"]:
    for s in a["sources"]:
        if s not in ORDRE:
            ORDRE.append(s)
NUM = {s: i + 1 for i, s in enumerate(ORDRE)}


def refs(a):
    return ", ".join(f"[{NUM[s]}]" for s in a["sources"]) or "—"


# ---------- Excel ----------
def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    BLEU, JAUNE, GRIS = "0058A3", "FFDB00", "F5F5F5"
    base = Font(name="Noto Sans", size=10)
    tete = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
    wrap = Alignment(wrap_text=True, vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))
    niveau = {"Forte": BLEU, "Fort": BLEU, "Moyenne": JAUNE, "Moyen": JAUNE, "Faible": GRIS}

    wb = Workbook()
    ws = wb.active
    ws.title = "Parties prenantes"
    ws["A1"] = f"{D['titre']} · IKÉASTRE"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    ws["A2"] = D["sous_titre"]
    ws["A2"].font = Font(name="Noto Sans", size=10, color="484848")
    ws["A3"] = D["note_niveaux"] + f" Mis à jour le {D['date']}."
    ws["A3"].font = Font(name="Noto Sans", size=9, italic=True, color="767676")

    cols = [("Catégorie", 14), ("Acteur", 28), ("Attentes / enjeux", 60), ("Influence", 11),
            ("Intérêt", 11), ("Implication à prévoir", 55), ("Sources", 10)]
    r0 = 5
    for i, (t, w) in enumerate(cols, 1):
        c = ws.cell(r0, i, t)
        c.font, c.fill, c.alignment = tete, PatternFill("solid", fgColor=BLEU), wrap
        ws.column_dimensions[get_column_letter(i)].width = w

    for r, a in enumerate(D["acteurs"], r0 + 1):
        vals = [a["categorie"], a["acteur"], a["attentes"], a["influence"], a["interet"], a["implication"], refs(a)]
        for i, v in enumerate(vals, 1):
            c = ws.cell(r, i, v)
            c.font, c.alignment, c.border = base, wrap, filet
        ws.cell(r, 2).font = Font(name="Noto Sans", size=10, bold=True)
        for i in (4, 5):
            c = ws.cell(r, i)
            fond = niveau[c.value]
            c.fill = PatternFill("solid", fgColor=fond)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF" if fond == BLEU else "111111")
    ws.freeze_panes = ws.cell(r0 + 1, 3)
    ws.auto_filter.ref = f"A{r0}:G{r0 + len(D['acteurs'])}"

    w2 = wb.create_sheet("Sources")
    w2["A1"] = "Sources"
    w2["A1"].font = Font(name="Noto Sans", size=13, bold=True)
    w2.column_dimensions["A"].width = 6
    w2.column_dimensions["B"].width = 130
    for i, s in enumerate(ORDRE, 1):
        w2.cell(2 + i, 1, f"[{i}]").font = Font(name="Noto Sans", size=10, bold=True)
        w2.cell(2 + i, 2, D["sources"][s]).font = base

    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


# ---------- HTML + PDF (DA de groupe) ----------
CSS = """
:root{--noir:#111;--gris-texte:#484848;--gris-doux:#767676;--filet:#dfdfdf;--fond:#f5f5f5;--bleu:#0058a3;--jaune:#ffdb00}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Noto Sans',Arial,sans-serif;color:var(--noir);background:#e9e9e9;-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:A4 landscape;margin:12mm 12mm 14mm}
.page{background:#fff;max-width:1180px;margin:24px auto;padding:0 0 28px}
@media print{body{background:#fff}.page{margin:0;max-width:none}}
.topbar{height:28px;background:var(--noir);color:#fff;font-size:11px;display:flex;align-items:center;justify-content:space-between;padding:0 28px}
.topbar .ctr{display:flex;align-items:center;gap:8px}.topbar .ctr::before{content:"";width:7px;height:7px;border-radius:50%;background:var(--jaune)}
.nav{display:flex;align-items:center;gap:24px;padding:16px 28px 6px}
.nav img{height:26px}.crumbs{font-size:12px;color:var(--gris-texte)}.crumbs b{color:var(--noir)}
.intro{padding:8px 28px 14px}
.eyebrow{color:var(--bleu);font-weight:700;font-size:13px}
h1{font-size:30px;font-weight:800;letter-spacing:-.5px;margin:4px 0 6px}
.lead{font-size:13.5px;color:var(--gris-texte);max-width:900px;line-height:1.45}
.note{font-size:11px;color:var(--gris-doux);margin-top:8px;max-width:900px;line-height:1.4}
.legende{display:flex;gap:16px;margin-top:10px;font-size:11px;color:var(--gris-texte);align-items:center}
table{width:calc(100% - 56px);margin:0 28px;border-collapse:collapse;font-size:11px;line-height:1.4}
thead{display:table-header-group}
th{background:var(--bleu);color:#fff;text-align:left;font-weight:700;padding:7px 8px;font-size:11px}
td{padding:7px 8px;border-bottom:1px solid var(--filet);vertical-align:top}
tr{break-inside:avoid;page-break-inside:avoid}
tbody.groupe{break-inside:avoid;page-break-inside:avoid}
tr.cat td{background:var(--fond);font-weight:700;font-size:11.5px;padding:6px 8px;border-bottom:none}
td.acteur{font-weight:700;width:15%}td.att{width:31%}td.imp{width:31%}td.niv{width:8%;white-space:nowrap}td.src{width:7%;color:var(--gris-doux);white-space:nowrap}
.tag{display:inline-block;font-weight:700;font-size:10.5px;padding:2px 7px;border-radius:3px}
.t-fort{background:var(--bleu);color:#fff}.t-moyen{background:var(--jaune);color:var(--noir)}.t-faible{background:#e5e5e5;color:var(--gris-texte)}
.sources{margin:18px 28px 0;font-size:10px;color:var(--gris-texte);line-height:1.5;break-inside:avoid}
.sources h2{font-size:12px;color:var(--noir);margin-bottom:4px}
.sources a{color:var(--bleu);text-decoration:none;word-break:break-all}
.foot{margin:16px 28px 0;font-size:10px;color:var(--gris-doux);border-top:1px solid var(--filet);padding-top:8px}
"""


def tag(v):
    cls = {"Forte": "fort", "Fort": "fort", "Moyenne": "moyen", "Moyen": "moyen", "Faible": "faible"}[v]
    return f'<span class="tag t-{cls}">{v}</span>'


def lien(texte):
    e = html.escape(texte)
    if " — http" in texte:
        avant, url = texte.split(" — ", 1)
        return f'{html.escape(avant)} — <a href="{html.escape(url)}">{html.escape(url)}</a>'
    return e


def page():
    e = html.escape
    lignes, cat = [], None
    for a in D["acteurs"]:
        if a["categorie"] != cat:
            cat = a["categorie"]
            if lignes:
                lignes.append('</tbody>')
            lignes.append(f'<tbody class="groupe"><tr class="cat"><td colspan="6">{e(cat)}</td></tr>')
        lignes.append(
            f'<tr><td class="acteur">{e(a["acteur"])}</td><td class="att">{e(a["attentes"])}</td>'
            f'<td class="niv">{tag(a["influence"])}</td><td class="niv">{tag(a["interet"])}</td>'
            f'<td class="imp">{e(a["implication"])}</td><td class="src">{refs(a)}</td></tr>')
    srcs = "".join(f"<div>[{i}] {lien(D['sources'][s])}</div>" for i, s in enumerate(ORDRE, 1))
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{NOM} · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z</span><span>Parties prenantes</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Notre proposition › <b>Parties prenantes</b></span></div>
<div class="intro"><div class="eyebrow">Qui est concerné, et comment l'impliquer</div>
<h1>{e(D['titre'])}</h1><p class="lead">{e(D['sous_titre'])}</p>
<p class="note">{e(D['note_niveaux'])} Mis à jour le {e(D['date'])}.</p>
<div class="legende">Niveaux : {tag('Fort')} {tag('Moyen')} {tag('Faible')}</div></div>
<table><thead><tr><th>Acteur</th><th>Attentes / enjeux</th><th>Influence</th><th>Intérêt</th><th>Implication à prévoir</th><th>Sources</th></tr></thead>
{''.join(lignes)}</tbody></table>
<div class="sources"><h2>Sources</h2>{srcs}</div>
<div class="foot">Concept académique indépendant, non affilié à IKEA. Préparé avec l'aide de l'IA, relu par l'équipe.</div>
</div></body></html>"""


def pdf(src, out):
    chrome = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
    subprocess.run([chrome, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=8000",
                    f"--print-to-pdf={out}", src.as_uri()], check=True, capture_output=True)
    return out


if __name__ == "__main__":
    print("Excel :", excel().name)
    h = ICI / "parties-prenantes.html"
    h.write_text(page(), encoding="utf-8")
    print("HTML :", h.name)
    print("PDF :", pdf(h, ICI / f"{NOM}.pdf").name)
