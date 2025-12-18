# -*- coding: utf-8 -*-
"""
Created on Mon Oct 20 11:22:12 2025

@author: Vanilson
"""
"""
Exercício Python 079: Crie um programa onde o usuário possa digitar vários valores numéricos 
e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. No final,
 serão exibidos todos os valores únicos digitados, em ordem crescente."""
 
   
      
     

numeros = list()

while True:
     
  n= int(input('Digite o numero:'))
  if n not  in  numeros:
      numeros.append(n)
      print('Valor adicionado com sucesso')
  else:
      print('Valor duplicado! Não vou adicionar...')
  r = str(input('Deseja continuar [S-N]'))
  if r in 'Nn':
   break

numeros.sort()
print('-='*20)
print(f'Valores digitados foram: {numeros}')

     
     