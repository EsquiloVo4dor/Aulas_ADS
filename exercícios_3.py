nota1 = int(input("Primeira nota: "))
nota2 = int(input("Segunda nota: "))
frequencia = int(input("Frequência: "))
media = (nota1 + nota2) /2

if frequencia < 75:
    print("Vc está reprovado")
else:
    if media >= 7:
         print("Vc está aprovado")
    elif media >= 3 and media < 7:
         print("Vc está em exame")
    else:
         print("Vc está reprovado")

            
