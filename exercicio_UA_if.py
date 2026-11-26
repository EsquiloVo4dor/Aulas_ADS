tipoCliente = str(input("Você é um cliente premium ou comum? (premium/comum) "))
valorCompra = float(input("Qual o valor da compra? "))
distancia_km = float(input("Qual a distância percorrida? "))
peso_kg = float(input("Qual o peso? "))

frete_basico = 15 + (distancia_km * 0.60) + (peso_kg * 1.10)
custo_combustivel = distancia_km * 0.85

if tipoCliente == "premium" and valorCompra >= 200:
    print("O frete é grátis, parabéns")
elif tipoCliente == "premium" and valorCompra < 200:
    print("O frete é somente 10 reais")
elif tipoCliente == "comum" and custo_combustivel > frete_basico:
    print(custo_combutivel)
elif tipoCliente == "comum":
    print("Esse é o valor do seu frete:", frete_basico)
else:
    print("Opção inválida, digite novamente")

