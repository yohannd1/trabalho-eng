# air_monitor

Trabalho feito para a disciplina de Engenharia de Software.

O projeto escolhido para este trabalho foi o de um sistema de
monitoramento do ar em um ambiente, consistindo em uma aplicação que lê
dados de uma fonte na rede, calcula métricas e gera avisos quando são
detectadas anomalias.

O conjunto de ferramentas e tecnologias utilizados foram:
- Linguagem de programação Python;
- Framework de testagem `pytest`, com auxílio da ferramenta `pytest-cov`;
- Ferramenta de geração de documentação `pydoc`;

## Como rodar

Para rodar o código principal:

```python
python run.py main
```

Para rodar a suíte de testes:

```python
python run.py test
```

Para rodar a checagem de tipos:

```python
python run.py check
```

Para gerar a documentação (disponível em `doc/`):

```python
python run.py doc
```
