usuarios_cadastrados = []
def usuarios():
    """
        Função para cadastrar um novo usuário administrador.
        """
    print("\n👤 CADASTRO DE USUÁRIOS")

    nome = input("Digite seu nome e sobrenome: ").title()
    editar = input("Deseja editar o cadastro? (s/n): ").lower()
    while editar != 'n':
        nome = input("Digite seu nome e sobrenome novamente: ").title()
        editar = input("Deseja editar o cadastro? (s/n): ").lower()
    email = input("Digite seu E-mail: ")
    confirmar_email = input(f"Você digitou '{email}'. Está correto? (s/n): ").lower()
    while confirmar_email != 's':
        email = input("Digite seu E-mail novamente: ")
        confirmar_email = input(f"Você digitou '{email}'. Está correto? (s/n): ").lower()

    usuarios_cadastrados.append({
    "nome": nome,
    "email": email
    })

    print(f"\nCadastro do usuário {nome} foi concluído.")
