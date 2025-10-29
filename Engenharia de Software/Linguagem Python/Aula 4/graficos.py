import matplotlib.pyplot as plt

biblioteca = []
anos = []

class Livro:
    def __init__(self, titulo, autor, ano):
        self.titulo = titulo
        self.autor = autor
        self.ano = ano
    def __str__(self): # representação em string do objeto
        return f"{self.titulo} publicado em ({self.ano}) por {self.autor}"

def adicionar_livro(titulo, autor, ano):
    novoLivro = Livro(titulo, autor, ano)
    biblioteca.append(novoLivro)
    anos.append(ano)
    print(f"Livro '{titulo}' adicionado à biblioteca.")

def listar_livros():
    print("Livros na biblioteca:")
    for livro in biblioteca:
        print(livro)

adicionar_livro("1984", "George Orwell", 1949)
adicionar_livro("To Kill a Mockingbird", "Harper Lee", 1960)
adicionar_livro("The Great Gatsby", "F. Scott Fitzgerald", 1925)
adicionar_livro("One Hundred Years of Solitude", "Gabriel Garcia Marquez", 1967)
adicionar_livro("don Quixote", "Miguel de Cervantes", 1605)
    
listar_livros()

anos = list(set(anos)) # remove duplicatas
anos.sort() # ordena os anos

contagem_por_ano = [anos .count(ano) for ano in anos]

plt.plot(anos, contagem_por_ano, marker='o', linestyle='-')
plt.xlabel('Ano de Publicação')
plt.ylabel('Número de Livros Publicados')
plt.title('Número de Livros Publicados por Ano')

for i, valor in enumerate(contagem_por_ano):
    plt.text(anos[i], valor, str(valor), ha='center', va='bottom')

plt.grid(True)

plt.show()
