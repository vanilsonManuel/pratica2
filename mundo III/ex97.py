# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 12:08:55 2025

@author: pt
"""
"""
Exercício Python 097: Faça um programa que tenha uma função chamada escreva(), 
que receba um texto qualquer como parâmetro e mostre uma mensagem com tamanho adaptável.   """ 
  

def escreva(texto):
    tam = len(texto)+4
    print('~'*tam)
    print(f'  {texto}')
    print('~'*tam)
    
    




escreva('Vanilson Manuel')
escreva('Curso de Python')
escreva('CeV')