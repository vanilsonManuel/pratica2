# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 22:50:32 2025

@author: pt
"""
"""
Exercício Python 085: Crie um programa onde o usuário possa digitar sete valores numéricos e 
cadastre-os em uma lista única que mantenha separados os valores pares e ímpares. No final,
 mostre os valores pares e ímpares em ordem crescente."""
 
lista = [[],[]]

for c in range(1,8):
    num =int(input('Digite o numero:'))
    
    if num % 2 ==0:
        lista[0].append(num)
    else:
        lista[1].append(num)
        

lista[0].sort()
lista[1].sort()
print('=-'*20)
print(f'Lista par {lista[0]}')
print(f'Lista impar {lista[1]}')
