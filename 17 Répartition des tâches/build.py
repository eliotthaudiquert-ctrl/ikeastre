"""Répartition des tâches du backlog (cours Cadrage stratégique & roadmap, 17/12/2026).

Les fonctionnalités, user stories, priorités et efforts sont lus dans « 16 Backlog/build.py » : la répartition suit le backlog s'il change.
Règle : un tiers du travail chacun, mesuré en points d'effort, et la même part de Must / Should / Could.
Usage : python build.py  →  « Répartition des tâches IKEA.xlsx » + repartition.html + « Répartition des tâches IKEA.pdf »
"""
import html
import importlib.util
from pathlib import Path

ICI = Path(__file__).resolve().parent
NOM = "Répartition des tâches IKEA"

_spec = importlib.util.spec_from_file_location("backlog", ICI.parent / "16 Backlog" / "build.py")
B = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(B)

POINTS = {"Faible": 1, "Moyen": 2, "Fort": 3}

EQUIPE = [
    ("Loris", "PO", "Pilote le backlog. Porte les risques « accès » et « reprise » de la note de cadrage (partie 07)."),
    ("Eliott", "Études et données", "Porte les risques « projection » et « données » de la note de cadrage (partie 07)."),
    ("Tobias", "Création et campagne", "Porte les risques « humour », « coworking », « boucle de viralité » et « événements » de la note de cadrage (partie 07)."),
]

QUI = {
    "F02": "Loris", "F03": "Loris", "F05": "Loris", "F06": "Loris", "F07": "Loris",
    "F01": "Eliott", "F04": "Eliott", "F12": "Eliott", "F14": "Eliott", "F15": "Eliott",
    "F08": "Tobias", "F09": "Tobias", "F10": "Tobias", "F11": "Tobias", "F13": "Tobias", "F16": "Tobias",
}

REGLE = ("Mesure du travail : points d'effort par user story (effort faible = 1, moyen = 2, fort = 3 ; convention d'équipe). "
         "Règle : un tiers des points chacun, et la même part de priorités (2 Must, 2 Should, 1 Could), pour que personne n'ait que les tâches "
         "faciles ou que les tâches secondaires. Attribution selon les rôles du tableau de pilotage IKÉASTRE et les responsables de risques de la note de cadrage.")

ROLE_RESP = ("Le responsable conçoit la fonctionnalité, rédige sa spécification détaillée et la présente aux séances 05 et 06. "
             "Les deux autres la relisent avant validation.")

COMPROMIS = ("Pour tomber pile sur un tiers, Eliott prend le repost (F14) et les faux produits (F15), plus proches du rôle de Tobias : "
             "les échanger casserait l'équilibre des points. F16, ajoutée le 18/12, revient à Tobias qui l'a proposée (+2 points).")


def pts(f):
    return POINTS[f["effort"]] * len(f["us"])


def membres():
    total = sum(pts(f) for f in B.F)
    out = []
    for nom, role, detail in EQUIPE:
        mes = [f for f in B.F if QUI[f["id"]] == nom]
        p = sum(pts(f) for f in mes)
        out.append(dict(nom=nom, role=role, detail=detail, f=mes, us=sum(len(f["us"]) for f in mes), pts=p,
                        part=round(100 * p / total, 1),
                        prios={k: sum(1 for f in mes if f["prio"] == k) for k in ("Must", "Should", "Could")}))
    return out, total


def excel():
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
    from openpyxl.utils import get_column_letter

    BLEU, JAUNE = "0058A3", "FFDA1A"
    COUL = {"Must": "FFDA1A", "Should": "D6E6F5", "Could": "EEEEEE"}
    base = Font(name="Noto Sans", size=10)
    gras = Font(name="Noto Sans", size=10, bold=True)
    wrap = Alignment(wrap_text=True, vertical="top")
    filet = Border(bottom=Side(style="thin", color="DFDFDF"))

    def entete(ws, r, cols):
        for i, (t, w) in enumerate(cols, 1):
            c = ws.cell(r, i, t)
            c.font = Font(name="Noto Sans", size=10, bold=True, color="FFFFFF")
            c.fill, c.alignment = PatternFill("solid", fgColor=BLEU), wrap
            ws.column_dimensions[get_column_letter(i)].width = w

    rep, total = membres()
    wb = Workbook()
    ws = wb.active
    ws.title = "Synthèse"
    ws["A1"] = "Répartition des tâches · IKÉASTRE"
    ws["A1"].font = Font(name="Noto Sans", size=14, bold=True)
    ws["A2"] = REGLE
    ws["A2"].font = Font(name="Noto Sans", size=10, color="484848")
    entete(ws, 4, [("Membre", 12), ("Rôle", 22), ("Fonctionnalités", 12), ("User stories", 12), ("Points", 9),
                   ("Part du travail", 12), ("Must", 8), ("Should", 8), ("Could", 8)])
    for i, m in enumerate(rep, 5):
        vals = [m["nom"], m["role"], len(m["f"]), m["us"], m["pts"], f'{m["part"]:.1f} %'.replace(".", ","),
                m["prios"]["Must"], m["prios"]["Should"], m["prios"]["Could"]]
        for j, v in enumerate(vals, 1):
            c = ws.cell(i, j, v)
            c.font, c.alignment, c.border = base, wrap, filet
        ws.cell(i, 1).font = gras
        ws.cell(i, 6).fill = PatternFill("solid", fgColor=JAUNE)
    r = 5 + len(rep)
    for j, v in [(1, "Total"), (3, len(B.F)), (4, sum(len(f["us"]) for f in B.F)), (5, total), (6, "100 %")]:
        ws.cell(r, j, v).font = gras
    ws.cell(r + 2, 1, ROLE_RESP).font = base
    ws.cell(r + 3, 1, COMPROMIS).font = base

    w = wb.create_sheet("Détail")
    entete(w, 1, [("Responsable", 12), ("ID", 7), ("Fonctionnalité", 40), ("Priorité", 10), ("Effort", 9),
                  ("User stories", 12), ("Points", 9), ("Besoin / objectif", 18)])
    r = 1
    for m in rep:
        for f in m["f"]:
            r += 1
            vals = [m["nom"], f["id"], f["nom"], f["prio"], f["effort"], len(f["us"]), pts(f), f["refs"]]
            for j, v in enumerate(vals, 1):
                c = w.cell(r, j, v)
                c.font, c.alignment, c.border = base, wrap, filet
            w.cell(r, 1).font = gras
            w.cell(r, 4).fill = PatternFill("solid", fgColor=COUL[f["prio"]])

    out = ICI / f"{NOM}.xlsx"
    wb.save(out)
    return out


CSS = B.CSS + """
body{font-size:9.4px}
@page{size:A4 portrait;margin:9mm 10mm 10mm}
.page{max-width:800px}
.barre{display:flex;height:26px;border-radius:5px;overflow:hidden;margin:4px 0 2px}
.barre div{display:flex;align-items:center;justify-content:center;font-weight:800;font-size:10px;color:#fff}
.barre .Loris{background:var(--bleu)}.barre .Eliott{background:#3a7dc2}.barre .Tobias{background:var(--jaune);color:var(--noir)}
.rep{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.membre{border:1px solid var(--filet);border-radius:5px;padding:8px 10px;break-inside:avoid}
.membre .tete{display:flex;justify-content:space-between;align-items:center;border-bottom:2px solid var(--bleu);padding-bottom:4px;margin-bottom:4px}
.membre .tete b{font-size:13px}.membre .pc{background:var(--jaune);font-weight:800;font-size:11px;padding:1px 7px;border-radius:3px}
.membre .role{font-weight:700;color:var(--bleu);font-size:9px}
.membre .detail{color:var(--doux);font-size:8.4px;margin:2px 0 5px}
.membre ul{list-style:none}
.membre li{padding:4px 0;border-bottom:1px dotted var(--filet);display:grid;grid-template-columns:28px 1fr auto;gap:4px;align-items:start}
.membre li i{color:var(--doux);font-style:normal;white-space:nowrap}
.membre li small{display:block;color:var(--doux);font-size:7.8px;margin-top:1px}
.membre .bilan{margin-top:5px;font-size:8.6px;background:var(--fond);padding:4px 6px;border-radius:4px}
td.c,th.c{text-align:center}
"""


def page():
    e = html.escape
    rep, total = membres()
    barre = "".join(f'<div class="{m["nom"]}" style="width:{100 * m["pts"] / total:.4f}%">{m["nom"]} · {m["pts"]} pts</div>' for m in rep)
    cartes = []
    for m in rep:
        lis = "".join(f'<li><b>{f["id"]}</b><span>{e(f["nom"])}<small>{len(f["us"])} user stor{"ies" if len(f["us"]) > 1 else "y"} · effort {f["effort"].lower()} · {e(f["refs"])}</small></span>'
                      f'<span><span class="p {f["prio"]}">{f["prio"]}</span> <i>{pts(f)} pt</i></span></li>' for f in m["f"])
        cartes.append(f'<div class="membre"><div class="tete"><b>{m["nom"]}</b><span class="pc">{str(m["part"]).replace(".", ",")} %</span></div>'
                      f'<p class="role">{e(m["role"])}</p><p class="detail">{e(m["detail"])}</p><ul>{lis}</ul>'
                      f'<p class="bilan"><b>{m["pts"]} points sur {total}</b> · {len(m["f"])} fonctionnalités · {m["us"]} user stories · '
                      f'{m["prios"]["Must"]} Must, {m["prios"]["Should"]} Should, {m["prios"]["Could"]} Could</p></div>')
    lignes = "".join(f'<tr><td><b>{m["nom"]}</b></td><td>{e(m["role"])}</td><td class="c">{len(m["f"])}</td><td class="c">{m["us"]}</td>'
                     f'<td class="c"><b>{m["pts"]}</b></td><td class="c"><b>{str(m["part"]).replace(".", ",")} %</b></td>'
                     f'<td class="c">{m["prios"]["Must"]}</td><td class="c">{m["prios"]["Should"]}</td><td class="c">{m["prios"]["Could"]}</td></tr>'
                     for m in rep)
    n_us = sum(len(f["us"]) for f in B.F)
    lignes += (f'<tr style="background:var(--jaune)"><td><b>Total</b></td><td></td><td class="c"><b>{len(B.F)}</b></td><td class="c"><b>{n_us}</b></td>'
               f'<td class="c"><b>{total}</b></td><td class="c"><b>100 %</b></td><td class="c">6</td><td class="c">6</td><td class="c">3</td></tr>')
    return f"""<!doctype html><html lang="fr"><head><meta charset="utf-8"><title>{NOM} · IKÉASTRE</title>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style></head><body><div class="page">
<div class="topbar"><span><b>Projet IKÉASTRE</b> · B3CPD</span><span class="ctr">IKEA × génération Z</span><span>Cadrage stratégique & roadmap · 17/12/2026</span></div>
<div class="nav"><img src="../assets/ikea-logo.png" alt="IKEA"><span class="crumbs">IKEA × Gen Z › Cadrage stratégique › <b>Répartition des tâches</b></span></div>
<div class="intro"><div class="eyebrow">Répartition des tâches du backlog</div>
<h1>Un tiers du travail chacun, à 2 points près.</h1>
<p class="lead">Les {len(B.F)} fonctionnalités du backlog fonctionnel (dossier 16) réparties entre les trois membres de l'équipe. {e(REGLE)}</p></div>
<section><h2><span class="n">1</span>Équilibre : {total} points d'effort, 3 parts proches</h2>
<div class="barre">{barre}</div>
<table><thead><tr><th>Membre</th><th>Rôle</th><th class="c">Fonctionnalités</th><th class="c">User stories</th><th class="c">Points</th><th class="c">Part</th><th class="c">Must</th><th class="c">Should</th><th class="c">Could</th></tr></thead>
<tbody>{lignes}</tbody></table>
<p style="margin-top:3px;color:var(--doux)">Tobias a une user story de plus (8 contre 7), mais d'effort plus faible : la mesure retenue est le point d'effort, pas le nombre de stories.</p></section>
<section><h2><span class="n">2</span>Qui fait quoi</h2><div class="rep">{''.join(cartes)}</div></section>
<section><h2><span class="n">3</span>Règles de travail</h2>
<ul style="padding-left:13px"><li>{e(ROLE_RESP)}</li><li>{e(COMPROMIS)}</li>
<li>Si le backlog change (fonctionnalité ajoutée, effort revu), on relance <b>build.py</b> : les points se recalculent et l'on rééquilibre pour revenir à un tiers chacun.</li></ul></section>
<div class="sign"><div><b>Équipe IKÉASTRE</b><br>Loris · Tobias · Eliott — B3 Chef de projet digital & IA, Ynov</div>
<div style="text-align:right">Version du 17/12/2026 · répartition proposée, à valider à trois<br>Concept académique indépendant, non affilié à IKEA. Usage de l'IA : calcul des points et mise en page faits avec Claude ; décisions par l'équipe.</div></div>
</div></body></html>"""


if __name__ == "__main__":
    try:
        print("Excel :", excel().name)
    except PermissionError:
        print("Excel ouvert ailleurs : fermez-le puis relancez build.py pour le mettre à jour")
    h = ICI / "repartition.html"
    h.write_text(page(), encoding="utf-8")
    print("PDF :", B.pdf(h, ICI / f"{NOM}.pdf").name)
