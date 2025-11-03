with open('exame.txt', 'r') as arquivo:
    linha = arquivo.read()
    alunos = linha.split(';')
    for aluno in alunos:
        if aluno.strip() == '':
            continue  # pula alunos vazios

        lista = aluno.split(',')
        nota_exame = input(f'Informe a nota de exame do aluno {lista[0]}: ')
        media = (float(nota_exame) + float(lista[1])) / 2

        if media >= 5:
            with open('aprovados.txt', 'a') as aprovados:
                aprovados.write(f'{lista[0]};')
        else:
            with open('reprovados.txt', 'a') as reprovados:
                reprovados.write(f'{lista[0]};')
