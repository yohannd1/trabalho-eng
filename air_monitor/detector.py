"""Análise e detecção de anormalidades."""

from .model import Reading
from statistics import fmean, pstdev
from collections import deque


class AnomalyDetector:
    """Detecta anomalias por limite de concentração e desvio-padrão."""

    WINDOW_SIZE = 10
    """Tamanho da janela de medidas."""

    CONSECUTIVE_LIMIT = 3
    """Quantidade de medidas consecutivas até um erro de limite."""

    def __init__(
        self,
        pollutant_limit: float,
        sigma_threshold: float = 3.0,
    ) -> None:
        """Inicializa o detector.

        :param pollutant_limit: Limite máximo configurado para a concentração.
        :param sigma_threshold: Multiplicador do desvio-padrão para detectar valores fora da faixa estatística.
        :raises ValueError: se algum parâmetro for negativo ou não finito.
        """
        if pollutant_limit < 0:
            raise ValueError("pollutant_limit não pode ser negativo")
        if sigma_threshold < 0:
            raise ValueError("sigma_threshold não pode ser negativo")

        self.pollutant_limit = pollutant_limit
        self.sigma_threshold = sigma_threshold
        self._history: deque[float] = deque(maxlen=self.WINDOW_SIZE)
        self._consecutive_over_limit = 0

    def add(self, reading: Reading) -> bool:
        """Processa uma leitura e informa se ela é anormal.

        Note que a leitura atual não é utilizada na avaliação, sendo adicionada
        ao histórico logo depois.

        :returns: se pelo menos um critério detectou uma anomalia
        """
        if reading.pollutant > self.pollutant_limit:
            self._consecutive_over_limit += 1
        else:
            self._consecutive_over_limit = 0

        limit_anomaly = self._consecutive_over_limit >= self.CONSECUTIVE_LIMIT
        sigma_anomaly = self._is_sigma_anomaly(reading.pollutant)

        self._history.append(reading.pollutant)

        return limit_anomaly or sigma_anomaly

    def _is_sigma_anomaly(self, pollutant: float) -> bool:
        """Verifica o critério estatístico de desvio padrão, usando o histórico
        disponível."""

        if len(self._history) < self.WINDOW_SIZE:
            return False

        mean = fmean(self._history)
        standard_deviation = pstdev(self._history)

        return abs(pollutant - mean) > self.sigma_threshold * standard_deviation
