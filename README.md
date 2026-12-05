🧮 Calculadora Interativa em Bash

Uma calculadora simples desenvolvida em Bash Script, capaz de realizar operações matemáticas básicas por meio de um menu interativo executado diretamente no terminal.

O projeto foi criado com fins educacionais para praticar conceitos de programação em shell script, incluindo estruturas de repetição, condicionais, validação de entrada e manipulação de comandos do sistema Linux.

📋 Funcionalidades

A calculadora permite realizar as seguintes operações:

✅ Soma
✅ Subtração
✅ Multiplicação
✅ Divisão
✅ Validação de entradas numéricas
✅ Tratamento de divisão por zero
✅ Menu interativo com repetição contínua
✅ Encerramento seguro da aplicação
🛠️ Tecnologias Utilizadas
Bash Script
Shell Linux
bc (Basic Calculator) para cálculos com números decimais
📁 Estrutura do Projeto
Plain Text
calculadora1/
│
├── calculadora.sh
└── README.md
Arquivo	Descrição
calculadora.sh	Script principal contendo toda a lógica da calculadora.
README.md	Documentação do projeto.
⚙️ Como o Programa Funciona

Ao iniciar o script, o usuário visualiza um menu contendo as operações disponíveis:

Plain Text
1) Soma (+)
2) Subtração (-)
3) Multiplicação (*)
4) Divisão (/)
5) Sair

Após escolher uma opção, o programa solicita dois números para realizar o cálculo.

Exemplo:

Plain Text
Opção (1-5): 1
 
Digite o primeiro número: 10
Digite o segundo número: 5
 
>> Resultado: 10 + 5 = 15

O programa permanece em execução até que o usuário escolha a opção 5 (Sair).

🔍 Explicação do Código

O script utiliza diversos recursos importantes do Bash:

Laço de Repetição

O menu principal é executado continuamente através do comando:

Shell
while true; do

Isso mantém a calculadora funcionando até que o usuário solicite o encerramento.

Validação da Opção Escolhida

Antes de realizar qualquer cálculo, o programa verifica se a opção digitada é válida:

Shell
if [[ ! "$opcao" =~ ^[1-4]$ ]]; then

Caso o valor esteja fora das opções permitidas, uma mensagem de erro é exibida.

Validação dos Números

O script também verifica se os valores informados são realmente números:

Shell
if [[ ! "$num1" =~ ^-?[0-9]+(\.[0-9]+)?$ ]]

Essa validação aceita:

Plain Text
15
-10
3.14
0

E rejeita entradas inválidas como:

Plain Text
abc
10a
#
Estrutura de Decisão

As operações são selecionadas através do comando:

Shell
case $opcao in

Cada opção executa um bloco específico de código:

Shell
1) Soma ;;
2) Subtração ;;
3) Multiplicação ;;
4) Divisão ;;
Tratamento de Divisão por Zero

Para evitar erros matemáticos, o sistema verifica se o segundo número é igual a zero:

Shell
if (( $(echo "$num2 == 0" | bc -l) )); then

Caso isso aconteça, a operação não é realizada.
