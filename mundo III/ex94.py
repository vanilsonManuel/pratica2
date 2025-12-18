# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 09:58:48 2025

@author: pt
"""
"""
    UNIDOS DICIONARIOS NA LISTA
Exercício Python 094: Crie um programa que leia nome,
 sexo e idade de várias pessoas, 
 guardando os dados de cada pessoa em um dicionário e 
 todos os dicionários em uma lista. No final, mostre: 
     A) Quantas pessoas foram cadastradas 
     B) A média de idade 
     C) Uma lista com as mulheres 
     D) Uma lista de pessoas com idade acima da média"""
    
    
pessoa ={}   
galera=[]
soma = media =0
while True:
    pessoa.clear()
    pessoa['nome']=str(input('Nome:'))
    while True:
        pessoa['sexo']=str(input('Sexo: [M-F]')).upper()
        if pessoa['sexo'] in  'MF':
              break
        print('"ERRO!!!"Por favor, digite  apenas M ou F.')
    pessoa['idade']=int(input('Idade:'))
    soma+=pessoa['idade']
    galera.append(pessoa.copy())
    while True:
        resp = str(input('Deseja continuar[S-N]')).upper()
        if resp in 'SN':
            break
        print('Erro!! por favor, digite apenas S ou N')
    if resp =='N':
        break
print('=-'*20)   
    
print(f' Ao todo temos {len(galera)} pessoas cadastradas')
media =soma/len(galera)
print(f'A media de idade é de {media:5.2f} anos')
print('As mulheres cadastradas foram:', end='')
for p in galera:
    if p['sexo']=='F':
        print(f'{p["nome"]}', end='')
    print()  
print(' Pessoas acima da media:', end='')   
for l in galera:
    if l['idade']>=media:
        print(' ')
        for k, v in l.items():
            print(f' {k}={v}:', end='')
        print()
print('<<Encerrado>>')
        
    