# -*- coding: utf-8 -*-
"""
Created on Tue Oct 14 00:41:49 2025

@author: pt
"""
"""
Nessa aula, vamos aprender o que são TUPLAS e como utilizar tuplas em Python. 
As tuplas são variáveis compostas e imutáveis que permitem armazenar 
vários valores em uma mesma estrutura, acessíveis por chaves individuais."""


lanche = ('pudim','hamburger','pao','batata frita')

#lanche[1]='Refrigerante' as tuplas são imutaveis nao pode alterar o seu valor

#novaLista =sorted(lanche) # sorted organiza a tupla
#print(novaLista)

#a =(1,2,3)
#b = (4,5,6)
#c = a+b # junta as duas tuplas
#print(c)
#print(c.count('a')) # o count conta quantas vezes aparece um elemeto  na tupla
#print(c.index(6)) em que posicao esta o 6

pessoa =('Vanilson','38','Lisboa')


"""

for cont in range(0,len(lanche)):
    print(lanche[cont])"""

"""
for  pos, comida in enumerate(lanche):
    print(f'Eu vou comer {comida} na posiçao {pos}')


for comida in lanche:
    print(f'Eu vou comer {comida}')
print('Comi bue')"""