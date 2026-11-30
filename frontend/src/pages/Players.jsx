import { useState } from 'react'

function Players({ team, players }) {
    const [search, setSearch] = useState('')
    const [position, setPosition] = useState('all')
    const [sort, setSort] = useState('overall')

    const query = search.trim().toLowerCase()

    const filteredPlayers = players
        .filter(player =>
            player.name.toLowerCase().includes(query) ||
            player.koreanName.includes(query)
        )
        .filter(player =>
            position === 'all' || player.position === position
        )
        .sort((a, b) => {
            if (sort === 'salary') {
                return b.salary - a.salary
            }

            if (sort === 'potential') {
                return b.potential - a.potential
            }

            if (sort === 'age') {
                return a.age - b.age
            }

            return b.overall - a.overall
        })

    const average = players.length
        ? Math.round(players.reduce((sum, player) => sum + player.overall, 0) / players.length)
        : '—'

    return (
        <div>
            <div className="page-title">
                <h1>선수단 관리</h1>
                <p>소속 선수의 능력치와 계약 정보를 확인하세요.</p>
            </div>

            <div className="stats-grid player-stats">
                <div className="stat-card">
                    <p>선수단 인원</p>
                    <h2>{players.length}명</h2>
                </div>

                <div className="stat-card">
                    <p>평균 능력치</p>
                    <h2>{average}</h2>
                </div>

                <div className="stat-card">
                    <p>남은 샐러리캡</p>
                    <h2 className="win">
                        ${(team.salaryCap / 1000000).toFixed(2)}M
                    </h2>
                </div>
            </div>

            <div className="filters">
                <input
                    type="search"
                    aria-label="선수 이름 검색"
                    placeholder="선수 이름 검색"
                    value={search}
                    onChange={e => setSearch(e.target.value)}
                />

                <select
                    aria-label="포지션"
                    value={position}
                    onChange={e => setPosition(e.target.value)}
                >
                    <option value="all">전체 포지션</option>
                    <option value="PG">PG</option>
                    <option value="SG">SG</option>
                    <option value="SF">SF</option>
                    <option value="PF">PF</option>
                    <option value="C">C</option>
                </select>

                <select
                    aria-label="정렬 기준"
                    value={sort}
                    onChange={e => setSort(e.target.value)}
                >
                    <option value="overall">능력치 높은 순</option>
                    <option value="potential">잠재력 높은 순</option>
                    <option value="salary">연봉 높은 순</option>
                    <option value="age">나이 어린 순</option>
                </select>
            </div>

            <div className="table-panel" role="region" aria-label="선수 목록" tabIndex={0}>
                <table>
                    <thead>
                        <tr>
                            <th>선수</th>
                            <th>포지션</th>
                            <th>나이</th>
                            <th>능력치</th>
                            <th>잠재력</th>
                            <th>연봉</th>
                        </tr>
                    </thead>

                    <tbody>
                        {filteredPlayers.map(player => (
                            <tr key={player.id}>
                                <td>
                                    <strong>{player.koreanName}</strong>
                                    <small>{player.name}</small>
                                </td>

                                <td>{player.position}</td>
                                <td>{player.age}</td>

                                <td>
                                    <span className={
                                        player.overall >= 90
                                            ? 'rating high'
                                            : 'rating'
                                    }>
                                        {player.overall}
                                    </span>
                                </td>

                                <td>{player.potential}</td>
                                <td>${(player.salary / 1000000).toFixed(2)}M</td>
                            </tr>
                        ))}

                        {filteredPlayers.length === 0 && (
                            <tr>
                                <td colSpan="6">검색 결과가 없습니다.</td>
                            </tr>
                        )}
                    </tbody>
                </table>
            </div>

            <p className="result-count" role="status">
                총 {filteredPlayers.length}명의 선수
            </p>
        </div>
    )
}

export default Players
