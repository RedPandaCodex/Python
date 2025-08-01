#Números Positivos
#Faça um programa que leia 6 valores. Estes valores serão somente negativos ou positivos (desconsidere os valores nulos). A seguir, mostre a quantidade de valores positivos digitados.

#Entrada
#Seis valores, negativos e/ou positivos.

#Saída
#Imprima uma mensagem dizendo quantos valores positivos foram lidos.

#---------------------------------------

#Inicializa a contagem de positivos
positivos = 0

#Lê 6 valores
for _ in range(6):
    valor = float(input())
    #Verifica se o valor é positivo
    if valor > 0:
        positivos += 1

#Exibe a quantidade de valores positivos
print(f"{positivos} valores positivos")