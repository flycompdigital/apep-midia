"""Dezembro, última reunião do ano: a pauta da rua bem preparada para o CONSEG.
Fonte: Folha Noroeste, 02/12/2026 (CONSEG Brasilândia, última reunião ordinária do ano em 03/12/2026)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7M9 17h5"/></svg>',
 "grupo": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: Folha Noroeste, 02/12/2026</p>'

ABRE = ('<div class="eb">Brasilândia, Zona Norte de SP</div>'
        '<h1>Reunião do CONSEG <span class="g">é lugar da pauta da rua.</span></h1>')
ABRE_P = ('<p class="s">O CONSEG Brasilândia fez na quinta (3/12) a última reunião ordinária do ano, aberta aos moradores, '
          'na sede da GCM do bairro. O convite: levar demandas, críticas e sugestões de segurança.</p>')

PAUTA = ('<div class="eb t0">Pauta bem feita</div><h2>O que levar <span class="g">à reunião.</span></h2>'
         + ck("mapa", "O problema e o endereço exato")
         + ck("relogio", "Desde quando acontece: datas e horários")
         + ck("doc", "Fotos e o protocolo do órgão que atende")
         + ck("grupo", "Quantos vizinhos apoiam o pedido"))

PASSOS = [
    ("Organize a rua", "Grupo no WhatsApp com 1º e 2º tutor para reunir os relatos."),
    ("Registre", "Cada demanda no órgão que atende. Zeladoria, na subprefeitura, pelo 156."),
    ("Leve ao CONSEG", "O tutor apresenta a pauta fundamentada na reunião mensal."),
    ("Acompanhe", "Volte nas reuniões seguintes e cobre o retorno."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Para o próximo ano</div><h2>Chegue à próxima reunião <span class="g">com a rua unida.</span></h2>'
         '<p class="s" style="font-size:36px">As reuniões do CONSEG são mensais e abertas à comunidade. Com o Cidadão no CONSEG, '
         'a sua rua descobre o CONSEG da região e prepara a pauta com fundamento.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, PAUTA, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:58px;margin-top:26px">Reunião do CONSEG <span class="g">é lugar da pauta da rua.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">O CONSEG Brasilândia fez em 3/12 a última reunião do ano, aberta aos moradores. Para a sua rua chegar preparada:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fonte: Folha Noroeste · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Reunião do CONSEG <span class="g">é lugar da pauta da rua.</span></h1>'
         '<p class="s">Leve o problema, o endereço, as datas, as fotos e o protocolo. Com a rua unida, a pauta chega com fundamento.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: Folha Noroeste, 02/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, PAUTA, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1211)
