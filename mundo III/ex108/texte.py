# -*- coding: utf-8 -*-
"""
Created on Thu Nov 13 12:21:37 2025

@author: pt
"""

import moeda

preco =float(input('Informa o preco:'))
print(f'A metade do preço de {moeda.moeda(preco)}  é {moeda.moeda(moeda.metade(preco))} ')
print(f'O dobro do preço de {moeda.moeda(preco)}  é {moeda.moeda(moeda.dobro(preco))} ')
print(f'Aumentando  10%,  de {preco}temos {moeda.moeda(moeda.aumenta(preco,10))}')
print(f'Diminuindo 10%, de {preco} temos {moeda.moeda(moeda.diminuir(preco,10))}' )