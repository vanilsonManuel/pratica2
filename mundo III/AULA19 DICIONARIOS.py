# -*- coding: utf-8 -*-
"""
Created on Wed Oct 29 21:34:19 2025

@author: VANILSON
"""

#DICIONARIOS SAO ESTRUTURAS COMPOSTAS COM CHAVES LITORAL COMO INDETIFICADOR


pessoa={'nome':'Vanilson','sexo':'M','idade':37}# declaracao de Dicionario 


#print(f'{pessoa ["nome"]} tem {pessoa["idade"]}anos')

#print(pessoa.keys()) mostra as chaves
#print(pessoa.items()) mostra as chaves e os valores
#print(pessoa.values()) mostra somente os valores 

#del pessoa['sexo']  apaga chave e o seu respectivo valor
#pessoa['nome']='Jerta' altera o valor da chave
#pessoa ['peso']=98 adiconar uma chave e um valor
#for k,v in pessoa.items():
#  print(f'{k}={v}')

'''
portugal=list()
cidade1 ={'nome':'Lisboa','Sigla':'LS'}
cidade2 ={'nome':'Carnaxide','sigla':'CN'}
portugal.append(cidade1)
portugal.append(cidade2)

print(portugal[1]['sigla'])'''


cidade =dict()
portugal= list()

for c in range(0,2):
    cidade['Cidade']=str(input('Cidade:'))
    cidade ['Sigla']= str(input('Sigla:'))
    portugal.append(cidade.copy()) 


for  e in portugal:
    for k, v in  e.items():
        print(f'O campo {k}tem valor{v}')











