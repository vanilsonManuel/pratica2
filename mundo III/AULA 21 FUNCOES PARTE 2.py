# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 10:59:47 2025

@author: Vanilson

"""
# comando ajuda  help no console vem informacoes sobre as funcoes no python 

#help(print)

#docstrings  uma string de documentacao 

def somar (a=0,b=0,c=0): #funcao somar com 3 paramentros opcional
    """  docstrings
    ->funcao somar com 3 parametros opcional 
    faz  a soma  de tres valores  e   mostra na tela:
        :para a: o primeiro valor
        :para b: o segundo valor
        :para c: o terceiro valor
        
    """
    s= a+b+c
    print(f'A soma vale {s}')

"""
   
#   ESCOPO  DE VARIAVEIS  LOCAL ONDE AVARIAVEL VAI EXISTIR, 
#   E LOCAL ONDE  A VARIAVEL NAO VAI EXISTIR 

def teste ():
    x=8 # variavel local x tem um escopo local 
    print(f'Na funcao n vale  n vale {n}')
    print(f'na funcao teste x vale {x}')

    
#PROGRAMA PRINCIPAL
n = 2 # varaiavel global 
print(f'No programa principal, n vale {n}')

teste()
"""


"""
def somando (a=0,b=0,c=0):
    s =a+b+c
    return s

r1 = somando(1,2,3)
r2 = somando(1,1,1,)
print(r1)
print(r2)"""


def fatorial (num=1):
    f=1
    for c in range (num, 0, -1):
        f *=c 
    return f
    

n = int(input('Digite o valor:'))
print(f'O fatorial de {n} é {fatorial(n)}')
     
    
    



