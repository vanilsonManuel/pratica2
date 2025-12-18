# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 21:15:20 2025

@author: pt
"""
"""
Exercício Python 075: Desenvolva um programa que leia quatro valores pelo teclado 
e guarde-os em uma tupla. No final, mostre:
    
A) Quantas vezes apareceu o valor 9.

B) Em que posição foi digitado o primeiro valor 3.

C) Quais foram os números pares."""

numeros =(int(input('Informe o numero:')),int(input('Informe o numero:')),
          int(input('Informe o numero:')),int(input('Informe o numero:')),) 
   
print(f'voce digitou os valores{numeros} ')
print(f'O valor 9 aparece {numeros.count(9)} ')
if 3 in numeros:
    print(f'O valor 3 foi digitado na posição {numeros.index(3)+1}')  
else:
    print('O valor 3 não foi digitado em nenhuma posição')
print('Os valores pares digitados foram ', end=' ')  

for n in numeros:
    if n % 2 ==0:
        print(n, end=' ')