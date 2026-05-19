"""
PROJETO EBAC - MÓDULO 3
Arquivo: calculadora.py
Descrição: Versão em Python baseado no script calculadora.sh do Módulo 2.
"""

import os

def calculadora():
    executando = True
    
    while executando:
        # Limpa o terminal antes de cada ciclo para manter o visual limpo
        os.system('cls' if os.name == 'nt' else 'clear')

        print("--- CALCULADORA EBAC ---")
        print("")

        # Tratamento de erro para garantir que o utilizador digita apenas números
        try:
            num1 = int(input("Digite o primeiro número:\n"))
            print("")
            num2 = int(input("Digite o segundo número:\n"))
        except ValueError:
            print("\nErro! Por favor, digite apenas números inteiros.")
            print("")
            input("Pressione [ENTER] para tentar novamente.")
            continue

        print("")
        print("------------------------------------------")
        print("Escolha a operação que deseja realizar:")
        print("1 - Soma")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("5 - Sair do programa")
        print("")

        operacao = input()
        print("")

        # Estrutura condicional idêntica à do teu script Bash original
        if operacao == "1":
            resultado = num1 + num2
            print("")
            print(f"Resultado da soma = {resultado}.")

        elif operacao == "2":
            resultado = num1 - num2
            print("")
            print(f"Resultado da subtração = {resultado}.")

        elif operacao == "3":
            resultado = num1 * num2
            print("")
            print(f"Resultado da multiplicação = {resultado}.")

        elif operacao == "4":
            if num2 == 0:
                print("")
                print("Erro! Não é possível dividir por zero!")
            else:
                # Divisão real em Python
                resultado = num1 / num2
                
                # Se o resultado for um número inteiro (ex: 4.0), exibe de forma limpa (ex: 4)
                if resultado.is_integer():
                    resultado = int(resultado)
                    
                print("")
                print(f"Resultado da divisão: {resultado}.")

        elif operacao == "5":
            print("Programa calculadora encerrado.")
            executando = False
            break

        else:
            print("")
            print("AVISO: Opção inválida.")

        print("")
        print("")
        input("Pressione [ENTER] para realizar outro calculo.")

    print("------------------------------------------")

if __name__ == "__main__":
    calculadora()