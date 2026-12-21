"""Ponto de descarte que não acaba: a rua registra cada ocorrência, cobra o órgão certo e leva a pauta ao CONSEG.
Fonte: TV São Bernardo, 13/12/2026 (Jardim do Estádio, Santo André: descarte recorrente de lixo, móveis velhos e entulho;
moradores relatam retirada que chega a 8 dias, ratos, insetos, mau cheiro e calçada obstruída; um morador fez mais de
40 pedidos pelo app Colab; o Semasa diz que o ponto está na programação de limpeza, com fiscalização e multas, e que as
placas de orientação foram vandalizadas)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7M9 17h5"/></svg>',
 "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "caminhao": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M2 6h12v10H2z"/><path d="M14 10h4l3 3v3h-7"/><circle cx="6" cy="18" r="2"/><circle cx="17" cy="18" r="2"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: TV São Bernardo, 13/12/2026</p>'

ABRE = ('<div class="eb">Jardim do Estádio, Santo André</div>'
        '<h1>Ponto de descarte <span class="g">se resolve em grupo.</span></h1>')
ABRE_P = ('<p class="s">Moradores relatam lixo, móveis velhos e entulho jogados no mesmo ponto, com ratos, mau cheiro '
          'e calçada tomada. Dizem que a retirada chega a levar oito dias. O Semasa afirma que o local está na '
          'programação de limpeza, com fiscalização e multas.</p>')

REGISTRO = ('<div class="eb t0">Cada ocorrência conta</div><h2>Pedido solto se perde. <span class="g">Lista organizada pesa.</span></h2>'
            + ck("camera", "Foto do ponto com data, sem expor pessoas")
            + ck("doc", "Cada pedido com número de protocolo")
            + ck("relogio", "Anote quando pediu e quando foi retirado")
            + ck("caminhao", "Móvel e entulho só nos pontos oficiais de entrega"))

PASSOS = [
    ("Organize a rua", "No grupo do WhatsApp, o tutor reúne fotos, datas e protocolos do ponto."),
    ("Registre no órgão certo", "Limpeza é zeladoria: em Santo André, o Semasa; em SP, a subprefeitura (SP156)."),
    ("Leve ao CONSEG", "Com o histórico em mãos, a rua leva a pauta à reunião mensal da região."),
    ("Acompanhe", "Na reunião seguinte, confira o retorno e atualize a lista da rua."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Rua cuidada</div><h2>Rua organizada <span class="g">é ouvida.</span></h2>'
         '<p class="s" style="font-size:36px">Com o histórico do ponto, a rua mostra há quanto tempo o problema se repete '
         'e leva a pauta, bem fundamentada, à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, REGISTRO, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:60px;margin-top:26px">Ponto de descarte <span class="g">se resolve em grupo.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Foto, data e protocolo de cada pedido. Na sua rua, o caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fonte: TV São Bernardo · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Ponto de descarte <span class="g">se resolve em grupo.</span></h1>'
         '<p class="s">Foto com data, protocolo de cada pedido, histórico no grupo da rua e a pauta levada à reunião do CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: TV São Bernardo, 13/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, REGISTRO, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1228)
