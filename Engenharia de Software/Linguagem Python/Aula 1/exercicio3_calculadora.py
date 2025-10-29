sair = ' '
while sair.lower() != 's':
    preco = float(input("Qual o valor do produto? R$"))
    desc = float(input("Qual desconto em % você deseja? "))

    if desc < 0 or desc > 100:
        print("Desconto inválido")
    elif desc >= 95:
        print("Desconto muito alto")
    else:
        porcentagem = (desc * preco) / 100
        result = preco - porcentagem 

        print(f"O valor ficou {result}")

    sair = input("Deseja sair? (s/n) ")
