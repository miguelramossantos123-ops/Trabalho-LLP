print("Bem-vindo ao sistema de biblioteca!")
pergunta = input("Você é usuário ou administrador? (Digite 'usuario' ou 'admin'): ")
if pergunta.lower() == "admin":
    print("Você está no modo de administrador.")
    import menu
    import zlista_livros 
    import relatorios
    import usuarios
    import lista_usuarios

    while True:
        opcao = menu.menu_inicial()

        if opcao == "1":
            zlista_livros.lista_livros()
            zlista_livros.cadastrar_livros()
        elif opcao == "2":
            lista_usuarios.usuarios()
        elif opcao == "3":
            relatorios.relatorio()

        break

elif pergunta.lower() == "usuario":
    print("Você está no modo de usuário.")
    import menu_usuarios

else:
    print("Opção inválida.")
    