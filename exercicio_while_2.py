#Crie um algoritmo que solicite um numero, e depois exiba a tabuada desse numero.

valor = int(input("Digite uma valor: "))

for tabuada in range(1,11):
    print(valor,"x", tabuada, "=", valor * tabuada)