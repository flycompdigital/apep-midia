"""Furtos que se repetem na rua: cada caso registrado vira dado, e o dado organizado vira pauta no CONSEG.
Fonte: Plox, 12/12/2026 (portão levado de casa à venda na Lapa de Baixo; segunda ocorrência no imóvel em uma semana;
moradores relatam furtos sucessivos e pedem mais policiamento)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7M9 17h5"/></svg>',
 "grupo": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M16 14a5 5 0 0 1 5 6"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: Plox, 12/12/2026</p>'

ABRE = ('<div class="eb">Lapa de Baixo, Zona Oeste de SP</div>'
        '<h1>Furto que se repete <span class="g">pede resposta em grupo.</span></h1>')
ABRE_P = ('<p class="s">Câmeras registraram dois homens levando o portão inteiro de uma casa à venda, de madrugada, em menos de '
          'três minutos. Foi a segunda ocorrência no imóvel em uma semana. Moradores relatam furtos sucessivos e pedem mais policiamento.</p>')

CADA_CASO = ('<div class="eb t0">Cada caso conta</div><h2>O que não é registrado <span class="g">não aparece.</span></h2>'
             + ck("doc", "Faça o boletim de ocorrência de cada furto, mesmo pequeno")
             + ck("relogio", "Anote local, dia e horário de cada caso")
             + ck("camera", "Guarde as imagens para a polícia, sem expor ninguém nas redes")
             + ck("grupo", "Avise o grupo da rua com fatos, sem boatos"))

PASSOS = [
    ("Organize a rua", "O grupo reúne datas, horários e os números dos boletins; o tutor centraliza."),
    ("Registre", "Cada furto vira boletim de ocorrência. Crime acontecendo agora: 190."),
    ("Leve ao CONSEG", "Com o mapa dos casos, o tutor leva a pauta à reunião mensal da região."),
    ("Acompanhe", "Na reunião seguinte, confira o retorno e atualize os dados da rua."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Dado organizado</div><h2>A rua mostra <span class="g">onde e quando.</span></h2>'
         '<p class="s" style="font-size:36px">Os registros ajudam a mostrar onde e quando os casos se repetem. Com o Cidadão no CONSEG, '
         'a rua leva essa pauta, bem fundamentada, à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, CADA_CASO, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:58px;margin-top:26px">Furto que se repete <span class="g">pede resposta em grupo.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Na Lapa de Baixo, moradores relatam furtos sucessivos e pedem mais policiamento. Na sua rua, o caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fonte: Plox · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Furto que se repete <span class="g">pede resposta em grupo.</span></h1>'
         '<p class="s">Faça o boletim de cada caso, anote local e horário, junte tudo no grupo da rua e leve a pauta à reunião do CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: Plox, 12/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, CADA_CASO, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1221)
