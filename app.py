"""Interface web. Rode com: streamlit run app.py"""
import anthropic
import streamlit as st

from core import analisar

st.set_page_config(page_title="É golpe?", page_icon="🛡️")
st.markdown("<style>html, body, [class*='st-'] {font-size: 1.15rem;}</style>", unsafe_allow_html=True)  # letra maior: público idoso

st.title("🛡️ É golpe?")
st.write("Recebeu uma mensagem estranha? Cole o texto ou envie um print da conversa.")

texto = st.text_area("Mensagem recebida", height=160, placeholder="Ex.: Oi mãe, troquei de número, salva esse...")
imagem = st.file_uploader("...ou envie um print", type=["png", "jpg", "jpeg", "webp"])

# Sem `disabled=`: o Streamlit só confirma o texto ao perder o foco, e o botão desativado engoliria o 1º clique.
if st.button("🔍 Verificar", type="primary"):
    if not (texto.strip() or imagem):
        st.warning("Cole a mensagem ou envie um print primeiro.")
        st.stop()
    with st.spinner("Analisando..."):
        try:
            a, _ = analisar(texto, imagem.getvalue() if imagem else None, imagem.type if imagem else "image/png")
        except (anthropic.APIError, RuntimeError) as e:
            st.error(f"Não foi possível analisar agora. Tente novamente em instantes. ({e.__class__.__name__})")
            st.stop()

    {"alto": st.error, "medio": st.warning, "baixo": st.success}[a.risco](
        f"### Risco {a.risco.upper().replace('MEDIO', 'MÉDIO')}" + ("" if a.tipo_de_golpe == "nenhum identificado" else f": {a.tipo_de_golpe}")
    )
    st.write(a.explicacao)
    if a.sinais_de_alerta:
        st.subheader("🚩 Sinais de alerta")
        st.markdown("\n".join(f"- {s}" for s in a.sinais_de_alerta))
    st.subheader("✅ O que fazer")
    st.markdown("\n".join(f"{i}. {p}" for i, p in enumerate(a.o_que_fazer, 1)))

st.caption("A mensagem é enviada a uma IA para análise e não é salva por este app. "
           "Isto é uma ajuda, não uma garantia: na dúvida, não pague e não clique.")
