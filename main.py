# Pedimos o nome apenas dentro do loop para ele atualizar a cada rodada
for i in range(3):
    # AGORA o valor digitado substitui o antigo na variável 'nome'
    nome = input("Digite seu nome aqui: ")
    
    if nome == "Rafael":
        print("Rafael e Aurudo")
    elif nome == "gabriel":
        print("super gay")
    elif nome == "Douglas":
        print("Douglas e o mais Aurudo")