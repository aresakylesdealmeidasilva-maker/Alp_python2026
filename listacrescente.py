def ordem(lista):
    for i in range(len(lista)):
        for l in range(len(lista) - 1):
            if lista[l] > lista[l+1]:
lista[l], lista[l+1] = lista[l+1], lista[l]

lista = []

while True:
    num = int(input("Digite o número que você deseja adicionar na lista:"))
    lista.append(num)
    
    ordem(lista)

    repetir = input("Você deseja adicionar mais um número (s/n):").lower()
    if repetir == "s":
        continue
    elif repetir == "n":
        print(lista)
        break
    else:input("Opção inválida! ENTER para tentar novamente...")
        print("\033c", end="")
        continue