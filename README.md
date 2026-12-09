# 💼 Tio dos Negócios — Educador Financeiro com IA

Agente de IA generativa que ensina finanças pessoais de forma simples e didática, usando os dados do próprio cliente como exemplo prático — **sem recomendar investimentos**.

> Projeto do desafio **BIA do Futuro** (DIO), a partir do [template oficial](https://github.com/digitalinnovationone/dio-lab-bia-do-futuro).

---

## 🎯 Problema e solução

- **Problema:** muitas pessoas não entendem conceitos básicos como reserva de emergência, tipos de investimento e organização de gastos.
- **Solução:** um "professor particular" que explica esses conceitos com linguagem acessível, partindo do perfil, das transações e do histórico do usuário.
- **Público-alvo:** iniciantes em finanças pessoais.

## 🧠 Como funciona

```mermaid
flowchart LR
    A[Usuário] --> B[Streamlit]
    B --> C[LLM · Ollama]
    D[(JSON / CSV)] --> C
    C --> E[Resposta didática]
```

1. O usuário envia uma pergunta no chat (Streamlit).
2. O app monta um contexto com os dados mockados (`data/`) e o *system prompt* do Tio dos Negócios.
3. O modelo local (Ollama) responde seguindo as regras: só ensina, usa os dados do cliente, admite quando não sabe e confere se o usuário entendeu.

## 🛡️ Segurança e limites

- Não recomenda investimentos específicos; apenas explica como funcionam.
- Responde com base nos dados fornecidos e admite quando não tem a informação.
- Não acessa dados bancários reais nem substitui um profissional.

## 🗂️ Estrutura

```
├── data/    # Base de conhecimento mockada (perfil, transações, histórico, produtos)
├── docs/    # Documentação: agente, base de conhecimento, prompts, métricas e pitch
└── src/     # Aplicação Streamlit (app.py) e requirements.txt
```

| Documento | Conteúdo |
|---|---|
| [`01-documentacao-agente.md`](docs/01-documentacao-agente.md) | Caso de uso, persona, arquitetura e segurança |
| [`02-base-conhecimento.md`](docs/02-base-conhecimento.md) | Dados utilizados e estratégia de integração |
| [`03-prompts.md`](docs/03-prompts.md) | System prompt, exemplos de interação e edge cases |
| [`04-metricas.md`](docs/04-metricas.md) | Métricas e cenários de teste |
| [`05-pitch.md`](docs/05-pitch.md) | Roteiro do pitch |

## 🛠️ Tecnologias

Python · Streamlit · Pandas · Requests · [Ollama](https://ollama.com/) (modelo `gpt-oss`, local)

## ▶️ Como executar

Pré-requisito: Ollama instalado e rodando.

```bash
git clone https://github.com/cksbc/dio-lab-bia-do-futuro.git
cd dio-lab-bia-do-futuro

ollama pull gpt-oss
pip install -r src/requirements.txt

# Execute a partir da raiz (o app lê os arquivos em data/)
streamlit run src/app.py
```

## 👤 Autor

**cksbc** · [github.com/cksbc](https://github.com/cksbc)
