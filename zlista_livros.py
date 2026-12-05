def lista_livros():
    """
    Exibe os livros cadastrados e permite realizar as opreações disponíveis.
    """
    print("📖 Lista De Livros")
    print("- A Metamorfose, Por Franz Kafka\n"
      "- Crime e Castigo, Por Fiódor Dostoiévski\n"
      "- Harry Potter E o Cálice De Fogo, Por J.K Rowling")
def cadastrar_livros():
        livros = input("Deseja cadastrar mais livros?: S/N ").upper()
        if livros == "S":
            print("Qual livro deseja cadastrar? \n")
            livro = input("Digite o nome do livro: ").title()
            autor = input("Digite o nome do autor: ").title()

            print("---Livro(s) Cadastrado(s)!---")
            print("📖 Lista De Livros")
            print("- A Metamorfose, Por Franz Kafka\n"
        "- Crime e Castigo, Por Fiódor Dostoiévski\n"
        "- Harry Potter E o Cálice De Fogo, Por J.K Rowling\n"
        f"- {livro}, Por {autor} ")
        resposta = input("Deseja cadastrar mais livros?: S/N ").upper()
        if resposta == "S":
            return livros 
        

    
        elif livros == "N":
            print("Todos os livros foram cadastrados com sucesso!")
            lista_livros()
            
    
        
        else:   
            print("Só aceitamos respostas de S/N.\n")
            tentar = input("Deseja tentar denovo? (S/N): ").upper()
        if tentar == "S":
            return lista_livros()
        else:
            print("Operação cancelada.")