# The Strength of Weak Ties: co-casting networks in Korean performing arts

*A 2022 KOPIS Big Data Analysis Contest project, re-examined in 2026.*

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/paige-han/kopis-cocasting-network/blob/main/notebooks/01_cocasting_network.ipynb)


In 2022 I applied Mark Granovetter's **Strength of Weak Ties** (1973) to Korean stage performers: weak ties (acquaintances) bridge otherwise closed groups, so they matter more for how information and opportunity spread. I used KOPIS data (공연예술통합전산망, the national performing-arts box-office system) to build a network of performers who share a stage, and looked at how COVID-19 changed it. I presented the work at the KOPIS Big Data Analysis Contest on Oct 19, 2022.

| | |
|---|---|
| Context | KOPIS Big Data Analysis Contest 2022, supported by Korea Arts Management Service & KOPIS. Passed the preliminary round, presented at the finals |
| Data | Drawn from KOPIS (about 70 million ticketing records in total). This analysis uses the show-level extract for 2019 H2–2022 H1: 20,727 records |
| Duration | 8 weeks (2022) + a 2026 re-analysis |
| My role | Data modeling, data visualization |
| 2022 stack | Excel VBA, PySpark, Apriori (mlxtend), networkx |
| 2026 stack | pandas, mlxtend FP-growth, networkx |

## The 2022 claims, re-tested in 2026

The original Colab notebooks are kept unedited in [`archive/`](archive/). In 2026 I reran everything on the same six half-year files (2019 H2 to 2022 H1, 20,727 show records) and tested each claim directly.

### 1. The pandemic shrank the network, and it recovered with the number of shows ✅ confirmed

Performer ties fell **67%** from 2019 H2 to 2020 H1. Each show adds a steady 9–10 ties throughout, so network size tracks the number of shows almost one-to-one.

![Network size vs. shows](figures/network_size_vs_shows.png)

### 2. Weak ties hold the field together ✅ confirmed, with a cleaner test

Tie strength = number of shows two performers shared in a year. With every tie kept, 92–97% of performers sit in one connected network. Keep only pairs who shared 2+ shows and that drops to 4–16%. **98% of the network's bridges are one-show ties.**

![Weak ties connectivity](figures/weak_ties_connectivity.png)

### 3. The 2022 network graphs ⚠️ showed the wrong thing

The 2022 graphs kept the top 200 association rules ranked by **lift**. Two performers who each appear in exactly one show, and it is the same show, get the highest possible lift, equal to the number of shows that year. The lift values printed under the 2022 graphs (3973, 8182, 4156, 4416 …) are exactly those show counts. So in 2021, **all 200 top-lift rules came from a single shared show**, and the graphs showed the casts of individual small productions rather than strong recurring ties.

![Lift vs. shared shows](figures/lift_vs_support.png)

Ranking pairs by shows shared (5+) instead gives the real strong-tie structure: 70 small, tight groups that look like standing ensembles. This is exactly the closed-cluster pattern that Granovetter's theory predicts for strong ties.

![2021 strong-tie groups](figures/cocasting_network_2021.png)

## Why it matters

- **Casting:** shows which performers have worked together and who has never overlapped.
- **Policy:** a shared performer/production database could help Arts Council Korea and similar agencies with funding decisions.

## Caveats

- **Names are not IDs.** The 2022 talk already showed 김준수 (musical) and 김준수 (국악) collapsing into one node. KOPIS performer IDs would fix this.
- **Cast lists are truncated.** KOPIS lists at most 7 names and then adds "등" (etc.), which affects 49% of rows.
- **Most shows are classical.** Classical concerts are 54% of shows.
- **2019 covers only H2,** so the pandemic comparison is done half-year by half-year.

## Repo layout

```
notebooks/01_cocasting_network.ipynb   2026 analysis (runs top to bottom)
src/kopis.py                           loading, cleaning, baskets, pair counts
figures/                               charts written by the notebook
archive/                               original 2022 Colab notebooks, unedited
data/README.md                         how to get the raw data (not included)
```

```bash
pip install -r requirements.txt
# put the six KOPIS CSVs in data/raw/  (see data/README.md)
jupyter lab notebooks/01_cocasting_network.ipynb
```

**On Colab:** click the badge at the top, then run all cells. The first cell clones the repo, installs a Korean font, and loads the CSVs from `MyDrive/ticket_data` in Google Drive. If they are not there, it asks you to upload them.

Locally, Korean labels need a CJK font such as `fonts-noto-cjk`. The notebook picks the first one it finds.

---

<sub>한국어 요약: 2022 KOPIS 빅데이터 분석 공모전 본선 발표작(「약한 연결의 힘」)을 2026년에 다시 검증했습니다. 팬데믹으로 네트워크가 크게 줄었다가 공연 수에 비례해 회복되었다는 결론과, 약한 연결이 공연계 네트워크를 이어준다는 결론은 더 엄밀한 방식으로 다시 확인했습니다. 반면 2022년 네트워크 그래프는 lift 순위 때문에 공연 한 편에서만 함께한 출연진을 보여주고 있었다는 점을 발견해 바로잡았습니다.</sub>
