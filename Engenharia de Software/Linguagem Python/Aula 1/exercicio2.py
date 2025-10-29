quantIngresso = 38 

while quantIngresso != 0:
    idade = int(input("Digite sua idade: "))
    
    if idade < 12:
        print("RECOMENDADO FILME 1")
    elif idade < 18:
        print("RECOMENDADO FILME 2")
    else:
        print("RECOMENDADO FILME 3")

    ingressos = int(input("Quantos ingressos você deseja (0 para sair): "))

    if ingressos == 0:
        print("Compra encerrada pelo usuário.")
        break  

    if ingressos > quantIngresso:
        print("Não temos ingressos suficientes")
        print(f"Temos apenas {quantIngresso} ingressos disponíveis")
    else:
        total = ingressos * 15
        quantIngresso -= ingressos
        print(f"Total a pagar: R$ {total}")
        print(f"Ingressos restantes: {quantIngresso}")

if quantIngresso == 0:
    print("Ingressos esgotados! Obrigado pela preferência.")
