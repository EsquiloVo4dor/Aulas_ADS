#Faça um algoritmo que receba o nome do mês (string) e mostre o numero correspondente ao mês solicitado. Lembre de validar caso o usuário use um mês invalido.

mes = str(input("Digite um mês: ")).lower()

if mes == "janeiro":
    print("Mês: ", 1)
elif mes == "fevereiro":
    print("Mês: ", 2)
elif  mes == "março":
    print("Mês: ", 3)
elif mes == "abril":
    print("Mês: ", 4)
elif mes == "maio":
    print("Mês: ", 5)
elif mes == "junho":
    print("Mês: ", 6)
elif mes == "julho":
    print("Mês: ", 7)
elif mes == "agosto":
    print("Mês: ", 8)
elif mes == "setembro":
    print("Mês: ", 9)
elif mes == "outubro":
    print("Mês: ", 10)
elif mes == "novembro":
    print("Mês: ", 11)
elif mes == "dezembro":
    print("Mês: ", 12)
else:
    print("Valor inválido")

