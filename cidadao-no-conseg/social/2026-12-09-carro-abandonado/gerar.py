"""Carro abandonado na rua: com a rua organizada, o pedido de remoção tem dados, protocolo e acompanhamento.
Fonte: Metrópoles, 30/11/2026 (carro abandonado com frutas em decomposição na rua dos Pinheiros)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7M9 17h5"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: Metrópoles, 30/11/2026</p>'

ABRE = ('<div class="eb">Pinheiros, Zona Oeste de SP</div>'
        '<h1>Carro largado na rua <span class="g">não some sozinho.</span></h1>')
ABRE_P = ('<p class="s">Um carro foi deixado na rua dos Pinheiros na madrugada de 21/11. Pneus danificados, caixas de frutas '
          'estragando e sacos de lixo na calçada. Os vizinhos temem insetos e outros bichos e tentaram registrar a reclamação '
          'mais de uma vez, sem conseguir concluir.</p>')

DADOS = ('<div class="eb t0">Antes de pedir</div><h2>Junte os dados <span class="g">em um só lugar.</span></h2>'
         + ck("mapa", "Endereço exato e ponto de referência")
         + ck("relogio", "Desde quando o carro está parado")
         + ck("camera", "Fotos do estado do veículo, sem expor a placa nas redes")
         + ck("doc", "Número do protocolo de cada pedido"))

PASSOS = [
    ("Organize a rua", "O grupo do WhatsApp reúne fotos, datas e endereço; o tutor centraliza."),
    ("Registre", "Veículo abandonado: pedido de remoção no 156. Suspeita de carro furtado: PM pelo 190."),
    ("Leve ao CONSEG", "Com os protocolos, o tutor leva a pauta à reunião mensal da região."),
    ("Acompanhe", "Cobre o retorno até o carro sair da rua."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Rua limpa e segura</div><h2>Pedido em grupo <span class="g">tem mais força.</span></h2>'
         '<p class="s" style="font-size:36px">Com o Cidadão no CONSEG, a rua registra a demanda no órgão certo, guarda o protocolo '
         'e leva a pauta fundamentada à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, DADOS, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:58px;margin-top:26px">Carro largado na rua? <span class="g">Pedido em grupo tem mais força.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Em Pinheiros, um carro abandonado com frutas estragando preocupa os vizinhos desde 21/11. Na sua rua, o caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fonte: Metrópoles · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Carro largado na rua? <span class="g">Pedido em grupo tem mais força.</span></h1>'
         '<p class="s">Junte fotos, datas e endereço, peça a remoção no 156, guarde o protocolo e leve a pauta à reunião do CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: Metrópoles, 30/11/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, DADOS, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1209)
