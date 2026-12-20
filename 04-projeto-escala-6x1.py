# Projeto 04: Simulador e validador de escala para 150 colaboradores
# Parâmetros configuráveis (ajustáveis conforme fase de transição ou convenção)

TOTAL_FUNCIONARIOS = 150
LIMITE_DIARIO_HORAS = 8
LIMITE_SEMANAL_HORAS = 42
FOLGAS_POR_SEMANA = 2
DIAS_SEMANA = ["Seg", "Ter", "Qua", "Qui", "Sex", "Sab", "Dom"]
TURNOS = ["Manha", "Tarde", "Noite"]

# IDs dos colaboradores em férias na semana simulada
FUNCIONARIOS_EM_FERIAS = {
    "FUNC-003",
    "FUNC-015",
    "FUNC-042",
    "FUNC-108",
}


def gerar_funcionarios(total):
    funcionarios = []
    for i in range(1, total + 1):
        turno = TURNOS[(i - 1) % len(TURNOS)]
        funcionarios.append({"id": f"FUNC-{i:03d}", "turno": turno})
    return funcionarios


def montar_escala(funcionarios):
    pares_folga = [
        ("Sab", "Dom"),
        ("Dom", "Seg"),
        ("Seg", "Ter"),
        ("Ter", "Qua"),
        ("Qua", "Qui"),
        ("Qui", "Sex"),
        ("Sex", "Sab"),
    ]

    escala = []
    indice_ativo = 0

    for func in funcionarios:
        if func["id"] in FUNCIONARIOS_EM_FERIAS:
            escala.append({
                "id": func["id"],
                "turno": func["turno"],
                "status": "FERIAS",
                "folgas": (),
                "dias_trabalho": [],
                "horas_semana": 0,
            })
            continue

        folga_1, folga_2 = pares_folga[indice_ativo % len(pares_folga)]
        indice_ativo += 1

        dias_trabalho = [d for d in DIAS_SEMANA if d not in (folga_1, folga_2)]
        horas_semana = len(dias_trabalho) * LIMITE_DIARIO_HORAS

        escala.append({
            "id": func["id"],
            "turno": func["turno"],
            "status": "ATIVO",
            "folgas": (folga_1, folga_2),
            "dias_trabalho": dias_trabalho,
            "horas_semana": horas_semana,
        })

    return escala


def validar_escala(escala):
    inconsistencias = []
    for registro in escala:
        if registro["status"] == "FERIAS":
            continue

        qtd_folgas = 7 - len(registro["dias_trabalho"])
        if qtd_folgas < FOLGAS_POR_SEMANA:
            inconsistencias.append(
                f"{registro['id']}: folgas insuficientes ({qtd_folgas})"
            )
        if registro["horas_semana"] > LIMITE_SEMANAL_HORAS:
            inconsistencias.append(
                f"{registro['id']}: excede limite ({registro['horas_semana']}h > {LIMITE_SEMANAL_HORAS}h)"
            )
    return inconsistencias


def resumo_cobertura(escala):
    em_ferias = sum(1 for r in escala if r["status"] == "FERIAS")
    ativos = len(escala) - em_ferias

    print(f"=== Resumo Geral: {ativos} ativos | {em_ferias} em ferias ===")
    print("=== Cobertura diaria ===")
    for dia in DIAS_SEMANA:
        trabalhando = sum(
            1 for r in escala if r["status"] == "ATIVO" and dia in r["dias_trabalho"]
        )
        folga = sum(
            1 for r in escala if r["status"] == "ATIVO" and dia not in r["dias_trabalho"]
        )
        print(f"{dia}: {trabalhando} trabalhando | {folga} de folga | {em_ferias} de ferias")


if __name__ == "__main__":
    funcionarios = gerar_funcionarios(TOTAL_FUNCIONARIOS)
    escala = montar_escala(funcionarios)
    problemas = validar_escala(escala)

    resumo_cobertura(escala)
    print(f"\nTotal de registos validados: {len(escala)}")
    print(f"Inconsistencias encontradas: {len(problemas)}")
    for p in problemas[:10]:
        print(" -", p)

    print("\nAmostra dos 5 primeiros colaboradores:")
    for r in escala[:5]:
        print(
            f"{r['id']} | {r['turno']} | {r['status']} | Folgas: {r['folgas']} | Carga: {r['horas_semana']}h"
        )
