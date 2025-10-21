# Elabore um programa onde o usuário digite uma frase com 3 palavras entre
# colchetes. Imprima apenas essas palavras.

import re

frase = input("Digite tres palavras entre colchetes:")

palavra = re.findall(r'\[(.*?)\]', frase)

print("Palavras entre colchetes")
for p in palavra:
    print(p)