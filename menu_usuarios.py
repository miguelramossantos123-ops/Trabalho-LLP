livros = [
    {"nome": "A Metamorfose", "autor": "Franz Kafka", "disponivel": True},
    {"nome": "Crime e Castigo", "autor": "Fiódor Dostoiévski", "disponivel": True},
    {"nome": "Harry Potter e o Cálice de Fogo", "autor": "J.K. Rowling", "disponivel": True}
]

usuarios_cadastrados = []
livros_alugados = []

def usuarios():
    print("\n👤 CADASTRO DE USUÁRIOS")

    nome = input("Digite seu nome e sobrenome: ").title()
    confirmar = input(f"Você digitou '{nome}'. Está correto? (s/n): ").lower()
    while confirmar != 's':
        nome = input("Digite seu nome e sobrenome novamente: ").title()
        confirmar = input(f"Você digitou '{nome}'. Está correto? (s/n): ").lower()
        if confirmar == 's':
            break
        elif confirmar == 'n':
            continue
        else:
            print("Opção inválida! Por favor, digite 's' para sim ou 'n' para não.")
    email = input("Digite seu E-mail: ")
    confirmar_email = input(f"Você digitou '{email}'. Está correto? (s/n): ").lower()
    while confirmar_email != 's':
        email = input("Digite seu E-mail novamente: ")
        confirmar_email = input(f"Você digitou '{email}'. Está correto? (s/n): ").lower()
        if confirmar_email == 's':
            break
        elif confirmar_email == 'n':
            continue
        else:
            print("Opção inválida! Por favor, digite 's' para sim ou 'n' para não.")

    usuarios_cadastrados.append({
        "nome": nome,
        "email": email
    })

    print(f"\nPrazer, {nome}! Seu cadastro foi concluído.")
usuarios()

def menu_inicial():
    print("\n")
    print("⁔‿⁔‿⁔‿ Biblioteca Leia+ ‿⁔‿⁔‿⁔")
    print("\n")
    print("      -⫭===== Menu Inicial =====⫬-")
    print("⫼ [1] 📖 Lista de Livros")
    print("⫼ [2] 📚 Alugar Livros")
    print("⫼ [3] 📦 Devolver Livros")
    print("⫼ [4] 🔻 Sair")
    print("================================")

    opcao = input("\n—→ Digite a opção desejada: ")
    return opcao


def listar_livros():
    print("\n📖 LISTA DE LIVROS")

    for i, livro in enumerate(livros, 1):
        status = "Disponível" if livro["disponivel"] else "Alugado"
        print(f"[{i}] {livro['nome']} - {livro['autor']} ({status})")



def usuarios():
    print("\n👤 CADASTRO DE USUÁRIOS")

    nome = input("Digite seu nome e sobrenome: ").title()
    email = input("Digite seu E-mail: ")

    usuarios_cadastrados.append({
        "nome": nome,
        "email": email
    })

    print(f"\nPrazer, {nome}! Seu cadastro foi concluído.")


def alugar_livro():
    print("\n📚 ALUGUEL DE LIVROS")

    email = input("Digite seu E-mail cadastrado: ")

    usuario = None

    for pessoa in usuarios_cadastrados:
        if pessoa["email"] == email:
            usuario = pessoa
            break

    if usuario is None:
        print("Usuário não encontrado! Faça seu cadastro primeiro.")
        return usuarios()

    print("\nLivros disponíveis:")

    for i, livro in enumerate(livros, 1):
        if livro["disponivel"]:
            print(f"[{i}] {livro['nome']} - {livro['autor']}")

    escolha = input("\nDigite o número do livro que deseja alugar: ")

    if not escolha.isdigit():
        print("Opção inválida!")
        return

    indice = int(escolha) - 1

    if indice < 0 or indice >= len(livros):
        print("Livro não encontrado!")
        return

    livro = livros[indice]

    if not livro["disponivel"]:
        print("Este livro já está alugado!")
        return

    livro["disponivel"] = False

    livros_alugados.append({
        "usuario": usuario["nome"],
        "email": email,
        "livro": livro["nome"]
    })

    print(f"\nLivro '{livro['nome']}' alugado com sucesso!")
    print("Boa leitura! 📖")


def devolver_livro():
    print("\n📦 DEVOLUÇÃO DE LIVROS")

    email = input("Digite seu E-mail cadastrado: ")

    alugueis_usuario = [
        aluguel for aluguel in livros_alugados
        if aluguel["email"] == email
    ]

    if not alugueis_usuario:
        print("Você não possui livros alugados.")
        return

    print("\nSeus livros alugados:")

    for i, aluguel in enumerate(alugueis_usuario, 1):
        print(f"[{i}] {aluguel['livro']}")

    escolha = input("\nDigite o número do livro que deseja devolver: ")

    if not escolha.isdigit():
        print("Opção inválida!")
        return

    indice = int(escolha) - 1

    if indice < 0 or indice >= len(alugueis_usuario):
        print("Livro não encontrado!")
        return

    aluguel = alugueis_usuario[indice]

    for livro in livros:
        if livro["nome"] == aluguel["livro"]:
            livro["disponivel"] = True
            break

    livros_alugados.remove(aluguel)

    print("\nDevolução realizada com sucesso!")


while True:

    escolha = menu_inicial()

    if escolha == "1":
        listar_livros()

    elif escolha == "2":
        alugar_livro()

    elif escolha == "3":
        devolver_livro()

    elif escolha == "4":
        print("\nObrigado por utilizar a Biblioteca Leia+!")
        break

    else:
        print("\nOpção inválida! Tente novamente.")