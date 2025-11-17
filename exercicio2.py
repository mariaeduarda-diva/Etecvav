numeros = []

while True: 
    while len(numeros) < 15:
        n = int(input(f"Digite o {len(numeros)+1}º número: "))
        if n in numeros:
            print("Número repetido! Digite outro número: ", end="")
        else:
            numeros.append(n)

    
    numeros.sort()

  
    maior = max(numeros)
    menor = min(numeros)
    soma = sum(numeros)
    media = soma / len(numeros)

 
    pares = 0
    impares = 0
    for n in numeros:
        if n % 2 == 0:
            pares += 1
        else:
            impares += 1


    print("\nNúmeros em ordem crescente:", numeros)
    print("Maior número:", maior)
    print("Menor número:", menor)
    print("Soma dos números:", soma)
    print("Média dos números:", round(media, 1))
    print("Quantidade de números pares:", pares)
    print("Quantidade de números ímpares:", impares)
    continuar = input("\nDeseja executar o programa novamente? (s/n): ").lower()

    if continuar != "s": 
        print("Encerrando o programa...")
        break
    else:
        numeros = []  
        