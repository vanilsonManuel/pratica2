# -*- coding: utf-8 -*-
"""
Created on Thu Oct 30 08:39:17 2025

@author: pt
"""

'''
Exercício Python 090: Faça um programa que leia nome e média de um aluno, 
guardando também a situação em um dicionário. No final, mostre o conteúdo da estrutura na tela.'''

aluno = dict()

aluno ['nome']= str(input('Nome:'))
aluno ['media']= float(input(f'Media de {aluno["nome"]}:'))
if aluno['media']>= 7:
    aluno['situacao'] ='Aprovado'
elif 5<= aluno['media']< 7:
    aluno['situacao']='Recuperacao'
else:
    aluno['situacao']='reprovado'
print('=-'*20)
for k, v in aluno.items():
    print(f'{k} é igual a {v}')
    