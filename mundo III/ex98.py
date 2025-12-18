# -*- coding: utf-8 -*-
"""
Created on Fri Nov  7 12:27:34 2025

@author: pt
"""
"""
Exercício Python 098: Faça um programa que tenha uma função chamada contador(), 
que receba três parâmetros: início, fim e passo. 
Seu programa tem que realizar três contagens através da função criada:  
    
    
    a) de 1 até 10, de 1 em 1                                                                                                                                              b) de 10 até 0, de 2 em 2                                                                                                                                            c) uma contagem personalizada
    b) de 10 até 0, de 2 em 2        
    c) uma contagem personalizada
      """
from time import sleep
      
def contador(i,f,p):
   if p< 0:
       p*=-1
   if p==0:
       p =1 
   print('-'*20)
   print(f'Contagem de {i} ate {f} de {p} em {p}')
   sleep(2.5)
   
       
   if i< f:
       cont= i
       while cont<=f:
           print(f'{cont}', end=' ',flush=True)
           sleep(0.5)
           cont+=p
       print('fim')
   else:
       cont=i
       while cont>=f:
           print(f'{cont}', end=' ', flush=True)   
           sleep(0.5)
           cont-=p
       print('fim')
   print('-'*20)
contador(1,10,1)
contador(10,0,2)


print('Agora e sua vez de personalizar a contagem:')
inicio = int(input('Inicio:'))
fim= int(input('Fim:'))
passo = int(input('Passo:'))
     
contador(inicio,fim,passo)      
        

    