"""
PROJETO EBAC - MÓDULO 3
Arquivo: calculadora.py
Descrição: Versão em Python baseado no script calculadora.sh do Módulo 2.
"""

import os

def calculadora():
    """
    Executa uma calculadora interativa via terminal.
     
    O método renderiza um menu de opções para o usuário, permitindo
    escolher operações aritméticas básicas (soma, subtração, multiplicação, divisão).
    Gerencia entradas do usuário e trata exceções como divisões por zero.
    """
    executando = True
     
    while executando:
        # Limpa o terminal antes de cada ciclo para manter o visual limpo
        os.system('cls' if os.name == 'nt' else 'clear')
        
        print("\n--- CALCULADORA EBAC ---")
        print("Escolha a operação que deseja realizar:")
        print("1 - Soma")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("5 - Sair do programa")
        print("")

        # Captura a opção digitada pelo usuário e remove espaços extras
        operacao = input("Digite sua opção: ").strip()
        print("")

        # Se for 5, encerra na hora sem pedir números!
        if operacao == "5":
            print("Programa calculadora encerrado.")
            break

        # Validação: Se não for de 1 a 4, avisa que é inválido antes de pedir números
        if operacao not in ["1", "2", "3", "4"]:
            print("AVISO: Opção inválida.")
            print("")
            input("Pressione [ENTER] para tentar novamente.")
            continue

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
             
        if operacao == "1":
            resultado = num1 + num2
            print(f"Resultado da soma = {resultado}.")

        elif operacao == "2":
            resultado = num1 - num2
            print(f"Resultado da subtração = {resultado}.")

        elif operacao == "3":
            resultado = num1 * num2
            print(f"Resultado da multiplicação = {resultado}.")

        elif operacao == "4":
            if num2 == 0:
                print("Erro! Não é possível dividir por zero!")
            else:                
                resultado = num1 / num2
                                
                if resultado.is_integer():
                    resultado = int(resultado)
                    
                print(f"Resultado da divisão: {resultado}.")
        
        # Pausa necessária para o usuário ler o resultado antes de limpar a tela no próximo loop
        print("")
        print("")
        input("Pressione [ENTER] para realizar outro cálculo.")

    print("------------------------------------------")

if __name__ == "__main__":
    calculadora()
