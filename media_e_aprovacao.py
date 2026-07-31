nota1 = float(input("digite a sua nota: "))
nota2 = float(input("digite a sua nota: "))
nota3 = float(input("digite a sua nota: "))

media = (nota1 + nota2 + nota3) / 3

print("media:", media)

if media >= 7.0:
    print("aprovado")
elif media <= 5.0 and media > 6.9:
    print("recuperação")
else:
    print("reprovado")
