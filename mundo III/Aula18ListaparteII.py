# -*- coding: utf-8 -*-
"""
Created on Thu Oct 23 10:48:57 2025

@author: Vanilson Manuel

AULA LISTA DENTRO DE LISTAS 
"""


"""
teste =list()
teste.append('Vanilson')
teste.append(37)
galera =list()
galera.append(teste[:]) #[:] copiada da lista teste
teste[0] ='Jerta'
teste[1]= 33
galera.append(teste[:]) #[:] copiada da lista teste
print(galera)"""

pessoas =[ ['vanilson',37],['Jerta',33],['Siumara',6],['Maria',3] ] 

#print(pessoas[0][1])

for p in pessoas: 
    print(p[0]) # pega so os conteudos nas posicoes 0 neste caso aqui os nomes