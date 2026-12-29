"""Cell definitions for the reproducible celeb-db 2027 Open Statistics EDA notebook."""

from __future__ import annotations


def md_cell(text: str) -> dict:
    return {"cell_type": "markdown", "metadata": {}, "source": text.splitlines(keepends=True)}


def code_cell(code: str) -> dict:
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": code.splitlines(keepends=True),
    }


def build_notebook() -> dict:
    cells = [
        md_cell(
            "# 50,811 Celebrities Open Statistics (2027 Edition): Reproducible EDA\n\n"
            "This notebook explores **27 clean CC BY-SA 4.0 CSV datasets** compiled from "
            "**[celeb-db.com](https://celeb-db.com/en/stats/)** (covering **50,811 notable people** across "
            "English, Japanese, and 20,000 Simplified Chinese profiles).\n\n"
            "### Live Interactive Resources\n"
            "- **Open Statistics Hub (EN)**: https://celeb-db.com/en/stats/ · **[日本語統計ハブ](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/)**\n"
            "- **2027 Year of the Fire Goat Directory**: https://celeb-db.com/en/chinese-zodiac/goat/\n"
            "- **2027 Living Age Milestones (Turning 20–90 & Kanreki)**: https://celeb-db.com/en/age-milestones/\n"
            "- **Interactive Birthday / Birth-Year / Height Matcher**: https://celeb-db.com/en/celebrity-match/\n"
            "- **GitHub Repository (`datapackage.json` + `CITATION.cff`)**: https://github.com/xxgoldxxgold/celebdb-open-datasets\n\n"
            "> **Sampling-Bias Note**: Every chart below reflects the **celeb-db.com biographical directory sample** "
            "(derived from Wikidata and Wikipedia under CC BY-SA 4.0), **not** the general human population."
        ),
        code_cell(
            "from pathlib import Path\n"
            "import numpy as np\n"
            "import pandas as pd\n"
            "import matplotlib.pyplot as plt\n\n"
            "plt.rcParams.update({'figure.figsize': (11, 5), 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.alpha': 0.25})\n"
            "CANDIDATES = [Path('/kaggle/input/celeb-db-open-statistical-datasets'), Path('/mnt/hdd/claude_work/kaggle-stage'), Path('../../data/en')]\n"
            "DATA_DIR = next(p for p in CANDIDATES if p.exists())\n"
            "def load_en(name: str) -> pd.DataFrame:\n"
            "    flat = DATA_DIR / f'en_{name}.csv'\n"
            "    return pd.read_csv(flat if flat.exists() else DATA_DIR / f'{name}.csv')\n\n"
            "print(f'Loaded DATA_DIR={DATA_DIR} ({len(list(DATA_DIR.glob(\"*.csv\")))} CSV files available)')\n"
        ),
        md_cell(
            "## 1. 2027 Year of the Fire Goat — 12-Year Chinese Zodiac Distribution\n\n"
            "Across **50,619** English profiles with recorded birth years, Dragon leads slightly (#1), while "
            "**2027's sign (Goat / Sheep, 未年)** accounts for **4,231** profiles including **1,099** from Japan "
            "([live directory](https://celeb-db.com/en/chinese-zodiac/goat/))."
        ),
        code_cell(
            "cz = load_en('chinese-zodiac').sort_values('Profiles', ascending=True)\n"
            "colors = ['#d97706' if s == 'Goat' else '#2563eb' if s == 'Dragon' else '#64748b' for s in cz['Chinese Zodiac']]\n"
            "fig, ax = plt.subplots(figsize=(10, 5.5))\n"
            "bars = ax.barh(cz['Chinese Zodiac'], cz['Profiles'], color=colors)\n"
            "ax.set_title('Notable People by Chinese Zodiac Sign (50,619 Profiles — Highlighting 2027 Goat & #1 Dragon)')\n"
            "ax.set_xlabel('Profiles in celeb-db.com (EN)')\n"
            "ax.set_xlim(0, cz['Profiles'].max() * 1.16)\n"
            "for bar, (_, row) in zip(bars, cz.iterrows()):\n"
            "    ax.text(bar.get_width() + 45, bar.get_y() + bar.get_height()/2, f\"{int(row['Profiles']):,} ({row['Share %']:.2f}%)\", va='center', fontsize=9)\n"
            "plt.tight_layout(); plt.show()\n"
            "cz[['Chinese Zodiac', 'Japanese Eto', 'Profiles', 'Japan-Origin Profiles', 'Share %']].sort_values('Profiles', ascending=False).head(5)\n"
        ),
        md_cell(
            "## 2. Who Turns 20, 30, 40, 50, and 60 (*Kanreki*) in 2027?\n\n"
            "Tracking **living** profiles hitting round age milestones in **2027** ([live hub](https://celeb-db.com/en/age-milestones/)) "
            "reveals a clear cohort peak at age 40 (`1987`) and age 30 (`1997`), alongside **694** living profiles turning 60 (*Kanreki*, `1967`)."
        ),
        code_cell(
            "miles = load_en('age-milestones')\n"
            "non_jp = miles['Living Profiles'] - miles['Japan-Origin Profiles']\n"
            "labels = [f\"Age {int(r['Age'])} ({int(r['Birth Year'])})\" for _, r in miles.iterrows()]\n"
            "fig, ax = plt.subplots(figsize=(10, 4.8))\n"
            "ax.bar(labels, miles['Japan-Origin Profiles'], label='Japan-Origin', color='#dc2626')\n"
            "ax.bar(labels, non_jp, bottom=miles['Japan-Origin Profiles'], label='Other Origins', color='#3b82f6')\n"
            "for i, total in enumerate(miles['Living Profiles']):\n"
            "    ax.text(i, total + 15, f'{int(total):,}', ha='center', fontsize=9, fontweight='bold')\n"
            "ax.set_title('2027 Living Age Milestones (Age 20–90, Split by Japan vs. International Origin)')\n"
            "ax.set_ylabel('Living Profiles'); ax.legend(); plt.xticks(rotation=25, ha='right'); plt.tight_layout(); plt.show()\n"
            "miles[['Age', 'Birth Year', 'Living Profiles', 'Japan-Origin Profiles']]\n"
        ),
        md_cell(
            "## 3. Height Distribution & Athlete Sampling Bias (`20,502+` Profiles)\n\n"
            "Recorded heights skew taller than general demographics because athletes and models publish heights far more frequently. "
            "Comparing total count against **Japan-origin share** across each 10 cm band exposes this bias clearly "
            "([live height statistics](https://celeb-db.com/en/stats/heights/))."
        ),
        code_cell(
            "h = load_en('heights')\n"
            "h['Japan Share %'] = (h['From Japan'] / h['People'] * 100).round(1)\n"
            "fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(13, 4.8))\n"
            "ax1.bar(h['Band'], h['People'], color='#0f766e')\n"
            "ax1.set_title('Profiles by 10 cm Height Band (Peak: 180–189 cm)'); ax1.set_ylabel('Profiles'); ax1.tick_params(axis='x', rotation=35)\n"
            "for i, v in enumerate(h['People']): ax1.text(i, v + 120, f'{int(v):,}', ha='center', fontsize=8)\n"
            "ax2.plot(h['Band'], h['Japan Share %'], marker='o', linewidth=2.5, color='#dc2626')\n"
            "ax2.fill_between(range(len(h)), h['Japan Share %'], alpha=0.12, color='#dc2626')\n"
            "ax2.set_title('Japan-Origin Share (%) Drops Steeply Above 179 cm'); ax2.set_ylabel('Japan-Origin Share (%)'); ax2.set_ylim(0, 100); ax2.tick_params(axis='x', rotation=35)\n"
            "for i, v in enumerate(h['Japan Share %']): ax2.text(i, v + 3, f'{v:.1f}%', ha='center', fontsize=8)\n"
            "plt.tight_layout(); plt.show()\n"
            "h[['Band', 'People', 'From Japan', 'Share %', 'Mean cm', 'Japan Share %']]\n"
        ),
        md_cell(
            "## 4. Top 20 Curated International & Japanese Awards (`3,137` Distinct Recipients)\n\n"
            "Bilingual coverage at [celeb-db.com/en/stats/awards/](https://celeb-db.com/en/stats/awards/) captures "
            "both international awards (Emmy, Golden Globe, Grammy, Nobel, Oscar) and Japanese honors (Purple Ribbon, Japan Academy Film Prize)."
        ),
        code_cell(
            "aw = load_en('awards').head(15).iloc[::-1]\n"
            "fig, ax = plt.subplots(figsize=(10.5, 6))\n"
            "ax.barh(aw['Award'], aw['From Japan'], label='From Japan', color='#dc2626')\n"
            "ax.barh(aw['Award'], aw['People'] - aw['From Japan'], left=aw['From Japan'], label='International', color='#1d4ed8')\n"
            "ax.set_title('Top 15 Major Awards in celeb-db.com (Japan vs. International Recipients)')\n"
            "ax.set_xlabel('Recorded Recipients'); ax.legend(loc='lower right')\n"
            "for i, (_, r) in enumerate(aw.iterrows()): ax.text(r['People'] + 6, i, f\"{int(r['People']):,}\", va='center', fontsize=8.5)\n"
            "plt.tight_layout(); plt.show()\n"
        ),
        md_cell(
            "## 5. 366-Day Birthday & Death-Anniversary Calendar Heatmaps\n\n"
            "Plotting all **366 calendar days** ([Birthdays](https://celeb-db.com/en/birthday/rankings/) and "
            "[Death Anniversaries](https://celeb-db.com/en/died-on/rankings/)) highlights the **January 1 birthday spike (`176`)** "
            "and **February 29 leap-day trough (`39` births, `2` deaths)**."
        ),
        code_cell(
            "bd, dd = load_en('birthdays'), load_en('death-days')\n"
            "def calendar_grid(df: pd.DataFrame) -> np.ndarray:\n"
            "    g = np.full((12, 31), np.nan)\n"
            "    for _, r in df.iterrows(): g[int(r['Month']) - 1, int(r['Day']) - 1] = float(r['People'])\n"
            "    return g\n"
            "months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']\n"
            "fig, axes = plt.subplots(2, 1, figsize=(13, 7.5))\n"
            "for ax, df, title, cmap in [\n"
            "    (axes[0], bd, '366-Day Celebrity Birthdays Heatmap (50,217 Profiles — Peak: Jan 1 = 176, Min: Feb 29 = 39)', 'YlGnBu'),\n"
            "    (axes[1], dd, '366-Day Celebrity Death Anniversaries Heatmap (7,634 Profiles — Peaks: Jan 20 & Dec 12 = 33)', 'OrRd'),\n"
            "]:\n"
            "    im = ax.imshow(calendar_grid(df), aspect='auto', cmap=cmap)\n"
            "    ax.set_yticks(range(12)); ax.set_yticklabels(months); ax.set_xticks(range(0, 31, 2)); ax.set_xticklabels(range(1, 32, 2))\n"
            "    ax.set_title(title); ax.grid(False); fig.colorbar(im, ax=ax, pad=0.01)\n"
            "plt.tight_layout(); plt.show()\n"
            "print('Top 5 Birthdays:'); print(bd.head(5)[['Rank', 'Month', 'Day', 'People', 'From Japan']].to_string(index=False))\n"
            "print('\\nTop 5 Death Anniversaries:'); print(dd.head(5)[['Rank', 'Month', 'Day', 'People', 'From Japan']].to_string(index=False))\n"
        ),
        md_cell(
            "## 6. Top Countries, Universities & Yearly Deaths (1989–2026)\n\n"
            "Summary tables across [Countries](https://celeb-db.com/en/stats/countries/), "
            "[Universities](https://celeb-db.com/en/stats/universities/), and [Yearly Deaths](https://celeb-db.com/en/died/rankings/)."
        ),
        code_cell(
            "for label, fname, n in [('Top 8 Countries', 'countries', 8), ('Top 8 Universities', 'universities', 8), ('Recent 6 Years of Recorded Deaths', 'deaths', 6)]:\n"
            "    print(f'=== {label} ===')\n"
            "    print(load_en(fname).head(n).iloc[:, :-1].to_string(index=False))\n"
            "    print()\n"
        ),
        md_cell(
            "---\n**Attribution & License**: All 27 CSVs are released under **CC BY-SA 4.0** by **[celeb-db.com](https://celeb-db.com/en/stats/)**. "
            "Try matching your own birthday, birth year, or height locally at **[celeb-db.com/en/celebrity-match/](https://celeb-db.com/en/celebrity-match/)**."
        ),
    ]
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "version": "3.10.0"},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }
