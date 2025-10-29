class pessoa: # Classe Pessoa
    def __init__(self, nome, idade, genero): # Construtor da Classe. __init_ é um método especial em Python que é chamado quando um objeto da classe é criado. Ele inicializa os atributos do objeto. self é uma referência ao próprio objeto. 
        self.nome = nome
        self.idade = idade
        self.genero = genero

    def aniversario(self): # Método Aniversário
        self.idade += 1 # Incrementa a idade em 1
        print(f"Feliz aniversário, {self.nome}! Agora você tem {self.idade} anos.")

    def apresentar(self): # Método Apresentar
        print(f"Olá, meu nome é {self.nome} e eu tenho {self.idade} anos.")

# Exemplo de uso da classe
p1 = pessoa("Ana", 25, "Feminino") # Cria um objeto da classe pessoa
p1.apresentar() # Chama o método apresentar
p1.aniversario() # Chama o método aniversario
p1.apresentar() # Chama o método apresentar novamente para mostrar a idade atualizada


class animal: # Classe Animal
    def __init__(self, nome,): # Construtor da Classe
        self.nome = nome
        
    def fazer_som(self, som): # Método Fazer Som
        pass
class cachorro(animal): # Classe Cachorro que herda da classe Animal
    def fazer_som(self): # Método Fazer Som
        return "Au Au" # Som do cachorro
class gato(animal): # Classe Gato que herda da classe Animal
    def fazer_som(self): # Método Fazer Som
        return "Miau" # Som do gato
# Exemplo de uso das classes
cachorro1 = cachorro("Rex") # Cria um objeto da classe cachorro
gato1 = gato("Mimi") # Cria um objeto da classe gato

print(f"O cachorro {cachorro1.nome} faz: {cachorro1.fazer_som()}") # Chama o método fazer_som do cachorro
print(f"O gato {gato1.nome} faz: {gato1.fazer_som()}") # Chama o método fazer_som do gato