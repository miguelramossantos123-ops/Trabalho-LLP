from datetime import datetime
import menu
import menu_usuarios
import zlista_livros 
import relatorios
import usuarios 
import lista_usuarios

print("Bem-vindo ao sistema de biblioteca!")
pergunta = input("Você é usuário ou administrador? (Digite 'usuario' ou 'admin'): ")
if pergunta.lower() == "admin":
    print("Você está no modo de administrador.")
    menu.usuarios()
    zlista_livros
    usuarios
    relatorios 
    while True:
        opcao = menu.menu_inicial()

        if opcao == "1":
            zlista_livros.lista_livros()
            zlista_livros.cadastrar_livros()
        elif opcao == "2":
            lista_usuarios.usuarios()
        elif opcao == "3":
            data_atual = datetime.now()
            relatorios.gerar_relatorio(

    menu_usuarios.livros_alugados,
        data_atual.month,
        data_atual.year
    )

        break

elif pergunta.lower() == "usuario":
    print("Você está no modo de usuário.")
    menu_usuarios.usuarios2()
    menu_usuarios.menu_iniciais()


else:
    print("Opção inválida.")
    