# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 19:11:30 2025

@author: Vanilson Manuel
Exercício Python 113: Reescreva a função leiaInt() que fizemos no desafio 104,
 incluindo agora a possibilidade da digitação de um número de tipo inválido.
 Aproveite e crie também uma função leiaFloat() com a mesma funcionalidade.
"""

def leiaInt(msg):
    while True:
        try:
            n=int(input(msg))
        except(ValueError,TypeError):
            print('\033[31mErro: por favor, digite um  numero inteiro valido.\033[m')
            continue #volta para o laço
        except:
            print('\033[O Usuario preferiu não digitar nenhum valor\033[m')
            return 0
        else:
            return n
        
        
def leiaFloat(msg):
    while True:
        try:
            n=float(input(msg))
        except(ValueError,TypeError):
            print('\033[31mErro: por favor, digite um  numero  .\033[m')
        except:
                print('\033[O Usuario preferiu não digitar nenhum valor\033[m')
                return 0
        else:
            return n
            

    
num = leiaFloat('Digite um valor:')


print(f'digitou o valor  {num}')