# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 14:01:29 2025

@author: Vanilson Manuel
"""
"""
Exercício Python 72: Crie um programa que tenha uma dupla totalmente preenchida com uma contagem 
por extenso, de zero até vinte. Seu programa deverá ler um número pelo teclado (entre 0 e 20)
 e mostrá-lo por extenso."""
 
cont = ("zero", "um", "dois", "três", "quatro", "cinco", 
        "seis", "sete", "oito", "nove", "dez", "onze", "doze", 
        "treze", "catorze", "quinze", "dezasseis", "dezassete",
        "dezoito", "dezanove", "vinte")
op = ' '
while True:
    
    num = int(input(' Digite um  numero entre 0 e 20:'))
  
    
    if 0 <= num <=20:
        break
    print('Tente novamente', end=' ')
    
print(f'Voce digitou o numero {cont[num]}')