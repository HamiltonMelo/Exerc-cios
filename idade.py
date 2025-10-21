# Elabore um programa para que o usuário digite sua
# idade e mostre o tipo da variável antes e depois da
# conversão.

idade = input("Digite sua idade:")
print("Sua idade antes da conversao é:", type(idade))

idade = int(idade)


print("Sua idade depois da conversao e:", type(idade))

print(f"Sua idade é:{idade} anos.")



