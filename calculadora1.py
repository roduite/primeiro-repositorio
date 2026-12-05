# Projeto: Calculadora Simples em Python
# Descrição: Permite realizar operações matemáticas básicas de forma interativa.

print("=========================================")
print("      CALCULADORA INTERATIVA PYTHON      ")
print("=========================================")
print()

while True:
    print("Escolha uma operação:")
    print("1) Soma (+)")
    print("2) Subtração (-)")
    print("3) Multiplicação (*)")
    print("4) Divisão (/)")
    print("5) Sair")
    print("-----------------------------------------")

    opcao = input("Opção (1-5): ")

    if opcao == "5":
        print("Saindo... Obrigado por usar a calculadora!")
        break

    if opcao not in ["1", "2", "3", "4"]:
        print("Opção inválida! Tente novamente.")
        print("-----------------------------------------")
        continue

    try:
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Erro: Entrada inválida. Por favor, insira apenas números.")
        print("-----------------------------------------")
        continue

    if opcao == "1":
        resultado = num1 + num2
        print(f">> Resultado: {num1} + {num2} = {resultado}")

    elif opcao == "2":
        resultado = num1 - num2
        print(f">> Resultado: {num1} - {num2} = {resultado}")

    elif opcao == "3":
        resultado = num1 * num2
        print(f">> Resultado: {num1} * {num2} = {resultado}")

    elif opcao == "4":
        if num2 == 0:
            print("Erro: Divisão por zero não é permitida!")
        else:
            resultado = num1 / num2
            print(f">> Resultado: {num1} / {num2} = {resultado:.2f}")

    print("-----------------------------------------")
    print()
