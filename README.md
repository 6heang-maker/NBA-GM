# NBA-GM

## 데이터 출처

초기 구단·선수 데이터(`backend/src/main/resources/seed/`)는 아래 공개 데이터를 `scripts/build_seed.py`로 가공해 만들었다. 능력치, 잠재력, 연봉은 원본에 없는 값으로, 스크립트가 기록을 바탕으로 계산한 게임용 수치다.

| 데이터 | 출처 | 라이선스 |
|---|---|---|
| 2018-19 시즌 로스터 (`rosters_2019.csv`) | [sportsdataverse-data](https://github.com/sportsdataverse/sportsdataverse-data) · [hoopR](https://github.com/sportsdataverse/hoopR-nba-data) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| 2018-19 선수 시즌 기록 (`player_season_stats_2019.csv`) | [sportsdataverse-data](https://github.com/sportsdataverse/sportsdataverse-data) · [hoopR](https://github.com/sportsdataverse/hoopR-nba-stats-data) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |
| RAPTOR 선수 지표 (`modern_RAPTOR_by_player.csv`) | [FiveThirtyEight](https://github.com/fivethirtyeight/data/tree/master/nba-raptor) | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) |

시드 데이터를 다시 만들려면 저장소 루트에서 `python3 scripts/build_seed.py`를 실행한다.
