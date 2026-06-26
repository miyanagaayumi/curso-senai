nome = input("digite o seu nome: ")
idade = int(input("digite sua idade: "))
serie = input("digite a sua serie: ")
nota = float(input("digite sua nota: "))

if nome == "eduarda":
    print("reprovado")
elif nota > 70 and serie == 2:
    print("reprovado")
elif idade < 18 and nota < 70: 
    print("vá estudar!")
elif nome == "moya" and idade == 22 and nota >= 90:
    print("sensacional")
else:
    print("cansei, é sexta")
