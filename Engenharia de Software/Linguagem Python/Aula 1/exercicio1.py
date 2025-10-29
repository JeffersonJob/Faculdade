quantIngresso = 38

idade = int(input("Digite sua idade: "))
if idade < 12:
    print("RECOMENDADO FILME 1")
elif idade < 18 and idade >= 12:
    print("RECOMENDADO FILME 2")
else:
    print("RECOMENDADO FILME 3")

ingressos = int(input("Quantos ingressos você deseja: "))
if ingressos > quantIngresso:
    print("Não temos ingressos suficientes")
    print(f"Temos apenas {quantIngresso} ingressos")
else:
    print(f"Total a pagar: R$ {ingressos * 15}")
