package com.nbagm.dto;

public record ErrorResponse(
        int status,
        String message
) {}
