"""Modelos de dados do projeto."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    """Representa a leitura dos sensores em um momento."""

    temperature: float
    """Temperatura do ar (°C)."""

    pollutant: float
    """Concentração da substância nociva (na unidade do sensor)."""
