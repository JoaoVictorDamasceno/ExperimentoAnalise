import sys
import random
import time
import statistics
import matplotlib.pyplot as plt

from mergesort2 import mergesort2
from mergesort3 import mergesort3

sys.setrecursionlimit(50_000)

def verificar_corretude(n_amostras=20, max_n=500):
    print("Verificando corretude")
    for _ in range(n_amostras):
        n = random.randint(1, max_n)
        arr = [random.uniform(-1e6, 1e6) for _ in range(n)]
        assert mergesort2(arr[:]) == mergesort3(arr[:]), f"Divergência para n={n}"
    print("Ambos produzem resultados idênticos em todos os testes\n")

def medir_tempo(algoritmo, arr):
    start = time.perf_counter()
    algoritmo(arr[:])
    return time.perf_counter() - start

def executar_experimento(tamanhos, repeticoes=10):
    medias2, medias3 = [], []
    for n in tamanhos:
        tempos2, tempos3 = [], []
        for _ in range(repeticoes):
            arr = [random.uniform(-1e6, 1e6) for _ in range(n)]
            tempos2.append(medir_tempo(mergesort2, arr))
            tempos3.append(medir_tempo(mergesort3, arr))
        medias2.append(statistics.mean(tempos2))
        medias3.append(statistics.mean(tempos3))
        print(f"  n={n:>7,}  MS2={medias2[-1]:.4f}s  MS3={medias3[-1]:.4f}s")
    return medias2, medias3

def plotar(tamanhos, medias2, medias3):
    fig, ax = plt.subplots(figsize=(9, 5))
    ax.plot(tamanhos, medias2, marker='o', markersize=4, label='MergeSort 2-way')
    ax.plot(tamanhos, medias3, marker='s', markersize=4, label='MergeSort 3-way')
    ax.set_xlabel('Tamanho da entrada (n)')
    ax.set_ylabel('Tempo médio de execução (s)')
    ax.set_title('Experimento 6.2 — MergeSort 2-way vs 3-way')
    ax.legend()
    ax.grid(True, linestyle='--', alpha=0.5)
    plt.tight_layout()
    plt.savefig('resultado_6_2.png', dpi=150)
    print("\nGráfico salvo em resultado_6_2.png")
    plt.show()

if __name__ == '__main__':
    verificar_corretude()

    tamanhos = list(range(100, 10_001, 100))
    print(f"Executando com {len(tamanhos)} tamanhos e 10 repetições cada\n")
    medias2, medias3 = executar_experimento(tamanhos, repeticoes=10)

    plotar(tamanhos, medias2, medias3)

    razao = [m3/m2 if m2 > 0 else 1 for m2, m3 in zip(medias2, medias3)]
    print(f"\nRazão média MS3/MS2: {statistics.mean(razao):.3f}")
    print("(> 1 → MS2 é mais rápido; < 1 → MS3 é mais rápido)")