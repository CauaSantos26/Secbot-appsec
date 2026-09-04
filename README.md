# 🛡️ SecBot — Assistente Virtual de AppSec para Desenvolvedores

> Projeto criado para o Lab "Construa Seu Assistente Virtual Com Inteligência
> Artificial" (DIO), adaptando o tema original (agente financeiro) para
> **AppSec / segurança de aplicações**, com foco em back-end e sistemas
> financeiros.

## Contexto

Desenvolvedores introduzem vulnerabilidades comuns — SQL Injection, senha mal
armazenada, controle de acesso quebrado — muitas vezes por falta de um canal
rápido de consulta durante o desenvolvimento. O **SecBot** é um protótipo de
assistente que responde dúvidas de AppSec com base no **OWASP Top 10**,
ancorado sempre em uma base de conhecimento local (sem inventar respostas).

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
git clone <seu-fork-aqui>
cd secbot-appsec
python src/app.py
```

Exemplo de uso:

```
Você: posso salvar a senha do usuário com md5?

SecBot:
[A02] Cryptographic Failures (Falhas Criptográficas)

O que é: Exposição de dados sensíveis por ausência ou uso incorreto de
criptografia, tanto em trânsito quanto em repouso.
...
```

Para rodar a avaliação automática (compara respostas com o histórico mockado):

```bash
cd src
python avaliar.py
```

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
