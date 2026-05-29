print("Questao 1")
n = int(input("Digite um numero: "))

i = 1

while i <= n:
    print(i, end=" ")
    i += 1


print("\n\nQuestao 2")
n = int(input("\nDigite um numero: "))

soma = 0
i = 1

while i <= n:
    soma += i
    i += 1

print("Resultado:", soma)


print("\nQuestao 3")
n = int(input("Digite um numero: "))

i = 1

while i <= 10:
    print(n, "x", i, "=", n * i)
    i += 1


print("\nQuestao 4")
idade = -1

while idade < 0 or idade > 150:
    idade = int(input("Digite a idade: "))

print("Idade valida")


print("\nQuestao 5")
soma = 0
n = 1

while n != 0:
    n = int(input("Numero: "))
    soma += n

print("Soma:", soma)


print("\nQuestao 6")
horas = int(input("Quantas horas deseja registrar? "))

i = 1
total = 0

while i <= horas:
    prod = int(input("Producao da hora: "))
    total += prod
    i += 1

media = total / horas

print("Total:", total)
print("Media:", media)


print("\nQuestao 7")
n = int(input("Digite um numero: "))

while n >= 0:
    print(n)

    if n == 0:
        print("Lancamento!")

    n -= 1


print("\nQuestao 8")
inicio = int(input("Inicio: "))
fim = int(input("Fim: "))

while inicio <= fim:

    if inicio % 2 == 0:
        print(inicio)

    inicio += 1


print("\nQuestao 9")
op = 0

while op != 3:

    print("1 - Somar")
    print("2 - Subtrair")
    print("3 - Sair")

    op = int(input("Escolha: "))

    if op == 1:
        a = float(input("Numero 1: "))
        b = float(input("Numero 2: "))

        print("Resultado:", a + b)

    elif op == 2:
        a = float(input("Numero 1: "))
        b = float(input("Numero 2: "))

        print("Resultado:", a - b)

    elif op == 3:
        print("Saindo...")

    else:
        print("Opcao invalida")


print("\nQuestao 10")
orc = float(input("Orcamento maximo: "))

gasto = 0

while gasto <= orc:

    v = float(input("Digite um gasto: "))

    if v < 0:
        break

    gasto += v

    if gasto > orc:
        print("Orcamento excedido")
        break

print("Total gasto:", gasto)
print("Sobrou:", orc - gasto)
