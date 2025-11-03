with open('aprovados.txt', 'r') as arq_aprovados:
    aprovados = arq_aprovados.read().splitlines()
with open('reprovados.txt', 'r') as arq_reprovados:
    reprovados = arq_reprovados.read().splitlines()

print('--- LISTA DE ALUNOS ---')
for nome in aprovados:
    if nome.strip() != '':
        print(f'{nome} - Aprovado')

for nome in reprovados:
    if nome.strip() != '':
        print(f'{nome} - Reprovado')
