# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 11:12:00 2025

@author: pt
"""
"""
Exercício Python 095: Aprimore o desafio 93 para que ele funcione com vários jogadores, 
incluindo um sistema de visualização de detalhes do aproveitamento de cada jogador.
"""
 
jogador= {}
partidas=[]
time= list()
while True:
    jogador.clear()
    jogador['nome']=str(input('Nome do jogador:'))
    total =int(input(f'Quantas partidas {jogador["nome"]} jogou:'))
    partidas.clear()
    
    for c in range (0,total):
        partidas.append(int(input(f'Quantos golos marcou na partida {c+1}:')))
    jogador['golos']=partidas[:] #adicinar o numero de golos no dicionario
    jogador ['total']=sum(partidas)
    time.append(jogador.copy())
    while True:
        resp = str(input('Deseja continuar[S-N]')).upper()
        if resp in 'SN':
            break
        print('Erro!! por favor, digite apenas S ou N')
    if resp =='N':
        break
print('cod ', end='')
for i in jogador.keys():
    print(f'{i:<15}', end='')
print()
print('-'*30)
for  k, v in enumerate(time):
    print(f' { k:>3} ', end='')
    for d in v.values():
        print(f'{str(d):<14}', end='')
    print()
print('-'*30)     
while True:
    busca = int(input('Mostrar  dados de qual jogador (999 para Sair)'))
    if busca == 999:
        break
    if busca>= len(time):
        print(f' Nao  existe esse jogador com o codigo da busca {busca}')
    else:
        print(f'Levantamento do Jogador {time[busca]["nome"]}:')
        for i,g in enumerate(time[busca]['golos']):
            print(f'   No jogo {i+1} fez{g} gols.')
    print('-'*30)
print('<<VOLTE SEMPRE>>')            
        
            
    






    
