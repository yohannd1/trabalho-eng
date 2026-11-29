from .model import Reading


class AnomalyDetector:
    def __init__(
        self,
        pollutant_limit: float,
        sigma_threshold: float = 3.0,
    ) -> None:
        self.pollutant_limit = pollutant_limit
        self.sigma_threshold = sigma_threshold

    def add(self, reading: Reading) -> bool:
        """Recebe uma leitura e informa se ela é anormal."""
        raise NotImplementedError("TODO")
