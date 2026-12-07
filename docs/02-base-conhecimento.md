# 02 · Base de Conhecimento

## Arquivos

| Arquivo                        | Formato | Descrição                                                                 |
| ------------------------------- | ------- | -------------------------------------------------------------------------- |
| `data/owasp_top10.json`         | JSON    | Base principal: vulnerabilidades OWASP, causas, mitigações e exemplos      |
| `data/duvidas_atendimento.csv`  | CSV     | Histórico mockado de dúvidas de devs, usado para avaliação (passo 5)       |

## Estrutura de `owasp_top10.json`

Cada vulnerabilidade tem:

- `id`: identificador OWASP (ex: A03)
- `nome` / `nome_pt`: nome em inglês e português
- `descricao`: explicação da vulnerabilidade
- `causas_comuns`: lista de causas típicas
- `mitigacoes`: lista de práticas recomendadas
- `exemplo_codigo_vulneravel`: um exemplo curto e explicitamente rotulado como
  inseguro (nunca como solução)
- `contexto_bancario`: por que essa vulnerabilidade importa especificamente em
  sistemas financeiros

## Por que essa estrutura

- **Campos fixos e previsíveis** facilitam a busca por palavra-chave sem
  precisar de um banco vetorial complexo — adequado para um protótipo simples.
- **Contexto bancário dedicado** conecta a base ao domínio de interesse do
  projeto (AppSec para o setor financeiro).
- **Sem dados sensíveis**: a base é só conhecimento técnico público, então não
  há risco de vazamento de dado de cliente — resolve de forma simples o
  cuidado de "não expor dados pessoais/sensíveis".

## Expansão futura

A base pode crescer adicionando:
- Mais itens do OWASP Top 10 (A06, A08, A09, A10)
- OWASP API Security Top 10 (mais específico para back-end/APIs)
- Checklists internos de secure coding do time
