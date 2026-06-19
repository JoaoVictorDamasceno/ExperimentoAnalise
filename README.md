# Experimento 6.2 — MergeSort 2-way vs MergeSort 3-way

Comparação experimental entre duas variações do MergeSort aplicadas à ordenação de grandes volumes de transações financeiras.

## Arquivos

| Arquivo | Descrição |
|---|---|
| `mergesort2.py` | MergeSort clássico — divide o vetor em 2 partes |
| `mergesort3.py` | MergeSort 3-way — divide o vetor em 3 partes |
| `main.py` | Verificação de corretude, medição de tempo e geração do gráfico |

## Como executar

```bash
python main.py
```

Requer Python 3 e matplotlib (`pip install matplotlib`).

## Metodologia

- 100 tamanhos de entrada igualmente espaçados entre 100 e 10.000
- 10 repetições por tamanho, sobre listas aleatórias distintas
- Tempo registrado = média das 10 execuções
- Verificação de corretude: ambos os algoritmos são executados sobre as mesmas entradas e suas saídas são comparadas antes das medições

## Resultados

Ambos os algoritmos apresentam crescimento O(n log n). O MergeSort 3-way foi ligeiramente mais rápido, com razão média de tempo MS3/MS2 ≈ 0,96 (cerca de 4% mais rápido), porém as curvas ficam praticamente sobrepostas ao longo de todo o intervalo testado.

![Gráfico dos resultados](resultado_6_2.png)
