# -*- coding: utf-8 -*-
"""
Created on Mon Nov  3 13:50:17 2025

@author: pt
"""

#=====FUNÇOES EM PYTHON 
def linha():
  print('-='*20)  
  
def titulo (txt):
    print('=-'*20)
    print(txt)
    print('=-'*20)

def somar(a,b):
    print (f'A soma dos {a}+{b}={a+b}')
 
def contador(*n): # recebe varios valores
    for valor in n:
        print(f'{valor}', end='')
    print()

def dobro (lis):
    pos=0
    while pos< len(lis):
        lis[pos]*=2
        pos+=1
        

#programa principal
lista=[]
for c in range(0,3):
    lista.append(int(input('Digite o valor:')))
    
dobro(lista)
print(lista)


