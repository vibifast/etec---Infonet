while True:
    nome = input("Digite o nome :")
    vezes = int(input("Digite numero de repetições :"))
    n = 1
    while n <= vezes:
        print(nome, "exibido", n, "vezes")
        n = n + 1
    opcao = input("Digite x para sair: ")
    if opcao == "x": 
        break
