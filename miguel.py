#variáveis para armazenar os dados e informações inseridas(nosso baú)
todos_alunos = []
media_alunos = []
status_alunos = []
#variável sentinela para resetar o nosso programa
continuar = "S"

#loop para cadastrar varios alunos
while continuar == "S":
    soma_notas = 0
    nome = input("Qual é o nome do aluno(a)🧑🏻‍🎓: ").capitalize()
    #tag para adicionar a informação colhida em "nome", na nossa variável baú
    todos_alunos.append(nome)
    print("~" * 50)
    
    #laço de repetição para fazer o registro das 4 notas, perguntando uma por uma
    for contador in range(1,5):
        nota = float(input(f"Qual é a {contador} nota do(a) {nome}: "))
        #esse += serve para pegar uma nota e adicionar junto com as demais notas (no nosso caso são 4 notas para cada aluno), para calcularmos a média das 4 notas e não só de uma
        soma_notas += nota
    print("~" * 50)
    media = soma_notas/4
    print(f"A média do(a){nome} foi de: {media}")
    #tag para adicionar a informação colhida "média", na nossa variável baú
    media_alunos.append(media)
    print("~" * 50)

    #estrutura de condição, para intercalar entre opções
    if media >=6:
        status = ("APROVADO(A)")
        print("-> APROVADO(A) 🎉✨")
    else:
        status = ("REPROVADO(A)")
        print("-> REPROVADO(A) 🤕🥺")
    #tag para adicionar a informação colhida "status", na nossa variável baú
    status_alunos.append(status)

    print("~" * 50)

    #variável continuar para perguntar se o usuário deseja adicionar novos alunos
    continuar = input("Deseja continuar a calcular as médias? Digite S/N.\n").upper()
    print("~" * 50)
  
if continuar == "N":
    print("RELATÓRIO FINAL!!!:\n")
else:
    continuar = input("Aceitamos apenas 'S/N', por favor tente novamente:").upper()

    if "N" in continuar:
         print("RELATÓRIO FINAL!!!:\n")
    
    #laço de repetição para mostrar o relatório final com todos os alunos e suas respectivas informações
    for relatorio in range(len(todos_alunos)):
        print(f"Aluno👨‍🎓: {todos_alunos[relatorio]}")
        print(f"Média🔰: {media_alunos[relatorio]}")
        print(f"Status🚀: {status_alunos[relatorio]}\n")
    print("~" * 50)

procurar_nome = input("Você deseja saber a nota de um aluno expecífico?: Digite S/N\n").upper()

print("~" * 50)


if "S" in procurar_nome:
    nome_desejado = input("Qual o nome da pessoa desejada? ").capitalize()

#laço de repetição para procurar na lista de "todos os alunos", o nome digitado no "nome desejado", e se esse nome estiver na lista, aparecer suas respectivas informações.
for desejado in range(len(todos_alunos)):
    if todos_alunos[desejado] == nome_desejado:
        print("~" * 50)
        print(f"ENCONTRADO!!!\n")
        print(f"Aluno👨‍🎓: {todos_alunos[desejado]}")
        print(f"Média🔰: {media_alunos[desejado]}")
        print(f"Status🚀: {status_alunos[desejado]}\n")
        break
else:
    print("Aluno NÃO ENCONTRADO‼️💢💥")
    
print("~" * 50)