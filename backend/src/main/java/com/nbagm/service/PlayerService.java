package com.nbagm.service;

import com.nbagm.dto.PlayerRequest;
import com.nbagm.dto.PlayerResponse;
import com.nbagm.entity.Player;
import com.nbagm.entity.Position;
import com.nbagm.entity.Team;
import com.nbagm.exception.NotFoundException;
import com.nbagm.repository.PlayerRepository;
import com.nbagm.repository.TeamRepository;
import java.util.List;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional(readOnly = true)
public class PlayerService {

    private final PlayerRepository playerRepository;
    private final TeamRepository teamRepository;

    public PlayerService(PlayerRepository playerRepository, TeamRepository teamRepository) {
        this.playerRepository = playerRepository;
        this.teamRepository = teamRepository;
    }

    public List<PlayerResponse> findAll() {
        return toResponses(playerRepository.findAll());
    }

    public PlayerResponse findById(Long id) {
        return PlayerResponse.from(getPlayer(id));
    }

    public List<PlayerResponse> findByTeam(Long teamId) {
        getTeam(teamId);
        return toResponses(playerRepository.findByTeamId(teamId));
    }

    public List<PlayerResponse> search(String name, Position position) {
        boolean hasName = name != null && !name.isBlank();
        boolean hasPosition = position != null;

        List<Player> players;
        if (hasName && hasPosition) {
            players = playerRepository.findByNameContainingAndPosition(name.trim(), position);
        } else if (hasName) {
            players = playerRepository.findByNameContaining(name.trim());
        } else if (hasPosition) {
            players = playerRepository.findByPosition(position);
        } else {
            players = playerRepository.findAll();
        }
        return toResponses(players);
    }

    @Transactional
    public PlayerResponse create(PlayerRequest request) {
        Player player = new Player(
                request.name(),
                request.age(),
                request.position(),
                request.rating(),
                request.potential(),
                request.salary(),
                getTeamOrNull(request.teamId())
        );
        return PlayerResponse.from(playerRepository.save(player));
    }

    @Transactional
    public PlayerResponse update(Long id, PlayerRequest request) {
        Player player = getPlayer(id);
        player.update(
                request.name(),
                request.age(),
                request.position(),
                request.rating(),
                request.potential(),
                request.salary(),
                getTeamOrNull(request.teamId())
        );
        return PlayerResponse.from(player);
    }

    @Transactional
    public void delete(Long id) {
        playerRepository.delete(getPlayer(id));
    }

    private Player getPlayer(Long id) {
        return playerRepository.findById(id)
                .orElseThrow(() -> new NotFoundException("선수를 찾을 수 없습니다. id=" + id));
    }

    private Team getTeam(Long teamId) {
        return teamRepository.findById(teamId)
                .orElseThrow(() -> new NotFoundException("구단을 찾을 수 없습니다. id=" + teamId));
    }

    private Team getTeamOrNull(Long teamId) {
        return teamId == null ? null : getTeam(teamId);
    }

    private List<PlayerResponse> toResponses(List<Player> players) {
        return players.stream().map(PlayerResponse::from).toList();
    }
}
