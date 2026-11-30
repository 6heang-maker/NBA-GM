import { useState } from 'react'
import Sidebar from './components/Sidebar'
import Header from './components/Header'
import Dashboard from './pages/Dashboard'
import Players from './pages/Players'
import { team, players, nextGame } from './data/mockData'
import './App.css'

function App() {
    const [page, setPage] = useState('dashboard')

    return (
        <div className="app">
            <Sidebar page={page} setPage={setPage} />

            <div className="main-layout">
                <Header team={team} />

                <main className="content">
                    {page === 'dashboard' && (
                        <Dashboard
                            team={team}
                            players={players}
                            nextGame={nextGame}
                            setPage={setPage}
                        />
                    )}

                    {page === 'players' && (
                        <Players
                            team={team}
                            players={players}
                        />
                    )}
                </main>
            </div>
        </div>
    )
}

export default App
