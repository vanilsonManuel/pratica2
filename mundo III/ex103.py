# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 22:46:04 2025

@author: pt
"""
"""
Exercício Python 103: Faça um programa que tenha uma função chamada ficha(),
 que receba dois parâmetros opcionais: o nome de um jogador e quantos gols ele marcou.
 O programa deverá ser capaz de mostrar a ficha do jogador, 
 mesmo que algum dado não tenha sido informado corretamente."""
 
 
def ficha (nome='Desconhecido', gols=0):
    print(f' o jagador {nome} fez {gols} golos no campeonato')
    
    
 
 
 
 
 
#programa principal

n=str(input('Nome Jogador:'))

g = str (input('Numeros de golos:'))

if g.isnumeric():
    g= int(g)

else:
    g=0
if n.strip()== '':
    ficha(gols=g)
else:
    ficha(n,g)
    
    

