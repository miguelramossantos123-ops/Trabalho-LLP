def usuarios():
    """
    Função para cadastrar um novo usuário administrador.
    """
    print("\n👤 CADASTRO DE ADMINISTRADOR")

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

    print(f"\nPrazer, {nome}! Seu cadastro foi concluído.")


def menu_inicial(): 
    """
    Exibe as opções do menu principal e solicita ao usuário que escolha uma opção.
    """ 
    print("\n")
    print(" ⁔‿⁔‿⁔‿⁔‿⁔‿⁔‿Biblioteca Leia+‿⁔‿⁔‿⁔‿⁔‿⁔‿⁔‿⁔")
    print("\n")
    print("      -⫭=====- Menu Inicial -=====⫬-")
    print("⫼ [1] 📖 Lista De Livros  ")
    print("⫼ [2] 👤 Usuários  ")
    print("⫼ [3] 📋 Relatório Semanal/Mensal  ")

    print("=============================================")
    opcao = input("\n —→ Digite a opção para acessá-la:  ")
    if opcao > "3":
        resposta = input("Aceitamos apenas as opções que aparecem. Deseja tentar denovo? (S/N): ").upper()
        
        if resposta == "S":
            menu_inicial()
        elif resposta == "N":
            print("Fim do programa.")

            exit()
        else:
            print("Aceitamos apenas respostas de S/N. ")
            resposta = input("Deseja tentar denovo? (S/N): ").upper() 

            if resposta == "S":
                menu_inicial()
            elif resposta == "N":
                print("Fim do programa.")
            
                exit()
            
    return opcao
