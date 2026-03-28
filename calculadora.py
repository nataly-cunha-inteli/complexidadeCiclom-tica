"""
Calculadora simples que realiza operações básicas
"""


def calculadora():
    """
    Solicita dois números e realiza operação escolhida pelo usuário
    """
    print("=== CALCULADORA ===")

    # Solicitar os números com tratamento de erro
    try:
        numero1 = float(input("Digite o primeiro número: "))
        numero2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("\nErro: Por favor, digite apenas valores numéricos!")
        return

    # Solicitar a operação
    print("\nEscolha a operação:")
    print("1 - SOMA")
    print("2 - SUBTRAÇÃO")
    print("3 - MULTIPLICAÇÃO")
    print("4 - DIVISÃO")
    operacao = input("\nDigite o número da operação desejada (1-4): ")

    # Realizar a operação
    if operacao == "1":
        resultado = numero1 + numero2
        print(f"\nResultado: {numero1} + {numero2} = {resultado}")
    elif operacao == "2":
        resultado = numero1 - numero2
        print(f"\nResultado: {numero1} - {numero2} = {resultado}")
    elif operacao == "3":
        resultado = numero1 * numero2
        print(f"\nResultado: {numero1} × {numero2} = {resultado}")
    elif operacao == "4":
        if numero2 != 0:
            resultado = numero1 / numero2
            print(f"\nResultado: {numero1} ÷ {numero2} = {resultado}")
        else:
            print("\nErro: Divisão por zero não é permitida!")
    else:
        print("\nOperação inválida! Por favor, escolha uma opção de 1 a 4.")


if __name__ == "__main__":
    calculadora()
