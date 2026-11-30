function Dashboard({ team, players, nextGame, setPage }) {
    const playedGames = team.wins + team.losses

    return (
        <div>
            <div className="page-title">
                <h1>메인 대시보드</h1>
                <p>내 구단의 현황과 다음 경기 일정을 확인하세요.</p>
            </div>

            <div className="stats-grid">
                <div className="stat-card">
                    <p>시즌 성적</p>
                    <h2>{team.wins}승 {team.losses}패</h2>
                </div>

                <div className="stat-card">
                    <p>컨퍼런스 순위</p>
                    <h2>{team.rank}</h2>
                </div>

                <div className="stat-card">
                    <p>선수단</p>
                    <h2>{players.length}명</h2>
                </div>

                <div className="stat-card">
                    <p>남은 샐러리캡</p>
                    <h2 className="win">
                        ${(team.salaryCap / 1000000).toFixed(2)}M
                    </h2>
                </div>
            </div>

            <div className="dashboard-grid">
                <section className="panel">
                    <h3>다음 경기</h3>

                    <p className="match-date">
                        {nextGame.date} · 정규시즌
                    </p>

                    <div className="match">
                        <div className="match-team">
                            <div className="match-logo lakers">
                                {team.abbreviation}
                            </div>
                            <strong>{team.name}</strong>
                            <span>원정</span>
                        </div>

                        <div className="versus">VS</div>

                        <div className="match-team">
                            <div className="match-logo jazz">
                                {nextGame.abbreviation}
                            </div>
                            <strong>{nextGame.opponent}</strong>
                            <span>홈</span>
                        </div>
                    </div>
                </section>

                <section className="panel">
                    <h3>시즌 진행률</h3>

                    <h2 className="progress-number">
                        {playedGames} / {team.totalGames} 경기
                    </h2>

                    <progress
                        aria-label="시즌 진행률"
                        value={playedGames}
                        max={team.totalGames}
                    />

                    <p className="muted">정규시즌 진행 중</p>
                </section>
            </div>

            <section className="panel next-action">
                <div>
                    <h3>다음 행동</h3>
                    <p>경기를 시작하기 전에 선수단을 확인하세요.</p>
                </div>

                <button
                    className="primary-button"
                    onClick={() => setPage('players')}
                >
                    선수단 확인
                </button>
            </section>
        </div>
    )
}

export default Dashboard
