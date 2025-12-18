# -*- coding: utf-8 -*-
"""
Created on Tue Nov 11 09:46:59 2025

@author: pt
"""
"""
Exercício Python 105: Faça um programa que tenha uma função notas() 
que pode receber várias notas de alunos e vai retornar um dicionário com as seguintes informações:
"""




def notas(*n,sit=False):# para situacao aparcer
    """
     -> funcao para alisar notas
     :param n:
     :param sit:
     :return:
         
         
     """
    r = dict()
    r['total'] = len(n)
    r['maior'] = max(n)
    r['menor'] = min(n)
    r['media'] = sum(n)/len(n)  
    if sit:
        if r['media'] >= 7:
           r['situacao']='BOA'
        elif r['media']>= 5:
            r['situacao'] ='RAZOAVEL'
        else:
            r['situacao']='PESSIMA'
    return r   
    


    
#programa principal

resp =notas(1,4,5.5,2.5,8.5)
#print(resp)



