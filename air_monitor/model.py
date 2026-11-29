from dataclasses import dataclass


@dataclass(frozen=True)
class Reading:
    temperature: float
    pollutant: float
