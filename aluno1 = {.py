aluno1 = {
"nome": "Gabriel", "idade": 19, "curso": "Programação"
}
aluno2 = {
"nome": "Bruno", "idade": 22, "curso": "Medicina"
}
aluno3 = {
"nome": "Carla", "idade": 20, "curso": "Direito"
}
alunos = [aluno1, aluno2, aluno3]


# lambda é usada para especificar que será ordenado de acordo com valor da chave "idade" nesse

alunos = sorted(alunos, key=lambda a: a["idade"])

print("Alunos ordenados por idade:")
print(f"{'Nome':<10} {'Idade':<7} {'Curso':<15}")
for aluno in alunos:
    print(f"{aluno['nome']:<10} {aluno['idade']:<7} {aluno['curso']:<15}")