# Você recebeu a seguinte string de rastreamento de uma nota fiscal eletrônica:
# registro =
# "NF:BR-2025/09/03-INV-004587|Total=R$12.345,67|Status=APROVADO"
# Extraia a seguintes informações utilizando fatiamento:
# 1 - Extraia o código do país (BR).
# 2 - Pegue a data completa (2025/09/03) e, a partir dela, extraia ano, mês e dia
# separadamente.
# 3 - Extraia o número da nota (INV-004587) e mostre apenas os 3 últimos dígitos.
# 4 - Recupere o valor total (R$12.345,67).
# 5 - Capture o status (APROVADO) e mostre também ele invertido (ODAVORPA).
# 6 - Faça uma “amostragem” da data pegando um caractere a cada 2 posições.

menssagem = ("NF:BR-2025/09/03-INV-004587|Total=R$12.345,67|Status=APROVADO")

codigo_pais = (menssagem[3:5])
print("Codigo do Pais:", codigo_pais)

data = (menssagem[6:16])
print(" Data completa:", data)
ano = (data[0:4])
print("Ano:", ano)
mes = (data[5:7])
print("Mes:", mes)
dia = (data[8:10])
print("Dia:", dia)

numero_nota = (menssagem[17:27])
print("Numero da Nota:", numero_nota)
utimos_3numero = (numero_nota[-3:])
print("Ultimos tres numeros da nota:", utimos_3numero)

valor_total = (menssagem[34:45])
print("O Valor total e:", valor_total)

status = (menssagem[53:61])
status_ivetido = status[::-1]
print("O status é", status, "\n O status invertido é:", status_ivetido)

amostragem = (data[::2])
print("A amostragem é:", amostragem)