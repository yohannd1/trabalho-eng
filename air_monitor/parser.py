"""Parsing e validação das linhas de texto, convertendo-as para o formato do projeto."""

from .model import Reading
from math import isfinite


def parse_line(line: str) -> Reading:
    """Converte uma linha de texto em uma leitura.

    Os valores devem estar separados por espaços em branco e ser números
    reais finitos. Linhas vazias, valores inválidos ou linhas com quantidade
    diferente de dois valores geram `ValueError`.

    Raises:
        ValueError: Se a linha não contiver exatamente dois números reais finitos.
    """
    values: list[str] = line.split()

    if len(values) != 2:
        raise ValueError("A linha deve conter exatamente dois valores")

    try:
        temperature, pollutant = (float(value) for value in values)
    except ValueError as error:
        raise ValueError("Os valores da linha devem ser números reais") from error

    if not isfinite(temperature) or not isfinite(pollutant):
        raise ValueError("Os valores devem ser finitos")

    return Reading(temperature=temperature, pollutant=pollutant)
