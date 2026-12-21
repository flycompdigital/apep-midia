"""Calçada que cede: sinal de alerta na rua vira registro com protocolo, e o registro vira pauta no CONSEG.
Fonte: O Tempo (Folhapress), 11/12/2026 (calçada da Av. Santa Marina, Freguesia do Ó, cedeu na tarde de 10/12 e um casal
caiu na cratera; pessoas da região usaram escadas para retirá-los; a Subprefeitura Freguesia/Brasilândia identificou
vazamento em uma galeria de água pluvial e começou os reparos em 11/12)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "agua": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "cone": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9.5 4h5l4 15h-13z"/><path d="M8 11h8M6.8 15.5h10.4"/><path d="M3 20h18"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: O Tempo, com Folhapress, 11/12/2026</p>'

ABRE = ('<div class="eb">Freguesia do Ó, Zona Norte de SP</div>'
        '<h1>A calçada avisa <span class="g">antes de ceder.</span></h1>')
ABRE_P = ('<p class="s">Na tarde de 10/12, um trecho de calçada da Av. Santa Marina cedeu e um casal caiu na cratera. '
          'Quem estava perto usou escadas para ajudar os dois. A subprefeitura apontou um vazamento numa galeria de água '
          'de chuva e começou os reparos no dia seguinte.</p>')

SINAIS = ('<div class="eb t0">Sinais de alerta</div><h2>Viu algo assim? <span class="g">Registre.</span></h2>'
          + ck("rachado", "Rachaduras novas ou piso que afunda e balança")
          + ck("agua", "Água minando do chão ou barulho de água por baixo")
          + ck("oco", "Buraco que cresce perto de bueiro ou galeria")
          + ck("camera", "Foto, endereço e ponto de referência no pedido"))

PASSOS = [
    ("Organize a rua", "No grupo do WhatsApp, o tutor reúne fotos, endereços e datas dos pontos."),
    ("Registre no SP156", "Afundamento e buraco são zeladoria, com a subprefeitura. Guarde o protocolo."),
    ("Leve ao CONSEG", "Pedido sem resposta vira pauta, com protocolos e fotos, na reunião mensal."),
    ("Acompanhe", "Na reunião seguinte, confira o retorno e atualize a lista da rua."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Risco imediato</div><h2>Isole o local <span class="g">e peça ajuda.</span></h2>'
         + ck("cone", "Afaste as pessoas e sinalize com o que tiver à mão")
         + '<div class="alerta"><b>Risco de desabamento: Defesa Civil 199 ou Bombeiros 193. '
           'Em emergência policial, 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, SINAIS, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:60px;margin-top:26px">A calçada avisa <span class="g">antes de ceder.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Rachadura nova, piso afundando ou água minando: registre. Na sua rua, o caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Risco imediato: Defesa Civil 199 · Fonte: O Tempo · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">A calçada avisa <span class="g">antes de ceder.</span></h1>'
         '<p class="s">Rachadura nova, piso afundando ou água minando? Registre no SP156, guarde o protocolo, '
         'junte no grupo da rua e leve à reunião do CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: O Tempo, com Folhapress, 11/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, SINAIS, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1223)
