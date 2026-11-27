# Co-casting networks in Korean performing arts (2019–2022)

*Who repeatedly performs with whom? A 2022 data project, revisited in 2026.*

Using six half-year exports from **KOPIS** (공연예술통합전산망, Korea's national performing-arts ticketing database), I built baskets of billed performers per show and mined which performers appear together. The original 2022 analysis (PySpark + Apriori, ranked by lift) is kept unchanged in [`archive/`](archive/). In 2026 I reran it in plain pandas and found that its main ranking step had been selecting the wrong thing.

![Shows per half-year](figures/shows_per_half.png)

## What the 2026 rerun found

**1. Ranking by lift picked one-off pairs, not real collaborations.**
Lift = P(B | A) / P(B). Two performers who each appear in exactly one show, and it is the same show, get the highest lift possible (equal to the number of shows in the year). In 2021, **all of the top 200 rules by lift came from a single shared show**. The 2022 network graphs therefore showed the casts of single small shows.

![Lift vs. shared shows](figures/lift_vs_support.png)

**2. Repeat collaboration is rare.** About 90–94% of performer pairs share only one show in a year. Requiring at least 5 shared shows leaves 227 pairs in 2021.

**3. Strong ties form small, tight groups.** The 5+-show network splits into 70 separate groups rather than one web around star performers. They look like standing ensembles (chamber groups, companies, repertory casts).

![2021 co-casting groups](figures/cocasting_network_2021.png)

## Caveats

- **Names are not IDs.** Common names merge different people. KOPIS performer IDs (available through its API) would fix this.
- **Cast lists are truncated.** KOPIS lists at most 7 names and then adds "등" (etc.). That affects 49% of rows, so large casts are under-represented.
- **Classical concerts are 54% of shows.** "Performing arts" in this data is mostly classical music.
- **Totals reflect reporting.** Year-to-year totals depend on who reports to KOPIS, so they are not a measure of attendance.

## Repo layout

```
notebooks/01_cocasting_network.ipynb   2026 analysis (run top to bottom)
src/kopis.py                           loading, cleaning, baskets, pair counts
figures/                               charts written by the notebook
archive/                               original 2022 Colab notebooks, unedited
data/README.md                         how to get the raw data (not included)
```

## Run it

```bash
pip install -r requirements.txt
# put the six KOPIS CSVs in data/raw/  (see data/README.md)
jupyter lab notebooks/01_cocasting_network.ipynb
```

Korean labels use the Noto Sans CJK KR font. Install `fonts-noto-cjk` or change `font.family` in the first cell.

## Changes from the 2022 version

| | 2022 | 2026 |
|---|---|---|
| Stack | Colab, PySpark, Apriori | pandas, mlxtend FP-growth, networkx |
| Bug | `association_rules()` was passed the raw dataframe | given the frequent itemsets |
| Ranking | top 200 rules by lift | pairs ranked by shows shared, 5+ shows only |
| Graph | one hairball per year | one panel per group, in a fixed color order |

## Background

The analysis grew out of a KOPIS big-data contest entry (presented after passing the preliminary round).

---

<sub>한국어 요약: KOPIS 공연 데이터(2019 하반기–2022 상반기)로 배우들의 공동 출연 네트워크를 분석한 2022년 프로젝트를 2026년에 다시 분석했습니다. 2022년에는 lift 상위 연관규칙으로 네트워크를 그렸는데, 다시 보니 그 규칙들은 전부 공연 한 편에서만 함께 출연한 조합이었습니다. 그래서 함께 출연한 공연 수 기준으로 다시 분석했고, 반복 협업이 작은 앙상블 단위로 뭉쳐 있다는 결과를 얻었습니다.</sub>
