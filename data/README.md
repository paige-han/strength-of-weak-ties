# Data

Raw files are **not** included. They come from KOPIS (공연예술통합전산망, https://www.kopis.or.kr), the Korean performing-arts ticketing database.

Put these six CSVs (CP949 encoding, one row per show, 20 columns) in `data/raw/`:

| File | Period | Rows |
|---|---|---|
| 2019_2nd.csv | 2019 H2 | 4,416 |
| 2020_1st.csv | 2020 H1 | 1,399 |
| 2020_2nd.csv | 2020 H2 | 2,757 |
| 2021_1st.csv | 2021 H1 | 3,111 |
| 2021_2nd.csv | 2021 H2 | 5,071 |
| 2022_1st.csv | 2022 H1 | 3,973 |

Columns used: 공연코드 (show ID), 공연일시 (date/time), 장르명 (genre), 출연진내용 (cast), 제작진내용 (crew).
Follow KOPIS's terms of use before redistributing the data.
