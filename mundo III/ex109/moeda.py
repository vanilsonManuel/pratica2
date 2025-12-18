# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 11:59:08 2025

@author: pt
"""

def aumenta(preco=0,taxa=0,formato=False):
   res=preco+(preco*taxa/100)
   return res if format is False else moeda(res)

    
    
    
def diminuir(preco=0,taxa=0,formato=False):
    res=preco-(preco*taxa/100)
    return res if format is False else moeda(res)

    
def dobro(preco=0, formato=False):
    res= preco*2 
    return res if not format else moeda(res)
    
def metade(preco=0,formato=False):
    res=preco/2
    return res if not format else moeda(res)

def moeda (preco=0, moeda= '€' ):
    return f'{preco:.2f}{moeda}'.replace('.', ',')
    
def resumo (preco=0, a=0,r=0):   
    print('-'*30)
    print('Resumo do Valor'.center(30))
    print('-'*30)
    print(f'Preco Analizando {moeda(preco)}')
    print(f'O Dobro do preco:{dobro(preco,True)}')
    print(f'O aumento do preco por {a}% {aumenta(preco,a)}')
    print(f'O Dimunuir do preco de {r}%:{diminuir(preco,r)}')
    print(f'A metade do  preco {metade(preco)}')
    
    print('-'*30)
     
    
def leiaDinheiro(msg):
    valido=False
    while not valido:
        entrada= str(input(msg)).replace(',', '.').strip()
        if entrada.isalpha()or entrada== '':
            print(f'\033[0;31mErro: {entrada} é um preço invalido:\033[m')
        else:
            valido=True
            return float(entrada)
            
            
        
    
    
    
    
    
    