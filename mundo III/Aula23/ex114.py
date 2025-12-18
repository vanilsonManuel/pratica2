# -*- coding: utf-8 -*-
"""
Created on Tue Nov 18 12:34:32 2025

@author: Vanilson Manuel 

Exercício Python 114: Crie um código em Python que teste se o 
site pudim está acessível pelo computador usado.
"""

import urllib
import urllib.request

try:
    site = urllib.request.urlopen('https://www.pudim.com.br/')
except urllib.error.URLError:
    print('O saite não esta acessivel no momento')
else:
    print('Consegui acessar o site')
    #print(site.read)