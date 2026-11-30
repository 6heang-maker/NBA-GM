package com.nbagm.controller;

import com.nbagm.dto.PlayerResponse;
import com.nbagm.dto.TeamResponse;
import com.nbagm.service.PlayerService;
import com.nbagm.service.TeamService;
import java.util.List;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/teams")
public class TeamController {
    private final TeamService teamService;
    private final PlayerService playerService;

    public TeamController(TeamService teamService, PlayerService playerService) {
        this.teamService = teamService;
        this.playerService = playerService;
    }

    @GetMapping
    public List<TeamResponse> findAll() {
        return teamService.findAll();
    }

    @GetMapping("/{id}/players")
    public List<PlayerResponse> findPlayers(@PathVariable Long id) {
        return playerService.findByTeam(id);
    }
}
