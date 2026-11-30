package com.nbagm.service;

import com.nbagm.dto.TeamResponse;
import com.nbagm.exception.NotFoundException;
import com.nbagm.repository.TeamRepository;
import java.util.List;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

@Service
@Transactional(readOnly = true)
public class TeamService {

    private final TeamRepository teamRepository;

    public TeamService(TeamRepository teamRepository) {
        this.teamRepository = teamRepository;
    }

    public List<TeamResponse> findAll() {
        return teamRepository.findAll().stream().map(TeamResponse::from).toList();
    }

    public TeamResponse findById(Long id) {
        return teamRepository.findById(id)
                .map(TeamResponse::from)
                .orElseThrow(() -> new NotFoundException("구단을 찾을 수 없습니다. id=" + id));
    }
}
