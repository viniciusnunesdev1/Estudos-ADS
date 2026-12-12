# Exercício 02: Controle de jornada e regra de pausa
# Objetivo: praticar conversão numérica (float), operadores relacionais e regras de limite

horas_trabalhadas = float(input("Quantas horas seguidas você trabalhou hoje? "))
horas_sem_pausa = float(input("Há quantas horas foi sua última pausa? "))

if horas_trabalhadas > 8 or horas_sem_pausa > 4:
    status = "Alerta: Pausa obrigatória ou limite de jornada atingido!"
elif horas_trabalhadas >= 6:
    status = "Atenção: Próximo do limite do turno."
else:
    status = "Turno regular: operação normal."

print(f"\nStatus da operação: {status}")
