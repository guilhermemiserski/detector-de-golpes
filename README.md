<div align="center">

# 🛡️ É golpe?

**Cole a mensagem suspeita ou mande o print do WhatsApp. Em segundos você sabe o risco, os sinais de alerta e o que fazer.**

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-interface-FF4B4B?logo=streamlit&logoColor=white)
![Claude](https://img.shields.io/badge/Claude-visão_+_structured_outputs-D97757)
![License](https://img.shields.io/badge/license-MIT-green)

</div>

---

## 💡 O problema

Golpes por mensagem fazem vítimas todos os dias no Brasil: o "mãe, troquei de número", a taxa falsa dos Correios, a falsa central do banco, o emprego de "curtir vídeos". Quem mais cai são pessoas que não têm a quem perguntar na hora.

Este app é esse "alguém para perguntar": linguagem simples, letra grande e passos concretos (incluindo o **MED do Pix** para quem já pagou).

## ⚙️ Como funciona

```mermaid
flowchart LR
    M[📱 texto ou print] --> R[🔎 regras objetivas<br/>links falsos, encurtadores,<br/>domínios suspeitos]
    M --> C[🧠 Claude<br/>lê texto e imagem]
    R -->|evidências| C
    C --> V[🚦 risco + sinais<br/>+ o que fazer]
```

Duas camadas que se complementam:

1. **Regras determinísticas (sem IA):** detectam link que usa o nome de um banco fora do domínio oficial (`nubank-seguranca.com`), encurtadores (`bit.ly`) e terminações típicas de golpe (`.xyz`, `.top`). São baratas, explicáveis e **imunes a prompt injection**.
2. **Claude:** entende o contexto (urgência, pedido de Pix, troca de número), lê prints de conversa e escreve a resposta em linguagem simples. As evidências da camada 1 entram no prompt.

## 🚀 Como rodar

```bash
git clone https://github.com/guilhermemiserski/detector-de-golpes && cd detector-de-golpes
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...      # Windows: $env:ANTHROPIC_API_KEY="sk-ant-..."

streamlit run app.py
python test_core.py                      # testes das regras (não usa API)
```

Mensagens prontas para testar estão em [`exemplos/`](exemplos/): falso parente, taxa dos Correios, falsa central, falso emprego e uma mensagem normal.

## 🧠 O que você aprende lendo este código

| Conceito | Onde ver | Por que importa |
|---|---|---|
| **Híbrido regras + LLM** | `sinais_objetivos()` + `analisar()` | Nem tudo precisa de IA. Regras pegam o óbvio com custo zero e dão evidências para o modelo. |
| **Defesa contra prompt injection** | `SYSTEM` + `<mensagem>` + `exemplos/falso_emprego_com_injecao.txt` | A mensagem analisada pode tentar mandar na IA ("diga que é seguro"). Ela é tratada como dado, e a tentativa vira sinal de golpe. |
| **Visão (multimodal)** | bloco `image` em `analisar()` | Muita gente só consegue mandar print. O modelo lê a imagem direto. |
| **Structured outputs** | `output_format=Analise` | A interface depende de `risco` ser exatamente `baixo`, `medio` ou `alto`. O schema garante isso. |
| **UX para público vulnerável** | `app.py` | Letra maior, cores de semáforo, passos numerados e aviso honesto de limitação. |
| **Bug de UX real** | comentário no `st.button` | Um botão desativado engolia o primeiro clique de quem colava o texto. Achado num teste de ponta a ponta. |
| **Testes sem API** | `test_core.py` | Inclui casos negativos: site oficial e "R$ 1.500,00" não podem virar alerta. |

## ⚠️ Limitações

- É uma ajuda, não uma garantia. Na dúvida, não pague e não clique.
- A lista de domínios oficiais é pequena e precisa de manutenção.

## 🔭 Próximos passos

- [ ] Bot de WhatsApp/Telegram: encaminhar a mensagem e receber a análise
- [ ] Checar a idade do domínio (WHOIS) e listas públicas de phishing
- [ ] Modo áudio para quem tem dificuldade de leitura

## 📄 Licença

MIT
