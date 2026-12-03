package com.nbagm.dto;

import com.nbagm.entity.Player;
import com.nbagm.entity.Position;
import com.nbagm.entity.Team;

public record PlayerResponse(
        Long id,
        String name,
        int age,
        Position position,
        int rating,
        int potential,
        long salary,
        Long teamId,
        String teamName
) {
    public static PlayerResponse from(Player player) {
        Team team = player.getTeam();
        return new PlayerResponse(
                player.getId(),
                player.getName(),
                player.getAge(),
                player.getPosition(),
                player.getRating(),
                player.getPotential(),
                player.getSalary(),
                team != null ? team.getId() : null,
                team != null ? team.getName() : null
        );
    }
}
