# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 09:56:46 2025

@author: pt
"""
"""
Exercício Python 082: Crie um programa que vai ler vários números e colocar em uma lista.
 Depois disso, crie duas listas extras que vão conter apenas os valores pares
 e os valores ímpares digitados, respectivamente.
 Ao final, mostre o conteúdo das três listas geradas."""
 
 
lista= list()
listapar= list()
listaimpar = list()

while True:
    lista.append(int(input('Digite o numero:')))
    
    resp= str(input( 'Deseja continuar [S-N]'))
    
    if resp in 'Nn':
      break

for pos in range(0,len(lista)):
    if lista[pos] %2 ==0:
        listapar.append(lista[pos])
    else:
        listaimpar.append(lista[pos])
            
print(f' A lista tem{lista}')
print(f'Lista Par {listapar}')
print(f'Lista Impar {listaimpar}')


