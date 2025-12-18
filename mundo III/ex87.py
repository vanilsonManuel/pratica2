# -*- coding: utf-8 -*-
"""
Created on Sat Oct 25 23:58:37 2025

@author: pt
"""

"""Exercício Python 087: Aprimore o desafio anterior, mostrando no final:                                                 
    A) A soma de todos os valores pares digitados.                                                                                                
    B) A soma dos valores da terceira coluna.                                                                                                                
    C) O maior valor da segunda linha."""
    
matriz = [[0,0,0],[0,0,0],[0,0,0]]
somaPares=somaterceira=maiorvalor=0

for linha in range(0,3):
    for coluna in range(0,3):
        matriz[linha] [coluna]=int(input(f'Digite um valor para posição [{linha},{coluna}]'))


print('=-'*20)
for linha in range(0,3):
    for coluna in range(0,3):
        print(f'[{matriz[linha][coluna]:^5}]', end='')
        if matriz[linha][coluna]%2==0:
            somaPares+=matriz[linha][coluna]
        
                       
    print()
print('=-'*20)  
print(f'A soma pares e de {somaPares}')  

for linha in range(0,3):
    somaterceira+=matriz[linha][2]
print(f'A somaTerceira coluna {somaterceira}') 
for coluna in range(0,3):
    if coluna==0:
        maiorvalor=matriz[1][coluna]
    elif matriz[1][coluna]>maiorvalor:
        maiorvalor =matriz[1][coluna]
print(f' O Maior elemento da segunda linha e {maiorvalor}')
