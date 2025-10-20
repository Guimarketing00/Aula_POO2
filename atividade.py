#  ATIVIDADE 1
numeros = ['1', '2', '3', '4', '5']
print (numeros)

#  ATIVIDADE 2

index =[0,4]
num1= [numeros[i] for i in index]
print(num1)
print (numeros[3]) 

# ATIVIDADE 3

numeros[2]= 100
print(numeros)

# ATIVIDADE 4 
adicionar = int(input("Adicione um número a lista:"))
numeros.append(adicionar)
print(numeros)

#  ATIVIDADE 5
numeros.pop(0)
print(numeros)