from collections.abc import Sequence

import pytest
from air_monitor import AnomalyDetector, Reading, parse_line


def test_parse_line_returns_temperature_and_pollutant() -> None:
    reading: Reading = parse_line("22.5 0.08")

    assert reading.temperature == pytest.approx(22.5)
    assert reading.pollutant == pytest.approx(0.08)


@pytest.mark.parametrize(
    "line",
    [
        "",
        "22.5",
        "22.5 0.08 extra",
        "abc 0.08",
        "22.5 xyz",
    ],
)
def test_parse_line_rejects_invalid_input(line: str) -> None:
    with pytest.raises(ValueError):
        parse_line(line)


def test_reading_above_pollutant_limit_is_anomalous_after_three_consecutive_reads() -> (
    None
):
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=1.0,
        sigma_threshold=100.0,  # Isola o critério do limite fixo.
    )

    results: list[bool] = [
        detector.add(Reading(temperature=20.0, pollutant=1.1)),
        detector.add(Reading(temperature=20.0, pollutant=1.2)),
        detector.add(Reading(temperature=20.0, pollutant=1.3)),
    ]

    assert results == [False, False, True]


def test_normal_reading_resets_consecutive_over_limit_count() -> None:
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=1.0,
        sigma_threshold=100.0,
    )

    results: list[bool] = [
        detector.add(Reading(20.0, 1.1)),
        detector.add(Reading(20.0, 1.2)),
        detector.add(Reading(20.0, 0.9)),  # Interrompe a sequência.
        detector.add(Reading(20.0, 1.1)),
        detector.add(Reading(20.0, 1.2)),
    ]

    assert results == [False, False, False, False, False]


def test_three_new_consecutive_over_limit_readings_trigger_anomaly() -> None:
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=1.0,
        sigma_threshold=100.0,
    )

    readings: Sequence[Reading] = [
        Reading(20.0, 0.9),
        Reading(20.0, 1.1),
        Reading(20.0, 1.2),
        Reading(20.0, 1.3),
    ]

    results: list[bool] = [detector.add(reading) for reading in readings]

    assert results == [False, False, False, True]


def test_sigma_rule_waits_for_ten_previous_readings() -> None:
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=100.0,
        sigma_threshold=3.0,
    )

    baseline: list[Reading] = [Reading(20.0, value) for value in range(10)]

    results: list[bool] = [detector.add(reading) for reading in baseline]

    assert results == [False] * 10


def test_sigma_rule_detects_value_more_than_three_standard_deviations_from_mean() -> (
    None
):
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=100.0,
        sigma_threshold=3.0,
    )

    # Os 10 valores têm média 4.5 e desvio-padrão populacional aproximadamente 2.87.
    baseline_values: list[float] = [float(value) for value in range(10)]
    baseline: list[Reading] = [
        Reading(temperature=20.0, pollutant=value) for value in baseline_values
    ]

    for reading in baseline:
        assert detector.add(reading) is False

    # 20 fica a mais de 3 desvios-padrão da média da janela anterior.
    assert detector.add(Reading(temperature=20.0, pollutant=20.0)) is True


def test_sigma_rule_does_not_flag_value_within_three_standard_deviations() -> None:
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=100.0,
        sigma_threshold=3.0,
    )

    baseline: list[Reading] = [
        Reading(temperature=20.0, pollutant=float(value)) for value in range(10)
    ]

    for reading in baseline:
        detector.add(reading)

    assert detector.add(Reading(temperature=20.0, pollutant=8.0)) is False


def test_sigma_window_uses_only_the_previous_ten_readings() -> None:
    detector: AnomalyDetector = AnomalyDetector(
        pollutant_limit=100.0,
        sigma_threshold=3.0,
    )

    # Uma leitura antiga extrema não deve permanecer na janela após outras dez.
    readings: list[Reading] = [
        Reading(20.0, 1_000.0),
        *[Reading(20.0, 5.0) for _ in range(10)],
    ]

    for reading in readings:
        detector.add(reading)

    # A referência deve usar as dez leituras anteriores, todas iguais a 5.
    assert detector.add(Reading(20.0, 6.0)) is True
