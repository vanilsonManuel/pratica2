# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 21:09:43 2025

@author: pt
"""
"""
Exercício Python 102: Crie um programa que tenha uma função fatorial() 
que receba dois parâmetros: o primeiro que indique o número a
 calcular e outro chamado show, que será um valor lógico (opcional) 
 indicando se será mostrado ou não na tela o processo de cálculo do fatorial."""
 
 
def fatorial (n, show=False):
    """
    ->Calcula o fatorial de um numero
    :param n: o numero a ser calculado      
    :param show:(opcional) mostrar ou não a conta.
    :return: o valor do Fatorial de um numero n
    
    
    """

    f=1
    for c in range(n,0,-1):
        if show:
            print(c,end='')
            if c > 1:
                print('x', end='') # paramentro opcional
            else:
                print('=', end='')
        f*=c
    return f
    
#programa principal   
 
#print(fatorial(5, show=True))

help(fatorial)