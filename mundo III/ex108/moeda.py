# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 11:59:08 2025

@author: pt
"""

def aumenta(preco=0,taxa=0):
   res=preco+(preco*taxa/100)
   return res

    
    
    
def diminuir(preco=0,taxa=0):
    res=preco-(preco*taxa/100)
    return res

    
def dobro(preco=0):
    res= preco*2 
    return res
    
def metade(preco=0):
    res=preco/2
    return res

def moeda (preco=0, moeda= '€' ):
    return f'{preco:.2f}{moeda}'.replace('.', ',')
    
    
    
    
    
    