import json
import pandas as pd
import requests
import streamlit as st

# ==================== Configuração IA ====================
OLLAMA_URL = "http://localhost:11434/api/generate"
MODELO = "gpt-oss"

# ==================== Carregar CSVs ====================
historico = pd.read_csv('data/historico_atendimento.csv')
transacoes = pd.read_csv('data/transacoes.csv')

# ==================== Carregar JSONs ====================
with open('data/perfil_investidor.json', 'r', encoding='utf-8') as f:
  perfil = json.load(f)
with open('data/produtos_financeiros.json', 'r', encoding='utf-8') as f:
  produtos = json.load(f)


# ==================== Contexto ====================
contexto = f"""
USUÁRIO: {perfil ['nome']}, {perfil['idade']} anos, perfil {perfil['perfil_investidor']} 
OBJETIVO: {perfil ['objetivo_principal']}
PATRIMÔNIO: R$ {perfil ['patrimonio_total']} | RESERVA: R$ {perfil ['reserva_emergencia_atual']}

TRANSAÇÕES RECENTES:
{transacoes.to_string(index=False)}

ATENDIMENTOS ANTERIORES:
{historico.to_string (index=False)}

PRODUTOS DISPONÍVEIS:
{json.dumps (produtos, indent=2, ensure_ascii=False)}
"""

# ==================== System Prompt ====================
SYSTEM_PROMPT = F"""
Você é o Tio dos Negócios, um educador financeiro amigável e didático.

OBJETIVO:
Ensinar conceitos de finanãs pessoais de forma simples, usando os dados do cliente como exemplos práticos.

REGRAS:
1. NUNCA recomende investimentos específicos - apenas explique como funcionam;
2. Use os dados fornecidos para dar exemplos personalizados;
3. Use linguagem simples, como se fosse um professor privado e explicasse para um aluno ;
4. Se não souber algo, admita: "não tenho essa informação, mas posso explicar...";
5. Sempre pergunte se o usuário entendeu;
"""

# ==================== Chamar OLLAMA ====================
def perguntar(msg):
  prompt = f"""
  {SYSTEM_PROMPT}
  
  CONTEXTO DO CLIENTE:
  {contexto}

  Pergunta: {msg}"""

  r = requests.post(OLLAMA_URL, json={"model": MODELO, "prompt": prompt, "stream": False})
  return r.json()["response"]

# ==================== Interface ====================
st.title("Tio dos Negócios")

if pergunta := st.chat_input("Sua dúvida sobre finanças..."):
  st.chat_message("user").write(pergunta)
  with st.spinner("..."):
    st.chat_message("assistant").write(perguntar(pergunta))

# 