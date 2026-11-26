
idade = int(input("Digite sua idade: "))

if idade >= 18 and idade <= 21:
    print("Ele pode fazer a CNH AB")
else:
    print("Ele não pode fazer a CNH AB")
    
if idade >= 18 or idade <= 21:
    print("Ele pode fazer a CNH AB")
else:
    print("Ele não pode fazer a CNH AB")