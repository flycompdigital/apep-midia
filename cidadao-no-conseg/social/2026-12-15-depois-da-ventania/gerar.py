"""Depois da ventania de 7/12: a rua organizada mapeia árvores e fiação com risco e leva a pauta de prevenção ao CONSEG.
Fonte: ISTOÉ, 07/12/2026 (ventos de quase 75 km/h, mais de 850 mil imóveis sem luz na Grande SP, dezenas de chamados por queda de árvores)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "telefone": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 3h4l2 5-2.5 1.5a11 11 0 0 0 6 6L16 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 5a2 2 0 0 1 2-2z"/></svg>',
 "vento": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M3 8h10a3 3 0 1 0-3-3"/><path d="M3 12h15a3 3 0 1 1-3 3"/><path d="M3 16h7"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: ISTOÉ, 07/12/2026</p>'

ABRE = ('<div class="eb">Grande São Paulo, 7/12</div>'
        '<h1>Depois da ventania, <span class="g">a rua se prepara para a próxima.</span></h1>')
ABRE_P = ('<p class="s">Na manhã de 7/12, rajadas de quase 75 km/h deixaram mais de 850 mil imóveis sem luz na '
          'Grande SP, e os Bombeiros receberam dezenas de chamados por queda de árvores.</p>')

NA_HORA = ('<div class="eb t0">Na hora do temporal</div><h2>Segurança <span class="g">em primeiro lugar.</span></h2>'
           + ck("fio", "Fio caído: mantenha distância, mesmo que pareça desligado")
           + ck("arvore", "Árvore encostada na fiação: não tente remover")
           + ck("telefone", "Emergência: Bombeiros 193 e Defesa Civil 199")
           + ck("vento", "Passou o vento? Hora de olhar a rua com calma"))

PASSOS = [
    ("Organize a rua", "O grupo mapeia árvores inclinadas e galhos sobre a fiação, com foto e endereço."),
    ("Registre", "Poda ou avaliação de árvore: 156 (subprefeitura). Rede elétrica: a distribuidora."),
    ("Leve ao CONSEG", "Com a lista e os protocolos, o tutor leva a pauta à reunião mensal."),
    ("Acompanhe", "Cobre o retorno antes da próxima chuva forte."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Prevenção</div><h2>Rua organizada <span class="g">chega antes do temporal.</span></h2>'
         '<p class="s" style="font-size:36px">Com o Cidadão no CONSEG, a rua registra cada pedido no órgão certo, guarda o protocolo '
         'e leva a pauta fundamentada à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Em emergência: 190, 193 ou 199.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, NA_HORA, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:58px;margin-top:26px">Depois da ventania, <span class="g">a rua se prepara para a próxima.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Em 7/12, o vento deixou mais de 850 mil imóveis sem luz na Grande SP e derrubou árvores. Na sua rua, o caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Emergência: 193 ou 199 · Fonte: ISTOÉ · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Depois da ventania, <span class="g">a rua se prepara para a próxima.</span></h1>'
         '<p class="s">Mapeie árvores e galhos sobre a fiação, peça a avaliação no 156, guarde o protocolo e leve a pauta à reunião do CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: ISTOÉ, 07/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, NA_HORA, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1215)
