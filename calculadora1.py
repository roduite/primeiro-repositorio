#!/bin/bash
# Projeto: Calculadora Simples em Bash
# DescriÃ§Ã£o: Permite realizar operaÃ§Ãµes matemÃ¡ticas bÃ¡sicas de forma interativa.

clear
echo "========================================="
echo "       CALCULADORA INTERATIVA BASH       "
echo "========================================="
echo ""

while true; do
    echo "Escolha uma operaÃ§Ã£o:"
    echo "1) Soma (+)"
    echo "2) SubtraÃ§Ã£o (-)"
    echo "3) MultiplicaÃ§Ã£o (*)"
    echo "4) DivisÃ£o (/)"
    echo "5) Sair"
    echo "-----------------------------------------"
    read -p "OpÃ§Ã£o (1-5): " opcao

    if [ "$opcao" -eq 5 ]; then
        echo "Saindo... Obrigado por usar a calculadora!"
        break
    fi

    # ValidaÃ§Ã£o de entrada para opÃ§Ãµes de 1 a 4
    if [[ ! "$opcao" =~ ^[1-4]$ ]]; then
        echo "OpÃ§Ã£o invÃ¡lida! Tente novamente."
        echo "-----------------------------------------"
        continue
    fi

    read -p "Digite o primeiro nÃºmero: " num1
    read -p "Digite o segundo nÃºmero: " num2

    # ValidaÃ§Ã£o simples para garantir que as entradas sÃ£o nÃºmeros
    if [[ ! "$num1" =~ ^-?[0-9]+(\.[0-9]+)?$ ]] || [[ ! "$num2" =~ ^-?[0-9]+(\.[0-9]+)?$ ]]; then
        echo "Erro: Entrada invÃ¡lida. Por favor, insira apenas nÃºmeros."
        echo "-----------------------------------------"
        continue
    fi

    case $opcao in
        1)
            resultado=$(echo "$num1 + $num2" | bc -l 2>/dev/null || echo "$((num1 + num2))")
            echo ">> Resultado: $num1 + $num2 = $resultado"
            ;;
        2)
            resultado=$(echo "$num1 - $num2" | bc -l 2>/dev/null || echo "$((num1 - num2))")
            echo ">> Resultado: $num1 - $num2 = $resultado"
            ;;
        3)
            resultado=$(echo "$num1 * $num2" | bc -l 2>/dev/null || echo "$((num1 * num2))")
            echo ">> Resultado: $num1 * $num2 = $resultado"
            ;;
        4)
            # Evita divisÃ£o por zero
            if (( $(echo "$num2 == 0" | bc -l 2>/dev/null || [ "$num2" -eq 0 ] && echo 1 || echo 0) )); then
                echo "Erro: DivisÃ£o por zero nÃ£o Ã© permitida!"
            else
                resultado=$(echo "scale=2; $num1 / $num2" | bc -l 2>/dev/null || echo "$((num1 / num2))")
                echo ">> Resultado: $num1 / $num2 = $resultado"
            fi
            ;;
    esac
    echo "-----------------------------------------"
    echo ""
done
