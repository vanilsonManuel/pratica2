# -*- coding: utf-8 -*-
"""
Created on Mon Nov 17 13:49:03 2025

@author: Vanilson Manuel


AULA 23 TRATAMENTO DE ERROS
"""
"""
try:
    a = int(input('Numerador:'))
    b = int(input('Denominador:'))
    r = a/ b
except Exception as erro:
    print(f'Problema encontrado foi {erro.__class__}')
else:
    print(f'O resultado é {r:.2f}')
finally:
    print('Volte sempre obrigado')
"""  
    
    
try:
      a = int(input('Numerador:'))
      b = int(input('Denominador:'))
      r = a/ b
except (ValueError,TypeError):
      print('Tivemos um problema com os tipos de dados que voce digitou')
except (ZeroDivisionError):
    print('Nao e possivel dividir o numero por zero')
except KeyboardInterrupt:
    print('Não usuario preferiu nao informar os dados')
else:
      print(f'O resultado é {r:.2f}')
finally:
      print('Volte sempre obrigado')  
      
    