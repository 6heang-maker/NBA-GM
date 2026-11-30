function Header({ team }) {
    return (
        <header className="top-header">
            <div className="team-info">
                <div className="team-logo">
                    {team.abbreviation}
                </div>

                <div>
                    <span>현재 구단</span>
                    <strong>{team.name}</strong>
                </div>
            </div>

            <div className="header-stats">
                <div>
                    <span>시즌</span>
                    <strong>{team.season}</strong>
                </div>

                <div>
                    <span>게임 날짜</span>
                    <strong>{team.date}</strong>
                </div>

                <div>
                    <span>구단 성적</span>
                    <strong>
                        <span className="win">{team.wins}승</span>
                        {' '}
                        <span className="loss">{team.losses}패</span>
                    </strong>
                </div>

                <div>
                    <span>남은 샐러리캡</span>
                    <strong>${team.salaryCap.toLocaleString('en-US')}</strong>
                </div>
            </div>
        </header>
    )
}

export default Header
