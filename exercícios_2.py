renda = float(input("Digite sua renda: "))
nomeLimpo = str(input("Seu nome está limpo (sim/não): "))

if renda >= 3500 and nomeLimpo == "sim":
    print("Crédito aprovado")
elif renda >= 2500 and nomeLimpo == "sim":
    print("Crédito aprovado parcialmente")
else:
    print("Crédito negado")