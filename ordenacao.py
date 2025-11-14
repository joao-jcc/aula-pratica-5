# -*- coding: utf-8 -*-

def bubble_sort(vetor):
    """
    Implementa o algoritmo Bubble Sort
    """
    n = len(vetor)
    vetor_copia = vetor.copy()  # Cria uma cópia para não modificar o original
    
    for i in range(n):
        for j in range(0, n - i - 1):
            if vetor_copia[j] > vetor_copia[j + 1]:
                # Troca os elementos
                vetor_copia[j], vetor_copia[j + 1] = vetor_copia[j + 1], vetor_copia[j]
    
    return vetor_copia


def selection_sort(vetor):
    """
    Implementa o algoritmo Selection Sort
    """
    n = len(vetor)
    vetor_copia = vetor.copy()  # Cria uma cópia para não modificar o original
    
    for i in range(n):
        # Encontra o índice do menor elemento
        min_idx = i
        for j in range(i + 1, n):
            if vetor_copia[j] < vetor_copia[min_idx]:
                min_idx = j
        
        # Troca o elemento atual com o menor encontrado
        vetor_copia[i], vetor_copia[min_idx] = vetor_copia[min_idx], vetor_copia[i]
    
    return vetor_copia


def insertion_sort(vetor):
    """
    Implementa o algoritmo Insertion Sort
    """
    vetor_copia = vetor.copy()  # Cria uma cópia para não modificar o original
    
    for i in range(1, len(vetor_copia)):
        chave = vetor_copia[i]
        j = i - 1
        
        # Move elementos maiores que a chave para a direita
        while j >= 0 and vetor_copia[j] > chave:
            vetor_copia[j + 1] = vetor_copia[j]
            j -= 1
        
        vetor_copia[j + 1] = chave
    
    return vetor_copia


def testar_algoritmos(vetor, nome_teste):
    """
    Testa os três algoritmos de ordenação com o vetor dado
    """
    print("\n--- {} ---".format(nome_teste))
    print("Vetor original: {}".format(vetor))
    
    # Testa Bubble Sort
    resultado_bubble = bubble_sort(vetor)
    print("Bubble Sort:    {}".format(resultado_bubble))
    
    # Testa Selection Sort
    resultado_selection = selection_sort(vetor)
    print("Selection Sort: {}".format(resultado_selection))
    
    # Testa Insertion Sort
    resultado_insertion = insertion_sort(vetor)
    print("Insertion Sort: {}".format(resultado_insertion))
    
    # Verifica se todos os resultados são iguais
    if resultado_bubble == resultado_selection == resultado_insertion:
        print("✅ Todos os algoritmos produziram o mesmo resultado!")
    else:
        print("❌ Os algoritmos produziram resultados diferentes!")


if __name__ == "__main__":
    print("=== PROGRAMA DE ORDENAÇÃO DE VETORES ===")
    
    # Teste 1: Vetor desordenado
    testar_algoritmos([64, 34, 25, 12, 22, 11, 90], "Teste 1: Vetor desordenado")
    
    # Teste 2: Vetor já ordenado
    testar_algoritmos([1, 2, 3, 4, 5], "Teste 2: Vetor já ordenado")
    
    # Teste 3: Vetor em ordem decrescente
    testar_algoritmos([9, 7, 5, 3, 1], "Teste 3: Vetor em ordem decrescente")
    
    # Teste 4: Vetor com elementos repetidos
    testar_algoritmos([3, 1, 4, 1, 5, 9, 2, 6, 5], "Teste 4: Vetor com elementos repetidos")
    
    # Teste 5: Vetor com um único elemento
    testar_algoritmos([42], "Teste 5: Vetor com um único elemento")