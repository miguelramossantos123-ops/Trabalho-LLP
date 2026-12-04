nome = input("Qual o seu nome? ").title()
print(f"Olá {nome}")

while True:
    altura_texto = input("Qual a sua altura? ")
    try:
        altura = float(altura_texto.replace(',', '.'))
        break
    except ValueError:
        print("Erro: digite corretamente")

print(f"Sua altura está registrada como {altura}.")

while True:
    mudar = input("Deseja mudar a altura? Sim/Não: ").strip().capitalize()
    
    if mudar == "Sim":
        while True:
            altura_texto = input("Digite a altura novamente: ")
            try:
                altura = float(altura_texto.replace(',', '.'))
                break
            except ValueError:
                print("Erro: digite corretamente")
        print(f"Olá {nome}! Sua altura foi atualizada para {altura}.")
        break
    elif mudar == "Não":
        print("Continuaremos com a altura atual.")
        print(f"Prazer {nome}, sua altura está catalogada como {altura}.")
        break
    else:
        print("Resposta inválida. Digite apenas Sim ou Não.")