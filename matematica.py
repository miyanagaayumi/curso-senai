# adicao = 1 + 1
# sub = 2 - 1
# multi = 3 * 2
# divisao = 10 / 2
# media = (70 + 80 + 90) / 3
# elevar_ao_quadrado = 2 ** 8
# raiz_quadrada = 25 ** 0.5

#desafio

escolha = int(input("digite sua escolha: "))

if escolha == 1:
    n1 = int(input("digite o n1: "))
    n2 = int(input("digite o n2: "))
    adicao = n1 + n2
    print("resultado:", adicao)

elif escolha == 2:
    n3 = int(input("digite o n3: "))
    n4 = int(input("digite o n4: "))
    sub = n3 - n4
    print("resultado:", sub)

elif escolha == 3:
    n5 = int(input("digite o n5: "))
    n6 = int(input("digite o n6: "))
    multi = n5 * n6
    print("resultado:", multi)

elif escolha == 4:
    n7 = int(input("digite o n7: "))
    n8 = int(input("digite o n8: "))
    divisao = n7 / n8
    print("resultado:", divisao)

elif escolha == 5:
    n9 = int(input("digite o n9: "))
    n10 = int(input("digite o n10: ")) 
    n11 = int(input("digite o n11: "))
    n12 = int(input("digite o n12: "))
    media = (n9 + n10 + n11) / n12
    print("resultado:", media)

elif escolha == 6:
    n13 = int(input("digite o n13: "))
    n14 = int(input("digite o n14: "))
    elevar_ao_quadrado = n13 ** n14
    print("resultado:", elevar_ao_quadrado)