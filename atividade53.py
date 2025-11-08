# Cadastre pares nome e nota (0–10) repetidamente até o usuário digitar fim no nome.
# Ao final:
# mostre a quantidade de alunos;
# a média da turma;
# o melhor e o pior aluno (nome e nota).
# Desconsidere cadastros vazios e valide notas fora do intervalo.

alunos = []

while True:
    nome = input("Nome do aluno (ou 'fim' para encerrar): ").strip()
    if nome.lower() == "fim":
        break
    if nome == "":
        print("⚠️ Nome vazio! Tente novamente.")
        continue

    try:
        nota = float(input(f"Nota de {nome}: "))
        if nota < 0 or nota > 10:
            print("⚠️ Nota inválida! Digite um valor entre 0 e 10.")
            continue
    except ValueError:
        print("⚠️ Valor inválido! Digite um número.")
        continue

    alunos.append((nome, nota))

# --- Resultados finais ---
if len(alunos) == 0:
    print("\nNenhum aluno foi cadastrado.")
else:
    qtd = len(alunos)
    media = sum(nota for _, nota in alunos) / qtd
    melhor = max(alunos, key=lambda x: x[1])
    pior = min(alunos, key=lambda x: x[1])

    print("\n--- RESULTADOS ---")
    print(f"Quantidade de alunos: {qtd}")
    print(f"Média da turma: {media:.2f}")
    print(f"Melhor aluno: {melhor[0]} (nota {melhor[1]:.1f})")
    print(f"Pior aluno: {pior[0]} (nota {pior[1]:.1f})")


