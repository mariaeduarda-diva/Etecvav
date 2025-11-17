while True:
    numeros = []


    for i in range(15):
        numero = int(input("Digite um número: "))
        numeros.append(numero)

    numeros.sort()

    pares = 0
    impares = 0
    for n in numeros:
        if n % 2 == 0:
            pares = pares + 1
        else:
            impares = impares + 1

    print("Números em ordem crescente:", numeros)
    print("Quantidade de números pares:", pares)
    print("Quantidade de números ímpares:", impares)

    continuar = input("Deseja continuar?: ")
    if continuar != 's':
        print("Programa encerrado.")
        break
