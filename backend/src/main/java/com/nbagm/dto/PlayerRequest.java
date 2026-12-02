package com.nbagm.dto;

import com.nbagm.entity.Position;
import jakarta.validation.constraints.Max;
import jakarta.validation.constraints.Min;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import jakarta.validation.constraints.PositiveOrZero;
import jakarta.validation.constraints.Size;

public record PlayerRequest(
        @NotBlank @Size(max = 50) String name,
        @NotNull @Min(18) @Max(45) Integer age,
        @NotNull Position position,
        @NotNull @Min(0) @Max(100) Integer rating,
        @NotNull @Min(0) @Max(100) Integer potential,
        @NotNull @PositiveOrZero Long salary,
        Long teamId
) {}
