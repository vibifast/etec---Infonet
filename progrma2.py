#aula 15/09/25
nome =  []
bairro = []
cep = []
while True :
    nome.append(input("digite o nome:"))
    bairro.append(input("digite o bairro:"))
    cep.append(input("digite o CEP"))
    continua = input("deseja continuar (s/n)? ")
    if continua == 's':
        print("digite novos dados")
    else:
        print ("fim do programa")
        break
    for n,b,c in zip(nome,bairro,cep):
        print (n,b,c)
        print ("nome:"  ,n, "bairro" ,b, "cep:" ,c)