# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 09:19:21 2025

@author: pt
"""
"""
Exercício Python 093: Crie um programa que gerencie o aproveitamento de um jogador de futebol.
 O programa vai ler o nome do jogador e quantas partidas ele jogou. 
 Depois vai ler a quantidade de gols feitos em cada partida.
 No final, tudo isso será guardado em um dicionário, incluindo o total de gols
 feitos durante o campeonato."""
 
 
jogador= {}
partidas=[]
jogador['nome']=str(input('Nome do jogador:'))
total =int(input(f'Quantas partidas {jogador["nome"]} jogou:'))

for c in range (0,total):
    partidas.append(int(input(f'Quantos golos marcou na partida {c+1}:')))
jogador['golos']=partidas[:] #adicinar o numero de golod no dicionario
jogador ['total']=sum(partidas)
print('=-'*20)
print(jogador)
print('=-'*20)

for c ,v in jogador.items():
    print(f'O campo {c} tem o valor {v}')
    
print('=-'*20)
print(f'o jogador {jogador["nome"]} jogou {len(jogador["golos"])} partidas')

for i, v in enumerate(jogador['golos']):
    print(f'    => Na partida {i+1}, fez {v} gols.')
print(f'Fez um total de  {jogador["total"]} gols')


 