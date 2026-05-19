![Python](https://img.shields.io/badge/python-3670A0?style=for-the-badge&logo=python&logoColor=ffdd54) ![Data Analysis](https://img.shields.io/badge/Data_Analysis-Graph-blue?style=for-the-badge&logo=analytics)
# **Projeto Calculadora — Automação e Controle de Versão (EBAC)**

Este repositório foi criado para o projeto prático do Módulo 3 do curso de Analista de Dados. O objetivo principal é consolidar o uso do Git e GitHub para gerenciar diferentes versões de uma mesma ferramenta de cálculo.

O projeto conta com duas versões da nossa calculadora contínua:

1. **calculadora.sh**: Versão original estruturada em Shell Script (criada no Módulo 2).
2. **calculadora.py**: Nova versão portada para Python (Módulo 3), mantendo a mesma identidade visual e lógica de funcionamento.

## 

## **Como Executar o Script Bash (calculadora.sh)**

Para rodar a calculadora original diretamente no seu terminal Linux (ou WSL no Windows), siga estes passos:

1. Abra o terminal na pasta do projeto.

2\. Inicie a calculadora com o comando:  
./calculadora.sh

## 

   ## **Explicação do Código em Python (calculadora.py)**

   A versão em Python foi desenvolvida para replicar exatamente a experiência do script em Bash, mas aproveitando os recursos modernos da linguagem Python.

   ### **Detalhes de Funcionamento do Código:**

* **Loop Contínuo (while):** O programa roda dentro de um ciclo contínuo (while executando:). Isso permite que você faça quantas contas quiser sem precisar reabrir o arquivo toda hora. Para sair, basta digitar a opção 5.
* **Tratamento de Erros de Digitação (try/except):** Caso o usuário digite uma letra por engano nos campos numéricos, o Python captura esse erro (ValueError), exibe uma mensagem amigável e reinicia o ciclo com segurança, em vez de fechar o programa inesperadamente.
* **Verificação de Divisão por Zero:** O sistema valida se o segundo número é 0 antes de tentar realizar a divisão, exibindo um alerta de erro para evitar falhas matemáticas graves no sistema.
* **Limpeza de Tela Inteligente:** O código detecta automaticamente se você está usando Windows (cls) ou Linux/macOS (clear) para manter o visual do menu sempre limpo e organizado a cada nova operação.

