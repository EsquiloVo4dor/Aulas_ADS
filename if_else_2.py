#Desenvolva um algoritmo que faça a soma de 4 valores, e mostre se a soma é >= (maior ou igual) 100.

valor_1 = float(input("Digite o primeiro valor: "))
valor_2 = float(input("Digite o segundo valor: "))
valor_3 = float(input("Digite o terceiro valor: "))
valor_4 = float(input("Digite o quarto valor: "))

soma = valor_1 + valor_2 + valor_3 + valor_4

print(soma)

if soma >= 100:
    print("A soma é maior que 100")
else:
    print("A soma é menor que 100")