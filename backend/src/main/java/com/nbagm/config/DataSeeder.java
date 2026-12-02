package com.nbagm.config;

import com.nbagm.entity.Conference;
import com.nbagm.entity.Player;
import com.nbagm.entity.Position;
import com.nbagm.entity.Team;
import com.nbagm.repository.PlayerRepository;
import com.nbagm.repository.TeamRepository;
import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.boot.ApplicationArguments;
import org.springframework.boot.ApplicationRunner;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.core.io.ClassPathResource;
import org.springframework.stereotype.Component;
import org.springframework.transaction.annotation.Transactional;

@Component
@ConditionalOnProperty(name = "app.seed.enabled", havingValue = "true", matchIfMissing = true)
public class DataSeeder implements ApplicationRunner {
    private static final Logger log = LoggerFactory.getLogger(DataSeeder.class);
    private final TeamRepository teamRepository;
    private final PlayerRepository playerRepository;

    public DataSeeder(TeamRepository teamRepository, PlayerRepository playerRepository) {
        this.teamRepository = teamRepository;
        this.playerRepository = playerRepository;
    }

    @Override
    @Transactional
    public void run(ApplicationArguments args) throws IOException {
        if (teamRepository.count() > 0) {
            log.info("시드 건너뜀: 이미 데이터가 있음");
            return;
        }

        Map<String, Team> teams = new LinkedHashMap<>();
        for (String[] row : readCsv("seed/teams.csv")) {
            teams.put(row[0], new Team(row[1], Conference.valueOf(row[2]), row[0]));
        }
        teamRepository.saveAll(teams.values());

        List<Player> players = new ArrayList<>();
        for (String[] row : readCsv("seed/players.csv")) {
            Team team = teams.get(row[1]);
            if (team == null) {
                log.warn("알 수 없는 구단 약어 {} → {} 건너뜀", row[1], row[0]);
                continue;
            }
            players.add(new Player(
                    row[0],
                    Integer.parseInt(row[3]),
                    Position.valueOf(row[2]),
                    Integer.parseInt(row[4]),
                    Integer.parseInt(row[5]),
                    Long.parseLong(row[6]),
                    team));
        }
        playerRepository.saveAll(players);
        log.info("시드 완료: 구단 {}개, 선수 {}명", teams.size(), players.size());
    }

    private List<String[]> readCsv(String path) throws IOException {
        ClassPathResource resource = new ClassPathResource(path);
        try (BufferedReader reader = new BufferedReader(
                new InputStreamReader(resource.getInputStream(), StandardCharsets.UTF_8))) {
            return reader.lines().skip(1).filter(line -> !line.isBlank())
                    .map(line -> line.split(",", -1)).toList();
        }
    }



}
