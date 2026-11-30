"""Iluminação apagada: protocolo aberto não é problema resolvido. Organizar, registrar, levar ao CONSEG e acompanhar.
Fonte: Gazeta do Tatuapé, 20/11/2026 (reunião do CONSEG Tatuapé de 16/11/2026)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "lampada": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M12 2a7 7 0 0 0-4 12.7V16h8v-1.3A7 7 0 0 0 12 2z"/></svg>',
 "grupo": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/></svg>',
 "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 7h3l2-3h6l2 3h3a1 1 0 0 1 1 1v11a1 1 0 0 1-1 1H4a1 1 0 0 1-1-1V8a1 1 0 0 1 1-1z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "protocolo": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="3" width="14" height="18" rx="2"/><path d="M9 8h6M9 12h6M9 16h3"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: Gazeta do Tatuapé, 20/11/2026</p>'

ABRE = ('<div class="eb">CONSEG Tatuapé, zona leste de SP</div>'
        '<h1>Protocolo aberto <span class="g">não é problema resolvido.</span></h1>')
ABRE_P = ('<p class="s">Na reunião de 16/11, participantes relataram a iluminação deficiente na passarela da estação '
          'Tatuapé do Metrô. Segundo eles, há protocolos anteriores, mas a troca das lâmpadas ainda não foi feita.</p>')

REGISTRO = ('<div class="eb t0">Ponto apagado</div><h2>Um pedido bem feito <span class="g">começa na rua.</span></h2>'
            + ck("mapa", "Endereço e referência de cada ponto")
            + ck("camera", "Foto de dia e à noite")
            + ck("protocolo", "Registro no 156, com protocolo guardado")
            + ck("grupo", "Vizinhos registrando o mesmo ponto")
            + '<p class="s" style="font-size:34px">Na mesma reunião, a GCM lembrou que os registros no SP156 ajudam a identificar áreas prioritárias.</p>')

PASSOS = [
    ("Organize a rua", "O grupo do WhatsApp lista os pontos apagados, com foto."),
    ("Registre no 156", "Peça o reparo da iluminação pública e guarde cada protocolo."),
    ("Leve ao CONSEG", "O tutor apresenta a lista com os protocolos na reunião mensal."),
    ("Acompanhe", "Sem solução, a pauta volta na reunião seguinte."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Acompanhar faz andar</div><h2>Cada protocolo <span class="g">tem que ter resposta.</span></h2>'
         '<p class="s" style="font-size:36px">No Cidadão no CONSEG, cada demanda fica registrada com o órgão que atende, '
         'e a rua vê o que segue sem resposta para cobrar na próxima reunião.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, REGISTRO, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:56px;margin-top:26px">Protocolo aberto <span class="g">não é problema resolvido.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">No CONSEG Tatuapé (16/11), participantes relataram a passarela do Metrô mal iluminada, '
          'com protocolos anteriores e lâmpadas ainda sem troca. O caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fonte: Gazeta do Tatuapé · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Poste apagado? <span class="g">Protocolo e pauta no CONSEG.</span></h1>'
         '<p class="s">Registre no 156, guarde o protocolo, leve à reunião mensal e acompanhe até a luz voltar.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Caso do Tatuapé: Gazeta do Tatuapé, 20/11/2026</p>')

REEL = [
    LG + ABRE + ABRE_P + FONTE,
    REGISTRO,
    CAMINHO,
    FECHA,
]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL)
