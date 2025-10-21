# Elabore um programa que solicite ao usuário as seguintes
# informações: Nome completo, Idade e Telefone e exiba as
# informações formatadas de maneira organizada.

nome = input("Informe seu nome completo:")
idade = int(input("Informa a sua idade:"))
telefone = input("Informe seu telefone:")

telefone_formatado = f"({telefone[:2]}{telefone[2:7]}-{telefone[7:]})"

print("--Informações Formatadas--")

print(f"Nome Completo: {nome}")
print(f"Idade: {idade}")
print(f"Telefone: {telefone_formatado}")