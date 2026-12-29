# celeb-db 公開統計データセット（2026-12-30 版）

有名人データベース [celeb-db.com](https://celeb-db.com/jp/)（収録 **50,911名**、2026年12月30日時点）の独自集計から書き出した、機械可読な CSV データセット一式です。

統計ハブ: **[日本語版 統計ページ](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/)** ・ **[英語版 Statistics Hub](https://celeb-db.com/en/stats/)** ・ **[簡体字中国語版（20,167名）](https://celeb-db.com/zh/%E7%BB%9F%E8%AE%A1/)** ・ **[読み物（日英各1,000本・中国語862本）](https://celeb-db.com/jp/%E8%AA%AD%E3%81%BF%E7%89%A9/)** ・ **[Kaggle 公開データセット](https://www.kaggle.com/datasets/ryohase3/celeb-db-open-statistical-datasets)** ・ **[Python 再現分析ノート](./examples/kaggle-eda/celeb-db-2027-open-statistics-eda.ipynb)** ・ **[2027年未年・還暦分析記事（英語）](https://dev.to/ryohase/2027-year-of-the-fire-goat-kanreki-analyzing-50811-celebrities-birth-years-heights-and-major-1k1m)** ・ **[同じ有名人検索](https://celeb-db.com/jp/%E5%90%8C%E3%81%98%E6%9C%89%E5%90%8D%E4%BA%BA/)** ・ **[元号別生まれ年早見表](https://celeb-db.com/jp/%E5%85%83%E5%8F%B7/)** ・ **[2027年 年齢・還暦早見表](https://celeb-db.com/jp/%E5%B9%B4%E9%BD%A2/)** ・ **[2027年 生誕・没後周年・新成人](https://celeb-db.com/jp/%E5%91%A8%E5%B9%B4/)**

English documentation is in [`README.md`](./README.md).

## 収録データ一覧（全27ファイル）

### 日本語版集計（`data/ja/`・14ファイル）

| ファイル | 行数 | 内容 | 公開ページ |
| --- | ---: | --- | --- |
| `data/ja/birthdays.csv` | 366 | 全366日の誕生日ランキング（50,268名） | [誕生日統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E8%AA%95%E7%94%9F%E6%97%A5/) |
| `data/ja/deaths.csv` | 38 | 1989〜2026年の没年別統計（5,210名） | [没年統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E6%B2%A1%E5%B9%B4/) |
| `data/ja/death-days.csv` | 366 | 全366日の命日ランキング（7,645名） | [命日統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%91%BD%E6%97%A5/) |
| `data/ja/heights.csv` | 9 | 10cm階級別の身長分布・日本出身内訳（20,574名） | [身長統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E8%BA%AB%E9%95%B7/) |
| `data/ja/awards.csv` | 20 | 主要20賞の受賞・受章者数ランキング（3,137名） | [受賞統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%8F%97%E8%B3%9E/) |
| `data/ja/prefectures.csv` | 30 | 日本出身有名人の都道府県別上位30（基準日スナップショット） | [出身地統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%87%BA%E8%BA%AB%E5%9C%B0/) |
| `data/ja/universities.csv` | 30 | 出身大学ランキング上位30（基準日スナップショット） | [出身大学統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%87%BA%E8%BA%AB%E5%A4%A7%E5%AD%A6/) |
| `data/ja/occupations.csv` | 30 | 職業別ランキング上位30（基準日スナップショット） | [職業統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E8%81%B7%E6%A5%AD/) |
| `data/ja/eto.csv` | 12 | 干支別分布（基準日スナップショット） | [干支統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E5%B9%B2%E6%94%AF/) |
| `data/ja/zodiac.csv` | 12 | 星座別分布（基準日スナップショット） | [星座統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E6%98%9F%E5%BA%A7/) |
| `data/ja/born-decades.csv` | 14 | 生まれ年代別分布 1880〜2010年代（基準日スナップショット） | [生まれ年代統計](https://celeb-db.com/jp/%E7%B5%B1%E8%A8%88/%E7%94%9F%E3%81%BE%E3%82%8C%E5%B9%B4%E4%BB%A3/) |
| `data/ja/eras.csv` | 142 | 明治〜平成の和暦・西暦・2027年満年齢・干支・収録人数対照表 | [元号別早見表](https://celeb-db.com/jp/%E5%85%83%E5%8F%B7/) |
| `data/ja/age-milestones.csv` | 10 | 2027年に20歳〜90歳・還暦・古希・喜寿・米寿を迎える存命有名人集計 | [2027年年齢・祝い年](https://celeb-db.com/jp/%E5%B9%B4%E9%BD%A2/) |
| `data/ja/anniversaries.csv` | 8 | 2027年の新成人・生誕50/100年・没後1/10/20/30/50年集計 | [2027年周年・新成人](https://celeb-db.com/jp/%E5%91%A8%E5%B9%B4/) |

### 英語版集計（`data/en/`・13ファイル）

| ファイル | 行数 | 内容 | 公開ページ |
| --- | ---: | --- | --- |
| `data/en/birthdays.csv` | 366 | 全366日の誕生日ランキング（50,317名） | [Birthday Rankings](https://celeb-db.com/en/birthday/rankings/) |
| `data/en/deaths.csv` | 38 | 1989〜2026年の没年別統計（5,210名） | [Death Year Rankings](https://celeb-db.com/en/died/rankings/) |
| `data/en/death-days.csv` | 366 | 全366日の命日ランキング（7,645名） | [Death Anniversary Rankings](https://celeb-db.com/en/died-on/rankings/) |
| `data/en/heights.csv` | 9 | 10cm階級別の身長分布（20,589名） | [Height Statistics](https://celeb-db.com/en/stats/heights/) |
| `data/en/awards.csv` | 20 | 主要20賞ランキング（3,137名以上） | [Award Statistics](https://celeb-db.com/en/stats/awards/) |
| `data/en/countries.csv` | 152 | 出身国別人数（49,567名） | [Country Statistics](https://celeb-db.com/en/stats/countries/) |
| `data/en/occupations.csv` | 445 | 職業別人数・多重集計（50,415名以上） | [Occupation Statistics](https://celeb-db.com/en/stats/occupations/) |
| `data/en/universities.csv` | 489 | 出身大学別人数（14,561名） | [University Statistics](https://celeb-db.com/en/stats/universities/) |
| `data/en/born-decades.csv` | 35 | 生まれ年代別人数（50,735名） | [Birth Decade Statistics](https://celeb-db.com/en/stats/born-decades/) |
| `data/en/zodiac.csv` | 12 | 星座別人数（50,317名） | [Zodiac Statistics](https://celeb-db.com/en/stats/zodiac/) |
| `data/en/chinese-zodiac.csv` | 12 | 十二支別人数・2027年未年（50,719名） | [Chinese Zodiac Directory](https://celeb-db.com/en/chinese-zodiac/) |
| `data/en/age-milestones.csv` | 8 | 2027年に20〜90歳を迎える存命有名人集計 | [2027 Age Milestones](https://celeb-db.com/en/age-milestones/) |
| `data/en/anniversaries.csv` | 7 | 2027年の生誕50/100年・没後1/10/20/30/50年集計 | [2027 Anniversaries](https://celeb-db.com/en/anniversaries/) |

## 主な集計結果（2026-12-30 時点・実測値）

- **身長（有効値 100〜240cm・日本語版 20,574名）**: 全体平均 **177.6cm**（中央値 **178cm**）、日本出身平均 **171.2cm**（中央値 **172cm**）。最多階級は 180〜189cm（31.7%）。バスケットボール選手などスポーツ選手の公表率が高さに影響しています。
- **主要20賞（重複除き 3,137名以上）**: 1位 エミー賞（507名）、2位 ゴールデングローブ賞（370名）、3位 紫綬褒章（364名）、4位 日本アカデミー賞（329名）、5位 グラミー賞（260名）。
- **命日・没年（没年月日判明 7,645名 / 1989〜2026年 5,210名）**: 命日の最多は **1月20日・12月12日**（各33名）、最少は **2月29日**（2名）。2026年の記録は 506名（日本出身 279名、没年齢中央値 80歳）。
- **誕生日（日本語版 50,268名）**: 最多は **1月1日**（176名以上・元日登録の慣行偏りを含む）、次いで 1月20日・8月8日。最少は **2月29日**（39名）。
- **和暦・西暦の人口分布**: 昭和生まれ **34,741名**、平成生まれ **12,393名**、大正生まれ **1,118名**、明治生まれ **1,493名**（いずれも [元号別早見表](https://celeb-db.com/jp/%E5%85%83%E5%8F%B7/) で2027年年齢と対応付け）。

## 利用上の注意（標本の偏り）

すべての数値は「celeb-db.com の収録標本」に対する集計であり、一般人口の分布ではありません。身長はスポーツ選手・モデルの公表率が高く、誕生日1月1日は出典側の仮日付慣行の影響を受けます。また、日本語版と英語版のわずかな人数差は言語別の検索掲載対象の違いによります。各統計ページで標本偏りと生成AIによる所感執筆・運営者確認の編集方針を明示しています。

## 利用条件・出典表記

**CC BY-SA 4.0**（[運営者情報・出典方針](https://celeb-db.com/jp/about/) 準拠）のもとで公開しています。引用・再配布時は `celeb-db.com` および該当統計ページへの出典明記・リンクをお願いします。
