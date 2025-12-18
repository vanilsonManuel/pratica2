# -*- coding: utf-8 -*-
"""
Created on Wed Nov  5 09:47:54 2025

@author: pt
"""
"""
Exercício Python 096: Faça um programa que tenha uma função chamada área(),
 que receba as dimensões de um terreno retangular (largura e comprimento) 
 e mostre a área do terreno."""
 
 
def area (lar,com):
     a=lar*com
     print(f'A area de um terreno {lar}x{com}={a}m quadrados')
    
     
    
    
print('Controle do Terreno')
print('-'*10)
l= float(input('Largura (m):'))
c= float(input('Comprimento(m):'))
area(l,c)