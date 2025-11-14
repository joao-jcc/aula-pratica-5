# -*- coding: utf-8 -*-
import unittest
from ordenacao import bubble_sort, selection_sort, insertion_sort


class TestOrdenacao(unittest.TestCase):
    
    def test_vetor_desordenado(self):
        """Teste 1: Vetor com números desordenados"""
        vetor = [64, 34, 25, 12, 22, 11, 90]
        esperado = [11, 12, 22, 25, 34, 64, 90]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_ja_ordenado(self):
        """Teste 2: Vetor já ordenado"""
        vetor = [1, 2, 3, 4, 5]
        esperado = [1, 2, 3, 4, 5]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_ordem_decrescente(self):
        """Teste 3: Vetor em ordem decrescente"""
        vetor = [9, 7, 5, 3, 1]
        esperado = [1, 3, 5, 7, 9]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_com_elementos_repetidos(self):
        """Teste 4: Vetor com elementos repetidos"""
        vetor = [3, 1, 4, 1, 5, 9, 2, 6, 5]
        esperado = [1, 1, 2, 3, 4, 5, 5, 6, 9]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_unico_elemento(self):
        """Teste 5: Vetor com um único elemento"""
        vetor = [42]
        esperado = [42]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_vazio(self):
        """Teste 6: Vetor vazio"""
        vetor = []
        esperado = []
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_dois_elementos(self):
        """Teste 7: Vetor com dois elementos"""
        vetor = [2, 1]
        esperado = [1, 2]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)
    
    def test_vetor_numeros_negativos(self):
        """Teste 8: Vetor com números negativos"""
        vetor = [-3, 1, -4, 1, -5, 9, -2]
        esperado = [-5, -4, -3, -2, 1, 1, 9]
        
        self.assertEqual(bubble_sort(vetor), esperado)
        self.assertEqual(selection_sort(vetor), esperado)
        self.assertEqual(insertion_sort(vetor), esperado)


if __name__ == '__main__':
    unittest.main()