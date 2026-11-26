# Crie um algoritmo que receba a idade do usuário se o usuário tiver 18 anos ou mais ele pode fazer a carteira de motorista AB, caso a sua
#idade for maior ou igual a 21 anos mostre que ele pode fazer a carteira
#AB e D, senão ele ainda não tem idade suficiente.

idade = int(input("Digite sua idade: "))

if idade >= 21:
    print("Você já pode tirar a carteira de motorista AB e D, parabéns!")
elif idade >= 18:
    print("Você pode tirar a carteira de motorista AB, parabéns!")
else:
    print("Você não pode tirar sua carteira de motorista ainda, aguarde mais pouco ;)")
