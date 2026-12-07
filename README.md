# 🛡️ SecBot — Assistente Virtual de AppSec para Desenvolvedores

> Projeto criado para o Lab "Construa Seu Assistente Virtual Com Inteligência
> Artificial" (DIO), adaptando o tema original (agente financeiro) para
> **AppSec / segurança de aplicações**, com foco em back-end e sistemas
> financeiros.

O SecBot é um assistente de linha de comando que responde dúvidas de
segurança de aplicações com base no **OWASP Top 10**, usando apenas uma base
de conhecimento local. Ele não inventa respostas: se a pergunta não está
coberta pela base, ele diz isso em vez de alucinar.

## O que ele faz

- Responde dúvidas de AppSec com o item OWASP correspondente, causas comuns,
  mitigações e um exemplo de código inseguro
- Busca por palavra-chave na base de conhecimento local (`data/owasp_top10.json`)
- Explica a limitação quando não encontra informação suficiente, em vez de
  inventar uma resposta
- Inclui um script de avaliação automática que mede a precisão da recuperação

## Como funciona

1. Carrega a base de conhecimento em `data/owasp_top10.json`
2. Recebe a pergunta do desenvolvedor via terminal
3. Recupera o item OWASP com maior interseção de palavras com a pergunta
4. Monta uma resposta estruturada usando **apenas** as informações daquele item

## Estrutura do Repositório

```
secbot-appsec/
├── README.md
├── data/
│   ├── owasp_top10.json          # Base de conhecimento principal
│   └── duvidas_atendimento.csv   # Histórico mockado de dúvidas (para avaliação)
├── docs/
│   ├── 01-documentacao-agente.md
│   ├── 02-base-conhecimento.md
│   ├── 03-prompts.md
│   ├── 04-metricas.md
│   └── 05-pitch.md
└── src/
    ├── app.py       # Aplicação principal (CLI interativa)
    └── avaliar.py   # Script de avaliação automática
```

## Como rodar

Requer apenas Python 3 (sem dependências externas — Python puro).

```bash
git clone https://github.com/CauaSantos26/Secbot-appsec.git
cd Secbot-appsec
python src/app.py
```

Para sair, digite `sair`.

Exemplo de uso:

```
Você: posso salvar a senha do usuário com md5?

SecBot:
[A02] Cryptographic Failures (Falhas Criptográficas)

O que é: Exposição de dados sensíveis por ausência ou uso incorreto de
criptografia, tanto em trânsito quanto em repouso.

Causas comuns:
  - Senhas armazenadas em texto puro ou com hash fraco (MD5, SHA1 sem salt)
  - Uso de HTTP em vez de HTTPS para dados sensíveis

Como mitigar:
  - Usar algoritmos de hash adequados para senha, como bcrypt, scrypt ou Argon2
  - Forçar HTTPS/TLS em toda comunicação
```

## Avaliação

A precisão da recuperação é medida automaticamente com
`python src/avaliar.py`, que roda as 6 perguntas de
`data/duvidas_atendimento.csv` e compara o ID OWASP retornado com o esperado.

**Resultado atual: 4/6 corretas (66,7%).**

Os 2 erros são de recuperação, não de invenção: o SecBot respondeu de forma
coerente, mas recuperou o item errado da base — `debug=True` no Flask
retornou A04 em vez de A05, e token de sessão retornou A01 em vez de A07.
A análise completa, incluindo as causas e os próximos passos para melhorar,
está em [`docs/04-metricas.md`](./docs/04-metricas.md).

## Documentação completa

Veja a pasta [`docs/`](./docs) para: documentação do agente, estratégia da
base de conhecimento, prompts utilizados, métricas de avaliação (com
resultado real, incluindo erros e limitações) e o roteiro do pitch.

## Tecnologias

- Python 3 (puro, sem frameworks)
- JSON e CSV como base de conhecimento
- Busca por palavra-chave para recuperação de contexto (retrieval simples)

## Autor

Projeto desenvolvido por Cauã como parte de estudos em AppSec / DevSecOps e
back-end, com foco no setor financeiro/bancário.
