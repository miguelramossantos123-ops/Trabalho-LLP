def usuarios():
    """
        Função para cadastrar um novo usuário administrador.
        """
    email = input("--→ Digite seu E-mail:  ")
    confirmar_email = input(f"Você digitou '{email}'. Está correto? (s/n): ").lower()
    while confirmar_email != 's':
        print("Digite seu E-mail novamente.")
        email = input("--→ Digite seu E-mail:  ") 
        confirmar_email = input(f"Você digitou '{email}'. Está correto? (s/n): ").lower()

    nome = input("--→ Cadastre seu nome e sobrenome:  ").title()
    confirmar = input(f"Você digitou '{nome}'. Está correto? (s/n): ").lower()
    while confirmar != 's':
        nome = input("Digite seu nome e sobrenome novamente: ").title()
        confirmar = input(f"Você digitou '{nome}'. Está correto? (s/n): ").lower()
    print(f"Prazer! {nome}, seu cadastro está concluído, configure sua biblioteca a vontade.")
