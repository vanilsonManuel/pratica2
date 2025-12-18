# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 22:11:00 2025

@author: pt
"""

"""Exercício Python 084: Faça um programa que leia nome e peso de várias pessoas,
guardando tudo em uma lista. No final, mostre:                                                                                                 
    A) Quantas pessoas foram cadastradas.                                                                                                                
    B) Uma listagem com as pessoas mais pesadas.                                                                                                   
    C) Uma listagem com as pessoas mais leves.  """
    
    
temporaria =list()   
dados = list()    
maior = menor =0
while True:
    temporaria.append(str(input('Nome:')))
    temporaria.append(float(input('Peso:')))
    if len(dados)==0:
        maior = menor =temporaria[1]
    else:
        if temporaria[1]>maior:
            maior=temporaria[1]
        if temporaria[1]<menor:
            menor=temporaria[1]
           
        
    dados.append(temporaria[:])
    temporaria.clear()
    
    resp = str(input('Deseja continuar [S-N]'))
    
    if resp in 'Nn':
        break
    
print('=-'*20)   
print(f' Os dados {dados}')
print(f'Ao todo foram registados {len(dados)} pessoas')
print(f'O maior peso foi de {maior} Kg Peso de ', end='')
for p in dados:
    if p[1]== maior:
        print(f'{p[0]}',end=' ')
print()
print(f' O menor peso foi de {menor} kg Peso de ',end='')
for p in dados:
    if p[1]== menor:
        print(f'{p[0]}',end='')



    