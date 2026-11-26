nome = str(input("Digite seu nome: "))
nomeProduto = str(input("Digite o nome do produto: "))
valorProduto = float(input("Digite o valor do produto: "))
parcelas = int(input("Digite a quantidade de parcelas: "))

valorCadaParcela = valorProduto / parcelas

print(valorCadaParcela)