# celeb-db Open Statistical Datasets

Clean, machine-readable CSV aggregate datasets derived from [celeb-db.com](https://celeb-db.com/en/) — a multilingual biographical directory covering **50,911 notable people** (updated **2026-12-30**; all 27 live `.csv` endpoints on `celeb-db.com` send `Access-Control-Allow-Origin: *` for direct browser/Observable/Pyodide loading).

Live interactive hub: **[celeb-db.com/en/stats/](https://celeb-db.com/en/stats/)** · Japanese hub: **[celeb-db.com/jp/統計/](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/)** · Simplified Chinese (20,167 profiles): **[celeb-db.com/zh/统计/](https://celeb-db.com/zh/%E7%BB%9F%E8%AE%A1/)** · Editorial Features (1,000 JP / 1,000 EN / 862 ZH): **[EN Stories](https://celeb-db.com/en/story/)** · **[日本語読み物](https://celeb-db.com/jp/%E8%AA%AD%E3%81%BF%E7%89%A9/)** · **[人物故事](https://celeb-db.com/zh/%E6%95%85%E4%BA%8B/)** · **Kaggle Dataset Mirror**: **[kaggle.com/datasets/ryohase3/celeb-db-open-statistical-datasets](https://www.kaggle.com/datasets/ryohase3/celeb-db-open-statistical-datasets)** · **EDA Notebook**: **[2027 Open Statistics EDA (`ipynb`)](./examples/kaggle-eda/celeb-db-2027-open-statistics-eda.ipynb)** · **Walkthroughs (DEV.to)**: **[27-CSV Release](https://dev.to/ryohase/open-dataset-release-27-clean-csvs-from-50811-notable-people-heights-birthdays-366-death-days-5e9o)** · **[2027 Fire Goat & Kanreki Analysis](https://dev.to/ryohase/2027-year-of-the-fire-goat-kanreki-analyzing-50811-celebrities-birth-years-heights-and-major-1k1m)** · 2027 Hubs: **[Chinese Zodiac (2027 Goat)](https://celeb-db.com/en/chinese-zodiac/)** · **[2027 Age Milestones](https://celeb-db.com/en/age-milestones/)** · **[2027 Anniversaries](https://celeb-db.com/en/anniversaries/)** · **[Celebrity Match Finder](https://celeb-db.com/en/celebrity-match/)**

## Included Datasets (27 CSVs)

### English Directory Datasets (`data/en/`, 13 CSVs)

| File | Rows | Scope | Live Page |
| --- | ---: | --- | --- |
| `data/en/birthdays.csv` | 366 | Calendar-day birth distribution (50,317 profiles) | [Birthday Rankings](https://celeb-db.com/en/birthday/rankings/) |
| `data/en/deaths.csv` | 38 | Yearly celebrity deaths, 1989–2026 (5,210 profiles) | [Death Year Rankings](https://celeb-db.com/en/died/rankings/) |
| `data/en/death-days.csv` | 366 | Calendar-day death anniversaries (7,645 profiles) | [Death Anniversary Rankings](https://celeb-db.com/en/died-on/rankings/) |
| `data/en/heights.csv` | 9 | 10 cm height bands, mean & Japan share (20,589 profiles) | [Height Statistics](https://celeb-db.com/en/stats/heights/) |
| `data/en/awards.csv` | 20 | Major international & Japanese awards (3,137+ distinct recipients) | [Award Statistics](https://celeb-db.com/en/stats/awards/) |
| `data/en/countries.csv` | 152 | Recorded country/origin groups (49,567 profiles) | [Country Statistics](https://celeb-db.com/en/stats/countries/) |
| `data/en/occupations.csv` | 445 | Multi-label occupation groups (50,415+ profiles) | [Occupation Statistics](https://celeb-db.com/en/stats/occupations/) |
| `data/en/universities.csv` | 489 | Alumni directory counts (14,561 profiles) | [University Statistics](https://celeb-db.com/en/stats/universities/) |
| `data/en/born-decades.csv` | 35 | Birth decade counts (50,735 profiles) | [Birth Decade Statistics](https://celeb-db.com/en/stats/born-decades/) |
| `data/en/zodiac.csv` | 12 | Western zodiac sign counts (50,317 profiles) | [Zodiac Statistics](https://celeb-db.com/en/stats/zodiac/) |
| `data/en/chinese-zodiac.csv` | 12 | Chinese zodiac / Eto counts & 2027 Fire Goat breakdown (50,719 profiles) | [Chinese Zodiac Directory](https://celeb-db.com/en/chinese-zodiac/) |
| `data/en/age-milestones.csv` | 8 | Living profiles turning 20, 30, 40, 50, 60 (Kanreki), 70, 80, 90 in 2027 | [2027 Age Milestones](https://celeb-db.com/en/age-milestones/) |
| `data/en/anniversaries.csv` | 7 | 2027 centennials, 50th birth & 1st/10th/20th/30th/50th death anniversaries | [2027 Anniversaries](https://celeb-db.com/en/anniversaries/) |

### Japanese Directory Datasets (`data/ja/`, 14 CSVs)

| File | Rows | Scope | Live Page |
| --- | ---: | --- | --- |
| `data/ja/birthdays.csv` | 366 | 全366日の誕生日ランキング（50,268名） | [誕生日統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E8%AA%95%E7%94%9F%E6%97%A5/) |
| `data/ja/deaths.csv` | 38 | 1989〜2026年の没年別統計（5,210名） | [没年統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E6%B2%A1%E5%B9%B4/) |
| `data/ja/death-days.csv` | 366 | 全366日の命日ランキング（7,645名） | [命日統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%91%BD%E6%97%A5/) |
| `data/ja/heights.csv` | 9 | 10cm階級別の身長分布（20,574名） | [身長統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E8%BA%AB%E9%95%B7/) |
| `data/ja/awards.csv` | 20 | 主要20賞の受賞・受章者数（3,137名） | [受賞統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%8F%97%E8%B3%9E/) |
| `data/ja/prefectures.csv` | 30 | 日本出身有名人の都道府県別上位30（基準日スナップショット） | [出身地統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%87%BA%E8%BA%AB%E5%9C%B0/) |
| `data/ja/universities.csv` | 30 | 出身大学ランキング上位30（基準日スナップショット） | [出身大学統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%87%BA%E8%BA%AB%E5%A4%A7%E5%AD%A6/) |
| `data/ja/occupations.csv` | 30 | 職業別ランキング上位30（基準日スナップショット） | [職業統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E8%81%B7%E6%A5%AD/) |
| `data/ja/eto.csv` | 12 | 干支別分布（基準日スナップショット） | [干支統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%B9%B2%E6%94%AF/) |
| `data/ja/zodiac.csv` | 12 | 星座別分布（基準日スナップショット） | [星座統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E6%98%9F%E5%BA%A7/) |
| `data/ja/born-decades.csv` | 14 | 生まれ年代別分布 1880〜2010年代（基準日スナップショット） | [生まれ年代統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E7%94%9F%E3%81%BE%E3%82%8C%E5%B9%B4%E4%BB%A3/) |
| `data/ja/eras.csv` | 142 | 明治〜平成の和暦・西暦・2027年満年齢・干支・収録人数対照表 | [元号別早見表](https://celeb-db.com/jp/%E5%85%83%E5%8F%B7/) |
| `data/ja/age-milestones.csv` | 10 | 2027年に20歳〜90歳・還暦・古希・喜寿・米寿を迎える存命有名人集計 | [2027年年齢・祝い年](https://celeb-db.com/jp/%E5%B9%B4%E9%BD%A2/) |
| `data/ja/anniversaries.csv` | 8 | 2027年の新成人・生誕50/100年・没後1/10/20/30/50年集計 | [2027年周年・新成人](https://celeb-db.com/jp/%E5%91%A8%E5%B9%B4/) |

Related 2027 reference hubs: [Japanese Era Birth-Year & 2027 Age Tables (Meiji–Heisei)](https://celeb-db.com/jp/%E5%85%83%E5%8F%B7/) · [2027 Age Milestones (JP)](https://celeb-db.com/jp/%E5%B9%B4%E9%BD%A2/) · [2027 Age Milestones (EN)](https://celeb-db.com/en/age-milestones/). Full Japanese documentation: [`README.ja.md`](./README.ja.md).

## Key Verified Findings (Snapshot: 2026-12-30)

- **Heights (`20,589` EN / `20,574` JP with recorded height, 100–240 cm)**: Overall mean is **177.6 cm** (median **178 cm**); Japan-origin mean is **171.2 cm** (median **172 cm** in JP). The largest height band is **180–189 cm** (31.7%), driven partly by athlete coverage.
- **Major Awards (`3,137+` distinct profiles across 20 curated awards)**: Top awards in the directory are **Emmy Award** (507), **Golden Globe Award** (370), **Medal with Purple Ribbon / 紫綬褒章** (364), **Japan Academy Film Prize** (329), and **Grammy Award** (260).
- **366 Death Anniversaries & Yearly Deaths (`7,645` with death date; `5,210` in 1989–2026)**: Most common death dates are **January 20** and **December 12** (**33** profiles each); least common is **February 29** (**2**). Recorded **2026** deaths total **506** (279 from Japan, median age **80**).
- **Birthdays & Zodiac (`50,317` EN / `50,268` JP)**: Most common birth date is **January 1** (**176+**; calendar-day reporting bias applies), followed by **August 8** and **January 20**. Least common is **February 29** (**39**). Zodiac signs distribute nearly uniformly (**Virgo** high vs **Sagittarius** low).
- **Geography, Universities & Occupations**: Top countries are **United States** (15,845) and **Japan** (13,365+). Top alumni institutions are **University of Tokyo** (475), **Waseda University** (440+), **Keio University** (319+), **Nihon University** (295+), and **Harvard University** (288+). Actors appear on 14,267 profiles (multi-label).

## Methodology & Sampling Bias Caveats

All tables reflect the **celeb-db.com directory sample**, NOT the general human population:

- Height coverage is skewed toward athletes and models whose official heights are published.
- Calendar-day concentrations (e.g., January 1 birthdays) partly reflect administrative placeholder dates in public biographical sources.
- Japanese vs. non-Japanese coverage reflects editorial sourcing (Japan + international Wikidata/Wikipedia records).
- Small differences between EN and JP counts (e.g., 20,502 vs. 20,459 heights) reflect minor differences in noindex/redirect eligibility between the two language editions.

## Quickstart

```bash
python3 examples/quick_analysis.py
```

Or load any CSV directly via Python:

```python
import pandas as pd

df = pd.read_csv(
    "https://raw.githubusercontent.com/xxgoldxxgold/celebdb-open-datasets/main/data/en/awards.csv"
)
print(df.head())
```

Also published as structured Data Package metadata in [`datapackage.json`](./datapackage.json).

## License & Attribution

Published under **CC BY-SA 4.0** (matching the upstream CC BY-SA 4.0 source terms documented on [celeb-db.com/en/about/](https://celeb-db.com/en/about/)). Please attribute **celeb-db.com** with a link to the corresponding live dataset page when citing or redistributing.
