"""2018-19 시즌 NBA 데이터로 시드 CSV를 만든다.

출처 (CC BY 4.0)
- 로스터: sportsdataverse-data `nba_stats_rosters/rosters_2019.csv`
- 능력치 지표: FiveThirtyEight `nba-raptor/modern_RAPTOR_by_player.csv` (season=2018, 2019)
- 포지션 보정: sportsdataverse-data `nba_stats_player_season_stats/player_season_stats_2019.csv`
- 누락 구단 보충: rosters_2019.csv에 ATL·ORL이 없어, 위 시즌 기록의 최종 소속으로 선수단을 만들고
  신상 정보(포지션·키·생년월일·경력)는 `rosters_2018.csv`, `rosters_2020.csv`에서 가져온다.

실행: python3 scripts/build_seed.py
결과: backend/src/main/resources/seed/teams.csv, players.csv
"""
import csv
import datetime as dt
import pathlib
import re
import unicodedata
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parent.parent
CACHE = ROOT / "scripts" / ".cache"
OUT = ROOT / "backend" / "src" / "main" / "resources" / "seed"

ROSTER_BASE = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
               "nba_stats_rosters/")
ROSTER_URL = ROSTER_BASE + "rosters_2019.csv"
STATS_URL = ("https://github.com/sportsdataverse/sportsdataverse-data/releases/download/"
             "nba_stats_player_season_stats/player_season_stats_2019.csv")
RAPTOR_URL = ("https://raw.githubusercontent.com/fivethirtyeight/data/"
              "4c1ff5e3aef1816ae04af63218015066e186c147/nba-raptor/modern_RAPTOR_by_player.csv")

SEASON = "2019"                      # 2018-19 시즌
SEASON_START = dt.date(2018, 10, 16)  # 나이 계산 기준일
MAX_SALARY = 37_000_000
MIN_SALARY = 840_000
ROSTER_LIMIT = 15                    # NBA 정규 로스터 인원
PREV_WEIGHT = 0.6                    # 직전 시즌(2017-18) 기록 반영 비율
ALIASES = {"enes freedom": "enes kanter"}  # 이후 개명한 선수

# NBA team_id -> (약어, 이름, 컨퍼런스)
TEAMS = {
    "1610612737": ("ATL", "Atlanta Hawks", "EAST"),
    "1610612738": ("BOS", "Boston Celtics", "EAST"),
    "1610612739": ("CLE", "Cleveland Cavaliers", "EAST"),
    "1610612740": ("NOP", "New Orleans Pelicans", "WEST"),
    "1610612741": ("CHI", "Chicago Bulls", "EAST"),
    "1610612742": ("DAL", "Dallas Mavericks", "WEST"),
    "1610612743": ("DEN", "Denver Nuggets", "WEST"),
    "1610612744": ("GSW", "Golden State Warriors", "WEST"),
    "1610612745": ("HOU", "Houston Rockets", "WEST"),
    "1610612746": ("LAC", "LA Clippers", "WEST"),
    "1610612747": ("LAL", "Los Angeles Lakers", "WEST"),
    "1610612748": ("MIA", "Miami Heat", "EAST"),
    "1610612749": ("MIL", "Milwaukee Bucks", "EAST"),
    "1610612750": ("MIN", "Minnesota Timberwolves", "WEST"),
    "1610612751": ("BKN", "Brooklyn Nets", "EAST"),
    "1610612752": ("NYK", "New York Knicks", "EAST"),
    "1610612753": ("ORL", "Orlando Magic", "EAST"),
    "1610612754": ("IND", "Indiana Pacers", "EAST"),
    "1610612755": ("PHI", "Philadelphia 76ers", "EAST"),
    "1610612756": ("PHX", "Phoenix Suns", "WEST"),
    "1610612757": ("POR", "Portland Trail Blazers", "WEST"),
    "1610612758": ("SAC", "Sacramento Kings", "WEST"),
    "1610612759": ("SAS", "San Antonio Spurs", "WEST"),
    "1610612760": ("OKC", "Oklahoma City Thunder", "WEST"),
    "1610612761": ("TOR", "Toronto Raptors", "EAST"),
    "1610612762": ("UTA", "Utah Jazz", "WEST"),
    "1610612763": ("MEM", "Memphis Grizzlies", "WEST"),
    "1610612764": ("WAS", "Washington Wizards", "EAST"),
    "1610612765": ("DET", "Detroit Pistons", "EAST"),
    "1610612766": ("CHA", "Charlotte Hornets", "EAST"),
}


def fetch(url, name):
    CACHE.mkdir(parents=True, exist_ok=True)
    path = CACHE / name
    if not path.exists():
        urllib.request.urlretrieve(url, path)
    return path


def norm(name):
    """악센트, 구두점, Jr./III 같은 접미사를 지워 이름 비교용 키를 만든다."""
    s = unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"[^a-z ]", "", s)
    s = re.sub(r"\b(jr|sr|ii|iii|iv)\b", "", s)
    s = " ".join(s.split())
    return ALIASES.get(s, s)


def inches(height):
    feet, inch = height.split("-")
    return int(feet) * 12 + int(inch)


def position(pos, height, ast_pct):
    """로스터의 G/F/C 표기를 키와 어시스트 비율로 나눠 PG/SG/SF/PF/C로 바꾼다."""
    h = inches(height)
    if pos == "G":
        return "PG" if h <= 75 or ast_pct >= 0.20 else "SG"   # 6-3 이하이거나 어시스트형
    if pos in ("G-F", "F-G"):
        return "SG" if h <= 78 else "SF"          # 6-6 이하
    if pos == "F":
        return "SF" if h <= 80 else "PF"          # 6-8 이하
    if pos in ("F-C", "C-F"):
        return "PF" if h <= 82 else "C"           # 6-10 이하
    return "C"


def age(birth):
    b = dt.datetime.strptime(birth.title(), "%b %d, %Y").date()
    return SEASON_START.year - b.year - ((SEASON_START.month, SEASON_START.day) < (b.month, b.day))


def rating(raptor, minutes):
    """RAPTOR(100포제션당 득실 기여)를 40~99 능력치로 바꾼다.

    출전 시간이 적으면 지표가 불안정하므로 교체 선수 수준(-3)으로 끌어당기고,
    많이 뛴 선수일수록 팀이 신뢰한다는 뜻이므로 출전 시간 가산점을 준다.
    """
    weight = minutes / (minutes + 800)
    adjusted = weight * raptor + (1 - weight) * -3.0
    value = 72 + 3.0 * adjusted + 7 * min(minutes / 3000, 1.0)
    return max(40, min(99, round(value)))


def potential(rating_value, age_value):
    growth = {19: 14, 20: 13, 21: 12, 22: 10, 23: 8, 24: 6, 25: 4, 26: 2}
    bonus = growth.get(age_value, 15 if age_value < 19 else 0)
    return min(99, rating_value + bonus)


def salary(rating_value, exp):
    """능력치가 높을수록 가파르게 오르는 연봉. 신인 계약(경력 3년 이하)은 할인한다."""
    ratio = max(0.0, (rating_value - 60) / 39) ** 1.6
    value = MIN_SALARY + (MAX_SALARY - MIN_SALARY) * ratio
    if exp <= 3:
        value *= 0.6
    return int(max(MIN_SALARY, round(value, -4)))


def load_raptor():
    """2018-19 기록에 직전 시즌 기록을 섞는다. 부상으로 적게 뛴 선수의 능력치가 지나치게 낮아지지 않게 한다."""
    by_season = {"2018": {}, SEASON: {}}
    for row in csv.DictReader(open(fetch(RAPTOR_URL, "modern_RAPTOR_by_player.csv"), encoding="utf-8")):
        if row["season"] in by_season:
            by_season[row["season"]][norm(row["player_name"])] = (float(row["raptor_total"]), int(row["mp"]))
    merged = {}
    for key in set(by_season["2018"]) | set(by_season[SEASON]):
        r1, m1 = by_season[SEASON].get(key, (0.0, 0))
        r0, m0 = by_season["2018"].get(key, (0.0, 0))
        m0 *= PREV_WEIGHT
        total = m1 + m0
        if total:
            merged[key] = ((r1 * m1 + r0 * m0) / total, m1 + m0)
    return merged


def load_ast_pct():
    ast = {}
    for row in csv.DictReader(open(fetch(STATS_URL, "player_season_stats_2019.csv"), encoding="utf-8")):
        if row["ast_pct"] and row["player_id"] not in ast:
            ast[row["player_id"]] = float(row["ast_pct"])
    return ast


def supplement_missing_teams(rosters):
    """rosters_2019.csv에 없는 구단의 선수단을 2018-19 정규시즌 기록의 최종 소속으로 만든다.

    신상 정보는 직전(2017-18)·다음(2019-20) 시즌 로스터에서 찾고, 경력은 2018-19 기준으로 맞춘다.
    신상 정보를 찾지 못한 선수는 건너뛴다.
    """
    present = {r["team_id"] for r in rosters}
    missing = {abbr: team_id for team_id, (abbr, _, _) in TEAMS.items() if team_id not in present}
    if not missing:
        return [], []

    bio = {}
    for year, exp_shift in (("2018", 1), ("2020", -1)):
        path = fetch(ROSTER_BASE + f"rosters_{year}.csv", f"rosters_{year}.csv")
        for r in csv.DictReader(open(path, encoding="utf-8")):
            if r["player_id"] in bio:
                continue
            exp = 0 if r["exp"] in ("", "R") else int(float(r["exp"]))
            bio[r["player_id"]] = dict(r, exp=str(max(0, exp + exp_shift)))

    on_roster = {r["player_id"] for r in rosters}
    added, skipped, seen = [], [], set()
    for row in csv.DictReader(open(fetch(STATS_URL, "player_season_stats_2019.csv"), encoding="utf-8")):
        pid = row["player_id"]
        if (row["season_type"] != "regular-season" or row["team_abbreviation"] not in missing
                or pid in seen or pid in on_roster):
            continue
        seen.add(pid)
        if pid not in bio:
            skipped.append(row["player_name"])
            continue
        b = bio[pid]
        added.append({
            "team_id": missing[row["team_abbreviation"]],
            "player": row["player_name"],
            "player_id": pid,
            "position": b["position"],
            "height": b["height"],
            "birth_date": b["birth_date"],
            "exp": b["exp"],
        })
    return added, skipped


def main():
    rosters = list(csv.DictReader(open(fetch(ROSTER_URL, "rosters_2019.csv"), encoding="utf-8")))
    supplemented, skipped = supplement_missing_teams(rosters)
    rosters += supplemented
    raptor = load_raptor()
    ast = load_ast_pct()

    players, unmatched = [], []
    for r in rosters:
        team = TEAMS[r["team_id"]]
        exp = 0 if r["exp"] in ("", "R") else int(float(r["exp"]))
        stat = raptor.get(norm(r["player"]))
        if stat is None:
            unmatched.append(r["player"])
            stat = (-3.0, 0)   # 기록 없음: 교체 선수 수준
        rv = rating(*stat)
        a = age(r["birth_date"])
        players.append({
            "name": r["player"],
            "team": team[0],
            "position": position(r["position"], r["height"], ast.get(r["player_id"], 0.0)),
            "age": a,
            "rating": rv,
            "potential": potential(rv, a),
            "salary": salary(rv, exp),
        })

    # 구단별 능력치 상위 15명만 남긴다 (투웨이·단기 계약 선수 제외)
    players.sort(key=lambda p: (p["team"], -p["rating"], p["name"]))
    kept, count = [], {}
    for p in players:
        count[p["team"]] = count.get(p["team"], 0) + 1
        if count[p["team"]] <= ROSTER_LIMIT:
            kept.append(p)
    dropped = len(players) - len(kept)
    players = kept

    OUT.mkdir(parents=True, exist_ok=True)
    with open(OUT / "teams.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["abbreviation", "name", "conference"])
        for abbr, name, conf in sorted(TEAMS.values()):
            w.writerow([abbr, name, conf])
    with open(OUT / "players.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(players[0].keys()))
        w.writeheader()
        w.writerows(players)

    print(f"teams={len(TEAMS)} players={len(players)} dropped={dropped} "
          f"supplemented={len(supplemented)} unmatched={len(unmatched)}")
    if skipped:
        print("신상 정보 없음(제외):", ", ".join(skipped))
    if unmatched:
        print("RAPTOR 기록 없음:", ", ".join(unmatched))


if __name__ == "__main__":
    main()
