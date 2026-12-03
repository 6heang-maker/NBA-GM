package com.nbagm.entity;

import jakarta.persistence.*;

@Entity
public class Player {
    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;

    @Column(nullable = false, length = 50)
    private String name;

    @Column(nullable = false)
    private int age;

    @Enumerated(EnumType.STRING)
    @Column(nullable = false, length = 5)
    private Position position;

    @Column(nullable = false)
    private int rating;

    @Column(nullable = false)
    private int potential;

    @Column(nullable = false)
    private long salary;

    @ManyToOne(fetch = FetchType.LAZY)
    @JoinColumn(name = "team_id")
    private Team team;

    protected Player() {
    }

    public Player(String name, int age, Position position, int rating, int potential, long salary, Team team) {
        this.name = name;
        this.age = age;
        this.position = position;
        this.rating = rating;
        this.potential = potential;
        this.salary = salary;
        this.team = team;
    }

    public void update(String name, int age, Position position, int rating, int potential, long salary, Team team) {
        this.name = name;
        this.age = age;
        this.position = position;
        this.rating = rating;
        this.potential = potential;
        this.salary = salary;
        this.team = team;
    }

    public Long getId() { return id; }
    public String getName() { return name; }
    public int getAge() { return age; }
    public Position getPosition() { return position; }
    public int getRating() { return rating; }
    public long getSalary() { return salary; }
    public Team getTeam() { return team; }
    public int getPotential() { return potential; }
}


