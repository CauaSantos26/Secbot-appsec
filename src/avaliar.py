"""
Script de avaliação automática do SecBot.

Lê data/duvidas_atendimento.csv (histórico mockado de dúvidas de devs) e
verifica se o SecBot recupera o item OWASP correto para cada pergunta,
calculando a taxa de acerto.

Uso:
    python src/avaliar.py
"""

import csv
import os

from app import BASE_DIR, KNOWLEDGE_BASE_PATH, carregar_base, buscar_item_relevante

CSV_PATH = os.path.join(BASE_DIR, "data", "duvidas_atendimento.csv")


def avaliar():
    base = carregar_base(KNOWLEDGE_BASE_PATH)

    total = 0
    acertos = 0

    with open(CSV_PATH, "r", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            total += 1
            pergunta = linha["pergunta"]
            esperado = linha["vulnerabilidade_relacionada"]

            item = buscar_item_relevante(pergunta, base)
            obtido = item["id"] if item else None

            correto = obtido == esperado
            acertos += int(correto)

            status = "OK " if correto else "ERRO"
            print(f"[{status}] Pergunta: {pergunta}")
            print(f"        Esperado: {esperado} | Obtido: {obtido}\n")

    taxa = (acertos / total * 100) if total else 0
    print("=" * 50)
    print(f"Resultado: {acertos}/{total} corretas ({taxa:.1f}%)")


if __name__ == "__main__":
    avaliar()
