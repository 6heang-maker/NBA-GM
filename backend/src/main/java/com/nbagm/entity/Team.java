package com.nbagm.entity;

import jakarta.persistence.*;

@Entity
public class Team {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 50)
    private String name;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 10)
    private Conference conference;

    protected Team() {
    }

    public Team(String name, Conference conference) {
        this.name = name;
        this.conference = conference;
    }

    public Long getId() { return id; }
    public String getName() { return name; }
    public Conference getConference() { return conference; }


}
