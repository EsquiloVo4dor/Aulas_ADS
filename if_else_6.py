# Faça um algoritmo que receba o preço de um item, e a forma de pagamento. Calcule o valor final do item seguindo as condições abaixo:
#Pagamento A vista – 12% de desconto • Em até 3x – Preço normal S/juros • Mais de 3x – 15% de Juros

preco = float(input("Digite o preço do item: "))

forma_pagamento = str(input("Digite a forma de pagamento: "))

if forma_pagamento == "A vista":
    print("O valor final é: ", preco + (preco * 0.12))
elif forma_pagamento == "Até 3x":
    print("O valor final é: ", preco / 3, ", por mês")
elif forma_pagamento == "Mais de 3x":
    print("O valor final é: ", preco + (preco * 0.15) ", por mês")
else:
    print("Valor inválido")