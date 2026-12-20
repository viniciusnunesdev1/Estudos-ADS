# 📚 Estudos em ADS

Repositório dedicado ao registro dos meus estudos, exercícios práticos e anotações iniciais em **Análise e Desenvolvimento de Sistemas (ADS)**.

## 🎯 Objetivo deste repositório
Consolidar os fundamentos da área de TI passo a passo, documentando o que estou aprendendo e os desafios resolvidos ao longo da jornada.

## 🗂️ O que será organizado aqui
- **Lógica de Programação e Algoritmos:** exercícios de raciocínio, condições, repetições e resolução de problemas.
- **Git e GitHub:** prática de versionamento, commits claros e documentação com Markdown.
- **Próximos módulos:** fundamentos de desenvolvimento, estruturas de dados e banco de dados (SQL).

## 📌 Como acompanhar
Cada pasta ou arquivo reúne anotações e códigos simples feitos durante os estudos. O foco aqui é consistência e aprendizado contínuo.
## Registro de Evolução

### Exercício 01 — Classificação de Prioridade (`01-prioridade-tarefa.py`)
- **Regra:** Definir a prioridade de uma tarefa cruzando urgência e impacto.
- **Lógica:** Uso de `.strip().lower()` para padronizar entradas e estrutura `if / elif / else` avaliando primeiro o caso crítico.

### Exercício 02 — Controle de Jornada (`02-controle-jornada.py`)
- **Regra:** Detetar excesso de horas seguidas ou tempo elevado sem pausa.
- **Lógica:** Uso de `float()` para valores decimais e condições com `>` e `>=`.

### Exercício 03 — Checklist Operacional (`03-checklist-operacional.py`)
- **Regra:** Conferir itens obrigatórios antes do início de uma atividade e listar pendências.
- **Lógica:** Armazenamento em lista, percurso com `for` e acumulação de itens não concluídos.
- 
- ### Exercício 04 — Simulador e Validador de Escala 6x1 (`04-projeto-escala-6x1.py`)
- **Regra:** Simular o rodízio semanal de 150 colaboradores, isolar férias (`status: FERIAS`) sem quebrar o equilíbrio dos ativos e validar limites configuráveis de folgas e carga horária.
- **Lógica:** Separação de parâmetros em constantes, geração em lote, laços `for` com `continue`, validação de inconsistências e resumo de cobertura diária.

### Limitações e próximos passos
- Os parâmetros de jornada e folgas são configuráveis no próprio script; confirma sempre a legislação, decreto e convenção coletiva vigentes antes de aplicar em produção.

- ## Planilha da Escala 6x1

- **Baixar planilha (.xlsx):** [escala_6x1_150_colaboradores.xlsx](https://raw.githubusercontent.com/viniciusnunesdev1/Estudos-ADS/main/escala_6x1_150_colaboradores.xlsx)
- **Como abrir:** clique no link acima para baixar (ou abra o arquivo no repositório e use **View raw** / **Download**). Depois abra no Excel, LibreOffice Calc ou importe no Google Sheets.

