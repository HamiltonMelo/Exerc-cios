# Elabore um programa que receba o nome e último
# sobrenome de uma pessoa e crie um e-mail institucional
# no formato nome.ultimosobrenome@empresa.com

nome = input("Escreva seu Primeiro nome:").strip().lower()
sobrenome = input("Escreva seu ultimo nome:").strip().lower()

email = f"{nome}.{sobrenome}@empresa.com"

print(email)

