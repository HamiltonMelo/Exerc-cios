# Elabore um programa que identifique se
# uma string é um palíndromo ou não.

texto = input("Digite uma frase:")

limpar_texto = texto.replace(" ", "").lower()

if limpar_texto == limpar_texto[::-1]:
    print(" É um Palindromo!")
else:
    print(" Não é um Palindromo")