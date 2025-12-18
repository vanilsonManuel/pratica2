# -*- coding: utf-8 -*-
"""
Created on Thu Oct 16 00:23:11 2025

@author: pt
"""
"""
Exercício Python 077: Crie um programa que tenha uma tupla com várias palavras (não usar acentos).
 Depois disso, você deve mostrar, para cada palavra, quais são as suas vogais.
"""


palavras =('Vanilson','Jerta','Maria','Siumara')

for p in palavras:
    print(f'\n Na Palavra {p} temos como vogais:',end='')
    
    for letras  in p:
        if letras.lower() in 'aeiou':
            print(letras, end=' ')
        
        