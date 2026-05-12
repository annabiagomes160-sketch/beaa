numero_5 = input("segundo numero")
numero_4 = input("primeiro numero")

if numero_4 > numero_5:
    print(f' {numero_5} é o maior!')
elif numero_4 < numero_5:
    print(f'{numero_4} é o maior!')
 

valor = float(input("Digite um valor: "))

if valor >= 0:
    print("O valor é positivo.")
else:
    print("O valor é negativo.") 


sexo = input("Digite F ou M: ").upper()

if sexo == "F":
    print("F - Feminino")
elif sexo == "M":
    print("M - Masculino")
else:
    print("Sexo Inválido.")


letra = input("Digite uma letra: ").lower()

if letra in "aeiou":
    print("A letra é uma vogal.")
else:
    print("A letra é uma consoante.")

nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

media = (nota1 + nota2) / 2

if media == 10:
    print("Aprovado com Distinção")
elif media >= 7:
    print("Aprovado")
else:
    print("Reprovado")

num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

maior = num1

if num2 > maior:
    maior = num2

if num3 > maior:
    maior = num3

print("O maior número é:", maior) 

# Leitura dos preços dos produtos
produto1 = float(input("Digite o preço do primeiro produto: "))
produto2 = float(input("Digite o preço do segundo produto: "))
produto3 = float(input("Digite o preço do terceiro produto: "))

# Verificando qual é o mais barato
if produto1 <= produto2 and produto1 <= produto3:
    print("Você deve comprar o primeiro produto.")
elif produto2 <= produto1 and produto2 <= produto3:
    print("Você deve comprar o segundo produto.")
else:
    print("Você deve comprar o terceiro produto.") 

    num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))
num3 = float(input("Digite o terceiro número: "))

# Colocando os números em uma lista
numeros = [num1, num2, num3]

# Ordenando em ordem decrescente
numeros.sort(reverse=True)

# Mostrando os números
print("Números em ordem decrescente:")
print(numeros)

# Pergunta o turno em que o usuário estuda
turno = input("Digite o turno que você estuda (M - Matutino / V - Vespertino / N - Noturno): ")

# Verificação do turno
if turno == "M" or turno == "m":
    print("Bom Dia!")
elif turno == "V" or turno == "v":
    print("Boa Tarde!")
elif turno == "N" or turno == "n":
    print("Boa Noite!")
else:
    print("Valor Inválido!")

    # Leitura do salário
salario = float(input("Digite o salário do colaborador: R$ "))

# Verificando o percentual de aumento
if salario <= 280:
    percentual = 20
elif salario <= 700:
    percentual = 15
elif salario <= 1500:
    percentual = 10
else:
    percentual = 5

# Cálculo do aumento
aumento = salario * (percentual / 100)

# Novo salário
novo_salario = salario + aumento

# Exibindo os resultados
print("\n--- Resultado do Reajuste ---")
print(f"Salário antes do reajuste: R$ {salario:.2f}")
print(f"Percentual aplicado: {percentual}%")
print(f"Valor do aumento: R$ {aumento:.2f}")
print(f"Novo salário: R$ {novo_salario:.2f}")


# Entrada de dados
valor_hora = float(input("Digite o valor da hora trabalhada: R$ "))
horas_trabalhadas = float(input("Digite a quantidade de horas trabalhadas no mês: "))

# Cálculo do salário bruto
salario_bruto = valor_hora * horas_trabalhadas

# Definindo o percentual do IR
if salario_bruto <= 900:
    percentual_ir = 0
elif salario_bruto <= 1500:
    percentual_ir = 5
elif salario_bruto <= 2500:
    percentual_ir = 10
else:
    percentual_ir = 20

# Cálculos dos descontos
ir = salario_bruto * (percentual_ir / 100)
inss = salario_bruto * 0.10
sindicato = salario_bruto * 0.03
fgts = salario_bruto * 0.11

# Total de descontos
total_descontos = ir + inss + sindicato

# Salário líquido
salario_liquido = salario_bruto - total_descontos

# Exibindo os resultados
print("\n------- Folha de Pagamento -------")
print(f"Salário Bruto: ({valor_hora} * {horas_trabalhadas}) : R$ {salario_bruto:.2f}")
print(f"(-) IR ({percentual_ir}%)                 : R$ {ir:.2f}")
print(f"(-) INSS (10%)                : R$ {inss:.2f}")
print(f"(-) Sindicato (3%)            : R$ {sindicato:.2f}")
print(f"FGTS (11%)                    : R$ {fgts:.2f}")
print(f"Total de descontos            : R$ {total_descontos:.2f}")
print(f"Salário Líquido               : R$ {salario_liquido:.2f}")


# Leitura do número
numero = int(input("Digite um número de 1 a 7: "))

# Verificando o dia da semana
if numero == 1:
    print("Domingo")
elif numero == 2:
    print("Segunda-feira")
elif numero == 3:
    print("Terça-feira")
elif numero == 4:
    print("Quarta-feira")
elif numero == 5:
    print("Quinta-feira")
elif numero == 6:
    print("Sexta-feira")
elif numero == 7:
    print("Sábado")
else:
    print("Valor inválido!")
 
# Leitura das notas
nota1 = float(input("Digite a primeira nota: "))
nota2 = float(input("Digite a segunda nota: "))

# Cálculo da média
media = (nota1 + nota2) / 2

# Verificando o conceito
if media >= 9 and media <= 10:
    conceito = "A"
elif media >= 7.5:
    conceito = "B"
elif media >= 6:
    conceito = "C"
elif media >= 4:
    conceito = "D"
else:
    conceito = "E"


# Verificando aprovação
if conceito == "A" or conceito == "B" or conceito == "C":
    situacao = "APROVADO"
else:
    situacao = "REPROVADO"

# Exibindo os resultados
print("\n------ Resultado ------")
print(f"Primeira nota: {nota1}")
print(f"Segunda nota: {nota2}")
print(f"Média: {media:.2f}")
print(f"Conceito: {conceito}")
print(f"Situação: {situacao}")

# Leitura dos lados do triângulo
lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

# Verificando se os lados formam um triângulo
if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):

    print("Os valores formam um triângulo.")

    # Verificando o tipo do triângulo
    if lado1 == lado2 == lado3:
        print("Triângulo Equilátero.")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triângulo Isósceles.")
    else:
        print("Triângulo Escaleno.")

else:
    print("Os valores NÃO formam um triângulo.")

    # Leitura dos lados do triângulo
lado1 = float(input("Digite o primeiro lado: "))
lado2 = float(input("Digite o segundo lado: "))
lado3 = float(input("Digite o terceiro lado: "))

# Verificando se os lados formam um triângulo
if (lado1 + lado2 > lado3) and (lado1 + lado3 > lado2) and (lado2 + lado3 > lado1):

    print("Os valores formam um triângulo.")

    # Verificando o tipo do triângulo
    if lado1 == lado2 == lado3:
        print("Triângulo Equilátero.")
    elif lado1 == lado2 or lado1 == lado3 or lado2 == lado3:
        print("Triângulo Isósceles.")
    else:
        print("Triângulo Escaleno.")

else:
    print("Os valores NÃO formam um triângulo.")

    # Leitura do ano
ano = int(input("Digite um ano: "))

# Verificando se o ano é bissexto
if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0):
    print(f"{ano} é um ano bissexto.")
else:
    print(f"{ano} não é um ano bissexto.")