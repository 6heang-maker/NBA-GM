package com.nbagm.repository;


import com.nbagm.entity.Player;
import com.nbagm.entity.Position;
import org.springframework.data.jpa.repository.JpaRepository;

import java.util.List;

public interface PlayerRepository extends JpaRepository<Player, Long> {
    // GET /api/teams/{id}/players : 구단 소속 선수
    List<Player> findByTeamId(Long teamId);

    // GET /api/players/search?name=  : 이름 일부 검색
    List<Player> findByNameContaining(String name);

    // GET /api/players/search?position=  : 포지션 검색
    List<Player> findByPosition(Position position);

    // GET /api/players/search?name=&position=  : 둘 다
    List<Player> findByNameContainingAndPosition(String name, Position position);
}
