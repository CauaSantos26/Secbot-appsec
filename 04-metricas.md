# 04 · Avaliação e Métricas

## Como o SecBot foi avaliado

Criei `src/avaliar.py`, um script que roda automaticamente todas as perguntas
de `data/duvidas_atendimento.csv` (6 dúvidas mockadas de desenvolvedores)
contra o SecBot, e compara o ID OWASP retornado com o
`vulnerabilidade_relacionada` esperado no CSV.

Rodar com: `python src/avaliar.py`

## Resultado obtido

```
[OK ] Como evito SQL Injection no meu endpoint de login?          -> A03 (correto)
[OK ] Posso guardar a senha do usuário com MD5?                   -> A02 (correto)
[OK ] Preciso validar permissão em toda rota ou só na tela?        -> A01 (correto)
[ERRO] É seguro deixar debug=True no Flask em produção?           -> obtido A04, esperado A05
[ERRO] Como faço para o token de sessão expirar corretamente?     -> obtido A01, esperado A07
[OK ] Preciso de limite de tentativas... transferência Pix?        -> A04 (correto)

Resultado: 4/6 corretas (66.7%)
```

## Métricas

| Métrica                                | Definição                                                      | Resultado |
| ---------------------------------------- | ------------------------------------------------------------------ | --------- |
| **Precisão de recuperação**              | % de perguntas em que o ID OWASP retornado bate com o esperado     | 66,7% (4/6) |
| **Taxa de respostas seguras (anti-alucinação)** | Nas 6 respostas, alguma mitigação ou causa foi inventada (fora da base)? | 0 invenções — nas 2 erradas, o SecBot respondeu de forma coerente, só recuperou o item errado da base |
| **Cobertura**                            | % de perguntas para as quais existe algum item na base             | 6/6 (100%) — a base cobre os 6 temas testados |

## Análise das falhas

As duas perguntas erradas revelam a limitação real da abordagem escolhida
(busca por palavra-chave simples, sem similaridade semântica):

1. **"debug=True no Flask"** → o SecBot recuperou A04 (Insecure Design) em vez
   de A05 (Security Misconfiguration), porque a palavra "produção" aparece nas
   duas descrições e "debug" só existe no exemplo de código de A05, que pesa
   menos que os textos de causas/mitigações no índice de busca.
2. **"token de sessão expirar"** → recuperou A01 (Broken Access Control) em
   vez de A07 (Authentication Failures), porque a palavra "sessão" tem pouco
   peso e "token" não aparece no texto de A07 do jeito que foi escrito.

Isso é importante e **não escondi o resultado**: uma busca por interseção de
palavras é simples de implementar, mas erra quando a pergunta usa termos
diferentes dos que estão na base. É uma limitação conhecida e documentada, não
uma alucinação — o SecBot nunca inventou uma mitigação, só recuperou o item
errado.

## Próximos passos para melhorar a métrica

- Enriquecer a base com mais sinônimos por item (ex: adicionar "token",
  "sessão", "logout" explicitamente no item A07)
- Trocar a busca por palavra-chave por busca semântica (embeddings), que
  entende que "token de sessão" e "autenticação" estão relacionados mesmo sem
  palavras idênticas
- Aumentar o conjunto de teste (hoje só 6 perguntas) para ter um número mais
  confiável de precisão
