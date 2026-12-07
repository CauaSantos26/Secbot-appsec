"""
SecBot - Assistente Virtual de AppSec para Desenvolvedores
============================================================

Aplicação de linha de comando em Python puro (sem frameworks externos).

Como funciona:
1. Carrega a base de conhecimento (data/owasp_top10.json).
2. Recebe uma pergunta do usuário via input().
3. Faz uma busca por palavra-chave nos campos da base (recuperação).
4. Monta uma resposta estruturada SOMENTE com base no item recuperado.
5. Se nenhum item tiver relevância suficiente, informa a limitação em vez
   de inventar uma resposta (anti-alucinação).

Uso:
    python src/app.py
"""

import json
import os
import re

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KNOWLEDGE_BASE_PATH = os.path.join(BASE_DIR, "data", "owasp_top10.json")

# Abaixo de quantas "palavras em comum" consideramos a pergunta fora da base.
SCORE_MINIMO = 1


def carregar_base(caminho: str) -> list:
    """Carrega a base de conhecimento a partir do arquivo JSON."""
    with open(caminho, "r", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    return dados["vulnerabilidades"]


def tokenizar(texto: str) -> set:
    """Quebra um texto em um conjunto de palavras normalizadas (minúsculas,
    sem pontuação), usado para calcular a interseção com a pergunta."""
    texto = texto.lower()
    palavras = re.findall(r"[a-zà-ú0-9]+", texto)
    return set(palavras)


def montar_indice(item: dict) -> set:
    """Junta todos os campos textuais de um item da base em um único
    conjunto de palavras, para facilitar a busca por palavra-chave."""
    campos = [
        item.get("nome", ""),
        item.get("nome_pt", ""),
        item.get("descricao", ""),
        " ".join(item.get("causas_comuns", [])),
        " ".join(item.get("mitigacoes", [])),
        item.get("contexto_bancario", ""),
    ]
    return tokenizar(" ".join(campos))


def buscar_item_relevante(pergunta: str, base: list):
    """Retorna o item da base com maior interseção de palavras com a
    pergunta, ou None se nenhum item atingir o score mínimo."""
    palavras_pergunta = tokenizar(pergunta)
    melhor_item = None
    melhor_score = 0

    for item in base:
        palavras_item = montar_indice(item)
        score = len(palavras_pergunta & palavras_item)
        if score > melhor_score:
            melhor_score = score
            melhor_item = item

    if melhor_score < SCORE_MINIMO:
        return None
    return melhor_item


def montar_resposta(item: dict) -> str:
    """Monta uma resposta estruturada e legível a partir de um item da base.
    A resposta usa APENAS informações presentes no item (sem invenção)."""
    linhas = []
    linhas.append(f"[{item['id']}] {item['nome']} ({item['nome_pt']})")
    linhas.append("")
    linhas.append(f"O que é: {item['descricao']}")
    linhas.append("")
    linhas.append("Causas comuns:")
    for causa in item["causas_comuns"]:
        linhas.append(f"  - {causa}")
    linhas.append("")
    linhas.append("Como mitigar:")
    for mitigacao in item["mitigacoes"]:
        linhas.append(f"  - {mitigacao}")
    linhas.append("")
    linhas.append(
        "Exemplo de código INSEGURO (não copie como solução):\n"
        f"  {item['exemplo_codigo_vulneravel']}"
    )
    linhas.append("")
    linhas.append(f"Contexto bancário: {item['contexto_bancario']}")
    linhas.append("")
    linhas.append(f"(Fonte: OWASP {item['id']} — {item['nome']})")
    return "\n".join(linhas)


def responder(pergunta: str, base: list) -> str:
    """Função principal de resposta: recupera o item relevante e monta a
    resposta, ou explica a limitação se nada relevante for encontrado."""
    item = buscar_item_relevante(pergunta, base)
    if item is None:
        return (
            "Não encontrei informação suficiente na minha base de "
            "conhecimento (focada em OWASP Top 10 / AppSec) para responder "
            "isso com segurança. Recomendo consultar o time de AppSec ou a "
            "documentação oficial da OWASP para esse caso específico."
        )
    return montar_resposta(item)


def loop_conversa():
    """Loop interativo de linha de comando."""
    print("=" * 60)
    print("SecBot - Assistente de AppSec para Desenvolvedores")
    print("Digite sua dúvida sobre segurança de aplicações.")
    print("Digite 'sair' para encerrar.")
    print("=" * 60)

    base = carregar_base(KNOWLEDGE_BASE_PATH)

    while True:
        pergunta = input("\nVocê: ").strip()
        if not pergunta:
            continue
        if pergunta.lower() in {"sair", "exit", "quit"}:
            print("SecBot: Até mais! Codifique com segurança. 🔒")
            break

        resposta = responder(pergunta, base)
        print(f"\nSecBot:\n{resposta}")


if __name__ == "__main__":
    loop_conversa()
