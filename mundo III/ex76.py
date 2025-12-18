# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 21:57:27 2025

@author: pt
"""
"""
Exercício Python 076: Crie um programa que tenha uma tupla única com nomes de produtos e 
seus respectivos preços, na sequência. No final, mostre uma listagem de preços, 
organizando os dados em forma tabular."""

materiais = (
    "Lápis", 1.50,
    "Caneta", 2.00,
    "Caderno", 5.00,
    "Borracha", 0.75
)
print('-'*10)
print('LISTA DE PREÇOS')
for pos in range(0,len(materiais)):
    if pos % 2 == 0:
        print(f'{materiais[pos]:.<30}',end='')
    else:
        print(f'€{materiais[pos] :>5}')
        
    
    