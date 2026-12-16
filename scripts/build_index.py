"""Écrit docs/index.html : la page d'accueil du site du cours (GitHub Pages).

Liste chaque séance, avec un lien vers chaque jeu de diapositives présent dans docs/, vers
le chapitre du livre correspondant et vers la fiche aide-mémoire Python (PDF).
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

SEANCES = [
    ("01", "Introduction à la stratégie", "Quelles questions un·e stratège se pose-t-il ? Cinq forces, PESTEL", "Russell Fralich"),
    ("02", "Installer la plateforme", "Tesla est-elle plus rentable que Ford — et depuis quand ?", "TW"),
    ("03", "Le DataFrame et l'importation des données", "Quelles entreprises créent le plus de valeur — et d’où viennent les chiffres ?", "TW"),
    ("04", "Manipuler et représenter les données", "Que dit la Bourse d’une acquisition, une fois le marché retiré ?", "TW"),
    ("05", "Statistiques et régression", "Une entreprise est-elle plus rentable quand elle investit davantage en R-D ?", "TW"),
    ("06", "Web scraping et analyse de textes par LLM", "Quand une entreprise parle d’environnement, affirme-t-elle quelque chose ?", "TW"),
    ("07", "Coaching : la proposition", "Votre question tient-elle debout, et votre plan est-il réalisable ?", "RF, MAB, TW"),
    ("08", "Fusions-acquisitions : acheter chez soi ou à l'étranger ?", "Quelle prime faut-il s'attendre à payer, et comment les actionnaires risquent-ils de réagir ?", "Marie-Ann Betschinger"),
    ("09", "Les alliances", "Qui s'allie avec qui, pour faire quoi et sous quelle forme — participation au capital ou simple contrat ?", "Marie-Ann Betschinger"),
    ("10", "Groupes stratégiques", "Qui sont mes véritables concurrents ?", "Russell Fralich"),
    ("11", "Rémunération des dirigeants", "La rémunération des dirigeants influence-t-elle les choix stratégiques et la performance ?", "Russell Fralich"),
    ("12", "Coaching : le travail individuel", "Vos résultats disent-ils ce que vous croyez ?", "RF, MAB, TW"),
    ("13", "Présentez votre travail en 200 secondes", "Votre question, votre résultat et ses limites, sans diapositives", "RF, MAB, TW"),
]
KINDS = [("pre-seance", "Pré-séance"), ("fondations", "Fondations Python"), ("cours", "Cours"), ("pratique", "Pratique")]


def row(n: str, titre: str, question: str, qui: str) -> str:
    links = [f'<a href="seance-{n}-{k}.html">{label}</a>'
             for k, label in KINDS if (DOCS / f"seance-{n}-{k}.html").exists()]
    if n == "02" and (DOCS / "livre" / "avant-de-commencer.html").exists():
        links.append('<a href="livre/avant-de-commencer.html">Chapitre « Avant de commencer »</a>')
    if (DOCS / "livre" / f"seance-{n}.html").exists():
        links.append(f'<a href="livre/seance-{n}.html">Chapitre</a>')
    if (DOCS / f"aide-memoire-{n}.pdf").exists():
        links.append(f'<a href="aide-memoire-{n}.pdf">Aide-mémoire</a>')
    cell = " · ".join(links) if links else '<span class="muted">en classe</span>'
    return (f"<tr><td class='n'>{n}</td><td><strong>{html.escape(titre)}</strong>"
            f"<div class='q'>{html.escape(question)}</div></td>"
            f"<td class='who'>{html.escape(qui)}</td><td class='links'>{cell}</td></tr>")


PAGE = """<!doctype html>
<html lang="fr"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>MNGT 60439 · Données et stratégie</title>
<style>
:root {{ --paper:#F7F4ED; --ink:#222; --muted:#6B6B67; --red:#E3120B; --blue:#356B8C; --grid:#D8D3C8; }}
* {{ box-sizing:border-box; }}
body {{ margin:0; background:var(--paper); color:var(--ink);
       font:17px/1.5 'Helvetica Neue', Inter, system-ui, sans-serif; }}
main {{ max-width:1040px; margin:0 auto; padding:48px 16px 64px; }}
h1 {{ font-size:2rem; margin:0 0 .2em; letter-spacing:-.02em; }}
h1::before {{ content:""; display:block; width:3.2rem; height:.32rem; background:var(--red); margin-bottom:.6rem; }}
.sub {{ color:var(--muted); margin:0 0 1.6em; }}
.book {{ display:inline-block; margin:0 0 2em; padding:.6em 1em; border:1px solid var(--grid);
        background:#fff; text-decoration:none; color:var(--ink); }}
.book strong {{ color:var(--blue); }}
table {{ width:100%; border-collapse:collapse; }}
th {{ text-align:left; font-size:.8rem; text-transform:uppercase; letter-spacing:.06em; color:var(--muted);
      border-bottom:2px solid var(--ink); padding:.4em .5em; }}
td {{ border-bottom:1px solid var(--grid); padding:.7em .5em; vertical-align:top; }}
td.n {{ font-weight:700; color:var(--red); width:2.5em; }}
.q {{ color:var(--muted); font-size:.92rem; }}
td.who {{ white-space:nowrap; font-size:.9rem; }}
td.links a {{ color:var(--blue); white-space:nowrap; }}
.muted {{ color:var(--muted); font-size:.9rem; }}
@media (max-width:640px) {{ td.who {{ display:none; }} th.who {{ display:none; }} }}
</style></head>
<body><main>
<h1>Données et stratégie : enjeux locaux et mondiaux</h1>
<p class="sub">MNGT 60439 · HEC Montréal · Russell Fralich, Marie-Ann Betschinger et Thierry Warin, PhD</p>
<a class="book" href="livre/index.html">📖 <strong>Le livre du cours</strong> — <em>Données et stratégie avec Python</em></a>
<table>
<thead><tr><th>#</th><th>Séance</th><th class="who">Qui</th><th>Supports</th></tr></thead>
<tbody>
{rows}
</tbody></table>
</main></body></html>
"""

if __name__ == "__main__":
    DOCS.mkdir(exist_ok=True)
    (DOCS / ".nojekyll").touch()
    (DOCS / "index.html").write_text(PAGE.format(rows="\n".join(row(*s) for s in SEANCES)),
                                     encoding="utf-8")
