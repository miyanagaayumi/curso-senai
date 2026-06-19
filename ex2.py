nome_aluno = input("digite o nome do aluno: ")
turma_aluno = input("digite a sua turma: ")
materia = input("digite a materia: ")
professor = input("digite o nome do professor: ")
nota1 = float(input("digite a primeira nota: "))
nota2 = float(input("digite a segunda nota: "))
nota3 = float(input("digite a terceira nota: "))

media = (nota1 + nota2 + nota3) / 3

print(f"nome: {nome_aluno}")
print(f"turma: {turma_aluno}")
print(f"materia: {materia}")
print(f"professor: {professor}")
print(f"nota1: {nota1}")
print(f"nota2: {nota2}")
print(f"nota3: {nota3}")
print(f"media: {media}")
