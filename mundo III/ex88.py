# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 09:37:10 2025

@author: vanilson

"""
"""
Exercício Python 088: Faça um programa que ajude um jogador da MEGA SENA a criar palpites.
O programa vai perguntar quantos jogos serão gerados e
 vai sortear 6 números entre 1 e 60 para cada jogo, cadastrando tudo em uma lista composta."""





from  random  import randint
from time import sleep

lista =list()
jogos =list()
print('=-'*20)
print('         JOGA NA MEGA SENA ')
print('=-'*20)
qtd= int(input('Quantos jogos voce quer para sortear:'))
tot =1

while tot <= qtd :
    cont =0    
    while True:
                 
        num =randint(0, 60)
        if num not in lista:
            lista.append(num)
            cont+=1
        if cont >= 6:
            break
    lista.sort()
    jogos.append(lista[:])
    lista.clear()
    tot +=1
print('-='*3,f'SORTEANDO {qtd} Jogos','-='*3)
for i, l in enumerate(jogos):
    print(f' Jogo {i+1}:{l}')
    sleep(1)
print('=-'*5,'BOA SORTE>','-='*5)
        
        
        
    
