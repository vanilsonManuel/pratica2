# -*- coding: utf-8 -*-
"""
Created on Tue Oct 21 22:44:21 2025

@author: pt
"""
"""
Exercício Python 081: Crie um programa que vai ler vários números e colocar em uma lista.                 
 Depois disso, mostre:                                                                                                                                                
     A) Quantos números foram digitados.                                                                                                                    
     B) A lista de valores, ordenada de forma decrescente.                                                                                         
     C) Se o valor 5 foi digitado e está ou não na lista"""
    
    
numeros = list()

while True:
     
  n= int(input('Digite o numero:'))

     
  numeros.append(n)
    
  r = str(input('Deseja continuar [S-N]')).strip().upper()
  if r in 'N':
   break

numeros.sort(reverse=True)
print('-='*20)
print(f'Valores digitados foram: {numeros}')  
print(f'Foram digitados {len(numeros)}')
if 5 in numeros :
    print('O valor 5 faz parte da lista')
else:
    print('O valor 5 não faz parte da Lista')
