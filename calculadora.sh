#!/bin/bash

#PROJETO EBAC - MÓDULO 2 
#script: calculadora.sh

executando=true
while [ "$executando" = true ] ; do
clear

echo "--- CALCULADORA EBAC ---"

echo""

echo "Digite o primeiro número:"
read num1

echo ""

echo "Digite o segundo número:"
read num2

echo ""
echo "------------------------------------------"

echo -n "Escolha a operação que deseja realizar:"
echo""
echo "1 - Soma"
echo "2 - Subtração"
echo "3 - Multiplicação"
echo "4 - Divisão"
echo "5 - Sair do programa"
echo ""

read operacao

echo ""

if [ $operacao -eq 1 ]; then
    resultado=$((num1+num2))
    echo""
    echo "Resultado da soma = $resultado."

elif [ $operacao -eq 2 ]; then
    resultado=$((num1-num2))
    echo""
    echo "Resultado da subtração = $resultado."

elif [ $operacao -eq 3 ]; then
    resultado=$((num1*num2))
    echo""
    echo "Resultado da multiplicação = $resultado."


elif [ $operacao -eq 4 ]; then
    if [ $num2 = 0 ]; then
      echo""
      echo "Erro! Não é possível dividir por zero!"
    else
      resultado=$((num1/num2))
      echo""
      echo "Resultado da divisão: $resultado."
    fi

elif [ "$operacao" -eq 5 ] ; then
    echo "Programa calculadora encerrado."
    executando=false
    continue # pula o restante do loop para sair imediatamente

else 
    echo ""
    echo "AVISO: Opção inválida."
fi

echo "" 

echo ""
echo "Pressione [ENTER] para realizar outro calculo."
read
done

echo "------------------------------------------"
