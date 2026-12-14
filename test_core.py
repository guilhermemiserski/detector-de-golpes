"""Testa as regras objetivas (não precisa de API). Rode: python test_core.py"""
from core import sinais_objetivos


def tem(sinais, trecho):
    return any(trecho in s for s in sinais)


s = sinais_objetivos("Sua encomenda foi taxada, pague em correios-rastreio.xyz/pagar")
assert tem(s, "NÃO é o site oficial") and tem(s, ".xyz"), s

assert tem(sinais_objetivos("Acesse bit.ly/3abcd para liberar"), "encurtado")
assert tem(sinais_objetivos("https://nubank-seguranca.com/login"), "nubank")

# sites oficiais e subdomínios oficiais não geram alerta
assert sinais_objetivos("Rastreie em https://www.correios.com.br e no app") == []
assert sinais_objetivos("Consulte meu.inss.gov.br ou www.gov.br/receita") == []

# texto sem link e valores em reais não são confundidos com URL
assert sinais_objetivos("Oi mãe, troquei de número. Me faz um Pix de R$ 1.500,00?") == []

print("ok")
