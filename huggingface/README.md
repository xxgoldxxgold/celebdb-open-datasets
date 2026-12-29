---
license: cc-by-sa-4.0
language:
- en
- ja
pretty_name: celeb-db.com Open Statistical Datasets (27 CSVs)
size_categories:
- 1K<n<10K
task_categories:
- tabular-classification
- other
tags:
- open-data
- biography
- statistics
- demographics
- csv
- japan
- wikidata
configs:
- config_name: en_birthdays
  data_files:
  - split: train
    path: data/en/birthdays.csv
- config_name: en_deaths
  data_files:
  - split: train
    path: data/en/deaths.csv
- config_name: en_death_days
  data_files:
  - split: train
    path: data/en/death-days.csv
- config_name: en_heights
  data_files:
  - split: train
    path: data/en/heights.csv
- config_name: en_awards
  data_files:
  - split: train
    path: data/en/awards.csv
- config_name: en_countries
  data_files:
  - split: train
    path: data/en/countries.csv
- config_name: en_occupations
  data_files:
  - split: train
    path: data/en/occupations.csv
- config_name: en_universities
  data_files:
  - split: train
    path: data/en/universities.csv
- config_name: en_born_decades
  data_files:
  - split: train
    path: data/en/born-decades.csv
- config_name: en_zodiac
  data_files:
  - split: train
    path: data/en/zodiac.csv
- config_name: en_chinese_zodiac
  data_files:
  - split: train
    path: data/en/chinese-zodiac.csv
- config_name: en_age_milestones
  data_files:
  - split: train
    path: data/en/age-milestones.csv
- config_name: en_anniversaries
  data_files:
  - split: train
    path: data/en/anniversaries.csv
- config_name: ja_birthdays
  data_files:
  - split: train
    path: data/ja/birthdays.csv
- config_name: ja_deaths
  data_files:
  - split: train
    path: data/ja/deaths.csv
- config_name: ja_death_days
  data_files:
  - split: train
    path: data/ja/death-days.csv
- config_name: ja_heights
  data_files:
  - split: train
    path: data/ja/heights.csv
- config_name: ja_awards
  data_files:
  - split: train
    path: data/ja/awards.csv
- config_name: ja_prefectures
  data_files:
  - split: train
    path: data/ja/prefectures.csv
- config_name: ja_universities
  data_files:
  - split: train
    path: data/ja/universities.csv
- config_name: ja_occupations
  data_files:
  - split: train
    path: data/ja/occupations.csv
- config_name: ja_eto
  data_files:
  - split: train
    path: data/ja/eto.csv
- config_name: ja_zodiac
  data_files:
  - split: train
    path: data/ja/zodiac.csv
- config_name: ja_born_decades
  data_files:
  - split: train
    path: data/ja/born-decades.csv
- config_name: ja_eras
  data_files:
  - split: train
    path: data/ja/eras.csv
- config_name: ja_age_milestones
  data_files:
  - split: train
    path: data/ja/age-milestones.csv
- config_name: ja_anniversaries
  data_files:
  - split: train
    path: data/ja/anniversaries.csv
---

# celeb-db.com Open Statistical Datasets (27 CSVs)

Clean, machine-readable CSV aggregate datasets derived from **[celeb-db.com](https://celeb-db.com/en/)**, a multilingual biographical directory covering **50,811 notable people** (English, Japanese, and 20,000 Simplified Chinese profiles).

- **Live Statistics Hub (EN)**: https://celeb-db.com/en/stats/
- **Live Statistics Hub (JP)**: https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/
- **Live Statistics Hub (ZH)**: https://celeb-db.com/zh/%E7%BB%9F%E8%AE%A1/
- **Interactive Celebrity Match Finder**: https://celeb-db.com/en/celebrity-match/
- **GitHub Repository (`datapackage.json` + `CITATION.cff`)**: https://github.com/xxgoldxxgold/celebdb-open-datasets
- **Kaggle Mirror**: https://www.kaggle.com/datasets/ryohase3/celeb-db-open-statistical-datasets

## Dataset Structure (27 Configs)

- **English (`en_*`, 13 CSVs)**: 366-day birthdays (`50,217` profiles), yearly deaths 1989–2026 (`5,201`), 366-day death anniversaries (`7,634`), 10 cm height bands (`20,502`), major 20 awards (`3,137`), countries (`152` groups), occupations (`443`), universities (`488`), birth decades (`35`), Western zodiac (`12`), Chinese zodiac & 2027 Year of the Goat (`12`), 2027 age milestones (`8`), and 2027 birth/death anniversaries (`7`).
- **Japanese (`ja_*`, 14 CSVs)**: Japanese counterparts plus Japanese prefectures top 30, universities top 30, occupations top 30, Eto (`12`), Western zodiac (`12`), birth decades (`14`), and Japanese era birth-year/2027-age tables from Meiji to Heisei (`141` rows).

## Usage

```python
from datasets import load_dataset

awards = load_dataset("ryohase3/celeb-db-open-statistical-datasets", "en_awards", split="train")
for row in awards.select(range(5)):
    print(row)
```

## Sampling Bias & Caveats

All counts reflect the **celeb-db.com directory sample** (derived from Wikidata and Wikipedia under CC BY-SA 4.0), not the general human population:
- Height distributions skew taller (overall mean **177.6 cm**, 180–189 cm largest band at **31.7%**) because athletes and models publish heights far more frequently (Japan-origin mean is **171.2 cm**).
- Calendar-day birthday peaks on **January 1** (`176` profiles) include administrative placeholder birth dates in historical sources.
- Minor count differences between EN and JP tables (e.g., `20,502` vs `20,459` heights) reflect per-edition indexing and redirect rules.

## License & Citation

Published under **CC BY-SA 4.0**. Please attribute **celeb-db.com** with a link to https://celeb-db.com/en/stats/ when citing or redistributing.
