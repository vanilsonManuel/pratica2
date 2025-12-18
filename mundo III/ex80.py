# -*- coding: utf-8 -*-
"""
Created on Tue Oct 21 19:37:06 2025

@author: Vanilson
"""

"""Exercício Python 080: Crie um programa onde o usuário possa digitar cinco valores numéricos e
 cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()).
 No final, mostre a lista ordenada na tela."""
 
lista=[]
for c in range(0,5):
    n= int(input('Informe os numeros:'))
    if c == 0 or n > lista[-1] :
        lista.append(n)
        print(' Adicionado no final da lista')
    else:
        pos=0
        while pos < len(lista):
            if n <= lista[pos]:
                lista.insert(pos,n)
                print(f'Adicionado na posicao {pos} da lista...')
                break
            pos +=1
print('=-'*12)       
print(f'os valores digitados em ordem foram {lista}')
        
    
      

    