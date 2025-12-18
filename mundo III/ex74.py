# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 19:44:42 2025

@author: pt
"""
"""
Exercício Python 074: Crie um programa que vai gerar cinco números aleatórios 
e colocar em uma tupla. Depois disso, mostre a listagem de números gerados e 
também indique o menor e o maior valor que estão na tupla"""

from random import randint
numeros = (randint(1, 10),randint(1, 10),randint(1, 10)
     ,randint(1, 10),randint(1, 10))
 
print('Os valores sorteados foram: ', end='')
for n in numeros:
    print(f'{n}', end='')

print(f'O maior numero sorteado foi {max(numeros)}') #max verifica  o maior valor na tupla
print(f'O maior numero sorteado foi {min(numeros)}')# min verifica menor valor na tupla