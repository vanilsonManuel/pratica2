# -*- coding: utf-8 -*-
"""
Created on Sun Nov  2 12:12:13 2025

@author: pt
"""
"""
Exercício Python 092: Crie um programa que leia nome, ano de nascimento e
 carteira de trabalho e cadastre-o (com idade) em um dicionário. 
 Se por acaso a CTPS for diferente de ZERO,
 o dicionário receberá também o ano de contratação e o salário. 
 Calcule e acrescente, além da idade, com quantos anos a pessoa vai se aposentar."""
 
from datetime import datetime
dados = {}

dados['nome']= str(input('Informe o nome:'))
nasc =int(input('Ano de Nascimento:'))
dados['idade']= datetime.now().year-nasc 
dados['carteira']=int(input('Carteira de Trabalho (0 não tem):'))
if dados['carteira'] != 0:
   dados['contratação']= int(input('Ano de Contratação:'))
   dados['salario']= float(input('Salário:€'))
   dados['reforma']=dados['idade']+(dados['contratação'] +35)-datetime.now().year
print('-='*30)    
for c, v in dados.items():
    print(f'-{c} tem o valor {v}')