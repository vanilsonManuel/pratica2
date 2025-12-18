# -*- coding: utf-8 -*-
"""
Created on Fri Oct 17 10:15:41 2025

@author: Vanilson Manuel
"""

#Listas nao sao imutaveis ou seja pode adicionar valor e qualquer posicaoe e pagar


lanche =['hambuerger','sumo','pizza','pudim']

#lanche [3]='gelado' # alterar do conteudo do index 3 para gelado 

#lanche.append('bolacha') #adiciona um elemento no  final da lista

#lanche.insert(0, 'cachorro') # adiciona um elemento na posicao indicada

#Apgar um conteudo na lista
#del lanche[0]  # apaga o conteudo na posicao indicada
#lanche.pop() # apaga o ultimo elemento da lista
#lanche.remove('pudim') # apaga o conteudo especifico 
#print(lanche)

#valores =list(range(4,11)) # criacao de uma lista organizada ordenada de 4 ate 10

#ORDENAR A LISTA
#valores = [1,10,6,5]
#valores.sort() # ordena a lista da menor ate ao maior
#valores.sort(reverse=True)# ordena a lista do maior ate o menor 
#len(valores) # tamanho da lista


a= [1,4,5,7]
#b =a   faz uma ligacao das listas ou se alterar uma lista outra tbm altera
#b = a[:] faz uma copia dos elementos 

print (f'lista A{a}')


'''
percorrer a lista de 3 formas 

for cont in range(0,len(lanche)):
    print(lanche[cont])"""

for  pos, comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posiçao {pos}')


for comida in lanche:
    print(f'Eu vou comer {comida}')
print('Comi bue')
'''








