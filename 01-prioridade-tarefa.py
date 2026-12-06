# Exercício 01: Classificação de prioridade de tarefa
# Objetivo: praticar variáveis, entrada de dados e estruturas condicionais (if / elif / else)

urgencia = input("Digite a urgência (alta, media ou baixa): ").strip().lower()
impacto = input("Digite o impacto (alto ou baixo): ").strip().lower()

if urgencia == "alta" and impacto == "alto":
    prioridade = "Prioridade Crítica — Resolver imediatamente"
elif urgencia == "alta" or impacto == "alto":
    prioridade = "Prioridade Alta — Agendar para hoje"
else:
    prioridade = "Prioridade Normal — Planejar na fila"

print(f"\nResultado: {prioridade}")
