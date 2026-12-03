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

    @Column(nullable = false, unique = true, length = 3)
    private String abbreviation;

    protected Team() {
    }

    public Team(String name, Conference conference, String abbreviation) {
        this.name = name;
        this.conference = conference;
        this.abbreviation = abbreviation;
    }

    public Long getId() { return id; }
    public String getName() { return name; }
    public Conference getConference() { return conference; }
    public String getAbbreviation() { return abbreviation; }


}
