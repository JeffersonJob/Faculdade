# Sistema simples de gestão de notas em Python

# Função para cadastrar notas
def cadastrar_notas():
    notas = []
    while len(notas) < 4:  # limite de 4 notas
        nota = float(input(f"Digite a {len(notas)+1}ª nota do aluno (ou -1 para encerrar): "))
        if nota == -1:
            break
        notas.append(nota)
    return notas

# Função para calcular média
def calcular_media(notas):
    if len(notas) == 0:
        return 0
    return sum(notas) / len(notas) # Calcula a média das notas

# Função para determinar situação do aluno
def situacao(media):
    if media >= 7:
        return "Aprovado"
    else:
        return "Reprovado"

# Função para exibir relatório final
def relatorio(notas, media, status):
    print("\n===== RELATÓRIO FINAL =====")
    print("Notas inseridas:", notas)
    print(f"Média: {media:.2f}")
    print("Situação:", status)

# Programa principal
def main():
    print("=== SISTEMA DE GESTÃO DE NOTAS ===")
    notas = cadastrar_notas()
    media = calcular_media(notas)
    status = situacao(media)
    relatorio(notas, media, status)

# Executando o programa
main() # Chama a função principal para iniciar o programa
