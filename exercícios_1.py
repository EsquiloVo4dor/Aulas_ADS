idade = int(input("Digite a sua idade: "))

if idade < 18:
    responsavel = str(input("Tem autorização? (sim/não): "))
    if responsavel == "sim":
        print("Você tem permissão")
    else:
        print("Você não tem permissão")
else:
    print("Você tem permissão")
    

