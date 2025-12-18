# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 23:05:11 2025

@author: pt
"""
"""
Exercício Python 104: Crie um programa que tenha a função leiaInt(), 
que vai funcionar de forma semelhante ‘a função input() 
do Python, só que fazendo a validação para aceitar apenas um valor numérico.
 Ex: n = leiaInt(‘Digite um n: ‘)"""
 
 
 
def LeiaInt (msg):
    ok=False
    valor = 0
    while True:
        n= str(input(msg))
        if n.isnumeric():
            valor = int(n)
            ok=True
        else:
            print('\033[33mErro! Digite um numero inteiro valido,\033[m')
        if ok:
            break
    return valor


def LeiaString (msg):
    ok=False
    
    while True:
        n= str(input(msg))
        if n.isalpha():
           ok=True
        else:
            print('\033[33mErro! Digite um texto,\033[m')
        if ok:
            break
    return n
    
    
n =LeiaInt('Digite um numero:')
print(f'Voce acabou de digitar {n}')
            
        
    
    
    