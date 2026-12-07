# 05 · Pitch (roteiro de 3 minutos)

## 1. O problema (30s)

"Desenvolvedores introduzem vulnerabilidades comuns — SQL Injection, senha mal
armazenada, controle de acesso quebrado — não por falta de capacidade, mas por
falta de um canal rápido de consulta no dia a dia. Em bancos, isso não é só um
bug: é risco financeiro e regulatório."

## 2. A solução (60s)

"O SecBot é um assistente de AppSec que responde dúvidas de segurança durante
o desenvolvimento, ancorado 100% numa base de conhecimento sobre o OWASP Top
10. Ele não inventa resposta: busca na base, explica a causa raiz, mostra a
mitigação certa e, quando relevante, conecta ao contexto de sistemas
financeiros — como IDOR em extratos ou falta de limite em transferências
Pix."

## 3. Como funciona na prática (60s)

"É uma aplicação de linha de comando em Python puro. O dev digita a dúvida, o
SecBot busca na base JSON de vulnerabilidades, monta uma resposta estruturada
com causa, risco e mitigação — e se a pergunta estiver fora da base, ele avisa
em vez de arriscar uma resposta errada. Testei com um histórico de 6 dúvidas
de desenvolvedores e o SecBot acertou a vulnerabilidade relacionada em 4 de 6
casos — e, mesmo nos 2 erros, nunca inventou uma mitigação: só recuperou o
item errado da base, o que já aponta o próximo passo claro de melhoria."

## 4. Por que é inovador / relevante (30s)

"Não é só mais um chatbot genérico: é uma ferramenta de apoio educativo
focada exatamente no ponto onde vulnerabilidades nascem — o momento em que o
código está sendo escrito — e desenhada com anti-alucinação como requisito
central, o que é essencial pra qualquer aplicação de IA usada perto de
sistemas financeiros."
