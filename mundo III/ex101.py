# -*- coding: utf-8 -*-
"""
Created on Mon Nov 10 20:49:50 2025

@author: pt
"""
"""
Exercício Python 101: Crie um programa que tenha uma função chamada voto() 
que vai receber como parâmetro o ano de nascimento de uma pessoa, 
retornando um valor literal indicando se uma pessoa tem voto NEGADO, OPCIONAL e 
OBRIGATÓRIO nas eleições."""




def voto (ano):
    from datetime import date
    atual =date.today().year
    idade =atual-ano
    if idade < 16:
        return f'Com {idade} anos: Não vota.'
    elif 16 <= idade < 18 or idade >65:
        return f' com {idade} anos: Voto Opcional'
    else:
        return f' Com {idade} anos: VOTO OBRIGATORIO'
        
        

print(voto(1978))
    
    
    

    
    