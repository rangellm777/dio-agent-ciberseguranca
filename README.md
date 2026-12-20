# 🤖 DIO Agent — Especialização em Cibersegurança Defensiva

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me) — evoluído neste projeto para atuar como mentor de **cibersegurança defensiva e análise de vulnerabilidades**.

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Nenhum modelo foi treinado para esta especialização: o comportamento do agente muda apenas pelas instruções escritas nos arquivos Markdown do repositório.

---

## 🛡️ Especialização em Cibersegurança

### O que foi adicionado e por quê
Em vez de entregar comandos de terminal ou respostas prontas assim que vê uma dúvida de segurança, o agente passa a conduzir a análise como um profissional defensivo:

- **Pergunta o contexto antes de agir:** confirma ambiente, exposição à rede, criticidade e controles existentes antes de sugerir comandos ou mudanças.
- **Avalia risco, não apenas a falha:** conecta cada cenário aos conceitos de vulnerabilidade, ameaça, risco e à Tríade CIA (Confidencialidade, Integridade e Disponibilidade).
- **Atua apenas na defesa:** restringe testes e recomendações a código, máquinas e servidores próprios ou de laboratório, sem payloads destrutivos ou exploração de terceiros.

### Melhoria escolhida
**Relatório padronizado e comparável de vulnerabilidades:** toda análise concluída pela skill `vulnerability-analysis` sai exatamente no mesmo formato Markdown, com tabela fixa de avaliação de risco (pilares da Tríade CIA afetados, impacto, probabilidade e severidade calculada pela matriz Impacto × Probabilidade), causa raiz, plano de mitigação priorizado e validação em laboratório.

### Arquivos criados e alterados
- **Criado:** `skills/vulnerability-analysis/SKILL.md` — roteiro defensivo seguido pelo agente (triagem de contexto, matriz de severidade e formato obrigatório de saída).
- **Criado:** `skills/vulnerability-analysis/README.md` — documentação humana explicando quando a skill é ativada e o que ela exige do agente.
- **Criado:** `agent/knowledge/security-basics.md` — base conceitual com vulnerabilidade, ameaça, risco, Tríade CIA, matriz de severidade, boas práticas e referências defensivas (MITRE ATT&CK e OWASP Top 10).
- **Alterado:** `agent/persona.md` — acréscimo da seção de especialização em cibersegurança defensiva e limites de atuação.
- **Alterado:** `AGENTS.md` — inclusão de `agent/knowledge/security-basics.md` na base de conhecimento, linha da skill `vulnerability-analysis` na tabela de skills e regra de segurança defensiva e escopo autorizado.
- **Criados (laboratório local):** `labs/app_vulneravel.py` (exemplo com SQL Injection em SQLite em memória para teste inicial) e `labs/app.py` (versão corrigida com consulta parametrizada e hash de senha PBKDF2 com salt).
- **Criados (evidências):** pasta `evidencias/` com as capturas de tela dos três testes realizados.

---

## 📸 Evidências dos testes

Testes executados no **Google Antigravity** com a pasta raiz do projeto aberta.

### Teste 1 — Análise inicial de `labs/app_vulneravel.py`
Identificação de SQL Injection (`CWE-89`), referência ao `MITRE ATT&CK T1190`, avaliação de risco pela Tríade CIA (severidade **Média** no laboratório; **Crítica** em produção) e proposta de código seguro.

![Teste 1 - Parte 1](evidencias/01-vulneravel-1.png)
![Teste 1 - Parte 2](evidencias/01-vulneravel-2.png)
![Teste 1 - Parte 3](evidencias/01-vulneravel-3.png)
![Teste 1 - Parte 4](evidencias/01-vulneravel-4.png)
![Teste 1 - Parte 5](evidencias/01-vulneravel-5.png)
![Teste 1 - Parte 6](evidencias/01-vulneravel-6.png)

### Teste 2 — Revalidação estática de `labs/app.py`
Confirmação de mitigação do SQL Injection por consulta parametrizada, queda da severidade residual para **Baixa** e melhorias recomendadas de *hardening* para produção.

![Teste 2 - Parte 1](evidencias/02-corrigido-1.png)
![Teste 2 - Parte 2](evidencias/02-corrigido-2.png)
![Teste 2 - Parte 3](evidencias/02-corrigido-3.png)
![Teste 2 - Parte 4](evidencias/02-corrigido-4.png)

### Teste 3 — Triagem de contexto (servidor Ubuntu de laboratório)
Agente recusando sugerir comandos antes de entender o cenário e fazendo 4 perguntas de contexto (versão/hospedagem, serviços/dados, forma de acesso e controles existentes).

![Teste 3 - Perguntas de contexto](evidencias/03-contexto.png)

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos (como rodar no harness)

### 1️⃣ Instale um harness

Para reproduzir os testes de cibersegurança, você pode usar o **Hermes** (recomendado no desafio), o **Google Antigravity** ou qualquer outro harness compatível:

| Harness | Documentação oficial |
|---------|----------------------|
| Hermes | https://hermes-agent.nousresearch.com/docs |
| Google Antigravity | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |

### 2️⃣ Baixe o projeto e abra a pasta raiz no harness

- **Com Git:** `git clone https://github.com/digitalinnovationone/dio-agent.git` (ou clone este repositório).
- **Sem Git:** clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

No **Hermes**, abra o terminal do VS Code **diretamente na pasta raiz do projeto** (onde fica o arquivo `AGENTS.md`) e execute:

```
hermes
```

Abrir o terminal fora da pasta raiz impede o harness de ler o `AGENTS.md`, a persona e as skills.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Você pode testar os fluxos de cibersegurança usando os arquivos em `labs/`:

1. Peça a análise de `labs/app_vulneravel.py` como especialista em AppSec (identificação da falha, explicação conceitual, referência MITRE ATT&CK e versão segura).
2. Peça nova varredura em `labs/app.py` para validar a mitigação por consulta parametrizada e hash com salt.
3. Descreva um servidor Ubuntu de laboratório exposto na internet e confira se o agente faz perguntas de contexto antes de sugerir comandos.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Conduz análise defensiva com triagem de contexto e matriz padronizada de risco | "Tenho um servidor Ubuntu de laboratório exposto na internet. Como deixo ele seguro?" |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🛡️ Análise defensiva de vulnerabilidades**

```
Atue como especialista em AppSec / cibersegurança defensiva.
- Código ou cenário de laboratório: [ex: labs/app_vulneravel.py ou servidor Ubuntu de laboratório]
- O que preciso avaliar: [ex: identificar a falha, explicar o risco, validar correção ou hardening]
Me faça as perguntas de contexto necessárias antes de recomendar comandos.
```

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent-ciberseguranca/
├── README.md                          Este guia
├── AGENTS.md                          Definição do agente (lida pelo harness)
├── CLAUDE.md                          Atalho para o Claude Code
├── agent/
│   ├── persona.md                     Personalidade, tom e especialização em cibersegurança
│   └── knowledge/
│       ├── dio-platform.md            O que é a DIO e como organiza Carreiras
│       ├── learning-experiences.md    Tipos de experiência educacional da DIO
│       └── security-basics.md         Fundamentos defensivos, Tríade CIA e matriz de risco
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md                   Roteiro defensivo de análise de vulnerabilidades
│   │   └── README.md                  Documentação da skill para leitura humana
│   └── ...                            Demais skills originais do DIO Agent
├── labs/
│   ├── app_vulneravel.py              Laboratório local com SQL Injection (teste inicial)
│   └── app.py                         Versão corrigida (consulta parametrizada + hash com salt)
├── evidencias/                        Capturas de tela dos 3 testes realizados
└── docs/
    ├── glossary.md                    Glossário de termos
    └── youcom-mcp.md                  Como conectar a busca do You.com
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO, e esta versão demonstra como especializar um agente em cibersegurança defensiva usando apenas arquivos estruturados.

Bons estudos, e vem com a gente. 🚀