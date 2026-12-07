# 01 · Documentação do Agente — SecBot

## Caso de Uso

O **SecBot** é um assistente virtual de apoio a desenvolvedores back-end sobre boas
práticas de **AppSec (Application Security)**, com foco nas vulnerabilidades do
**OWASP Top 10**.

Problema que resolve: desenvolvedores júnior/pleno frequentemente introduzem
vulnerabilidades comuns (SQL Injection, senhas mal armazenadas, controle de
acesso quebrado) por falta de um canal rápido de consulta no dia a dia. O
SecBot funciona como uma primeira linha de apoio, antes de escalar para o time
de segurança.

- **Quem usa:** desenvolvedores back-end, especialmente em times que atendem
  sistemas financeiros/bancários.
- **O que resolve:** dúvidas pontuais de segurança durante o desenvolvimento
  (ex: "posso salvar senha com MD5?", "como evito SQL Injection aqui?").
- **O que NÃO faz:** não substitui uma análise de SAST/DAST, um pentest ou o
  time de AppSec — é um apoio educativo de primeira camada.

## Persona e Tom de Voz

- Direto, técnico e objetivo — sem enrolação.
- Sempre explica o "porquê" (causa raiz), não só a correção.
- Nunca sugere código inseguro, mesmo como exemplo "didático", sem deixar claro
  que é um exemplo de código **vulnerável**.
- Quando não tem certeza ou não há informação na base, diz isso claramente em
  vez de inventar uma resposta.

## Arquitetura

```
Pergunta do dev (input via CLI)
        │
        ▼
Busca na Base de Conhecimento (data/owasp_top10.json)
        │
        ▼
Monta resposta estruturada (causa, risco, mitigação, exemplo)
        │
        ▼
[Opcional] Refinamento com LLM, restrito ao contexto recuperado
        │
        ▼
Resposta ao usuário + indicação de fonte (ID da vulnerabilidade OWASP)
```

O SecBot usa uma abordagem de **recuperação antes de geração**: primeiro busca
o item relevante na base local, depois monta a resposta. Isso reduz o risco de
alucinação, pois a resposta é sempre ancorada em um registro real da base.

## Segurança (Anti-Alucinação)

- O agente só responde com base no que está em `data/owasp_top10.json`.
- Se a pergunta não bate com nenhum item da base (score de similaridade baixo),
  o SecBot informa explicitamente que não tem essa informação, em vez de
  inventar uma resposta.
- Nenhum dado sensível é usado — a base é 100% de conhecimento técnico público
  (OWASP), sem dados de clientes ou de sistemas reais.
- Todo exemplo de "código vulnerável" é rotulado como tal, para não ser copiado
  por engano como solução.
