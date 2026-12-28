"""Semáforo que apaga na chuva: na hora, calma no cruzamento; se o problema se repete, a rua registra e leva ao CONSEG.
Fontes: Diário do Grande ABC, 22/12/2026 ("Chuva forte apaga semáforos e complica trânsito no bairro Jardim": chuva forte
na tarde de 22/12 apagou semáforos em cruzamentos do bairro Jardim, em Santo André; a Prefeitura enviou agentes de trânsito
de moto e equipe de manutenção; cerca de 340 mil imóveis sem energia no Grande ABC às 16h) e ABCD News, 22/12/2026
(semáforos apagados e alagamentos em várias cidades do Grande ABC; orientação de tratar o cruzamento apagado como parada)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "pare": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M8 2h8l6 6v8l-6 6H8l-6-6V8z"/><path d="M8 12h8"/></svg>',
 "pedestre": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="13" cy="4" r="2"/><path d="M9 21l2-6 3 3v3"/><path d="M8 11l3-3 3 1 2 3"/><path d="M11 8l-1 5"/></svg>',
 "agente": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="6" r="3"/><path d="M5 21v-3a7 7 0 0 1 14 0v3"/><path d="M19 4l2-1"/></svg>',
 "camera": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 8h3l2-3h6l2 3h3v11H4z"/><circle cx="12" cy="13" r="3.5"/></svg>',
 "doc": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M6 2h9l5 5v15H6z"/><path d="M14 2v6h6"/><path d="M9 13h7M9 17h5"/></svg>',
 "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: Diário do Grande ABC, 22/12/2026</p>'

ABRE = ('<div class="eb">Bairro Jardim, Santo André</div>'
        '<h1>Semáforo apagou? <span class="g">A rua anota e cobra.</span></h1>')
ABRE_P = ('<p class="s">Na chuva forte de 22/12, semáforos ficaram apagados em cruzamentos movimentados do bairro. '
          'A Prefeitura enviou agentes de trânsito e equipe de manutenção para organizar o fluxo.</p>')

NA_HORA = ('<div class="eb t0">Na hora</div><h2>Cruzamento apagado <span class="g">pede calma.</span></h2>'
           + ck("pare", "Reduza e pare antes de cruzar")
           + ck("olho", "Avance só quando houver segurança")
           + ck("pedestre", "Pedestre: atravesse só com o carro parado")
           + ck("agente", "Havendo agente de trânsito, siga o sinal dele"))

REPETE = ('<div class="eb t0">Se apaga toda chuva</div><h2>Ponto que se repete <span class="g">vira lista da rua.</span></h2>'
          + ck("semaforo", "Anote o cruzamento, o dia e a hora")
          + ck("camera", "Foto ou vídeo de longe, sem placas nem rostos")
          + ck("doc", "Guarde o protocolo de cada pedido")
          + ck("relogio", "Registre quando voltou a funcionar"))

PASSOS = [
    ("Organize a rua", "No grupo do WhatsApp, o tutor junta datas, fotos e protocolos do cruzamento."),
    ("Registre no órgão certo", "Semáforo é trânsito: em SP, a CET, pelo SP156; nas outras cidades, o órgão de trânsito da prefeitura."),
    ("Leve ao CONSEG", "Com o histórico em mãos, a rua leva o cruzamento perigoso à reunião mensal da região."),
    ("Acompanhe", "Na reunião seguinte, confira o retorno e atualize a lista da rua."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Trânsito mais seguro</div><h2>Rua organizada <span class="g">é ouvida.</span></h2>'
         '<p class="s" style="font-size:36px">Com o histórico do cruzamento, a rua mostra quantas vezes o problema se repetiu '
         'e leva a pauta, bem fundamentada, à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, NA_HORA, REPETE, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:60px;margin-top:26px">Semáforo apagou? <span class="g">A rua anota e cobra.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Na hora: reduza, pare e avance só com segurança. Se o cruzamento apaga toda chuva:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fonte: Diário do Grande ABC · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Semáforo apagou? <span class="g">A rua anota e cobra.</span></h1>'
         '<p class="s">Na hora, reduza e pare antes de cruzar. Se o problema se repete, anote cruzamento, data e protocolo e leve a pauta ao CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fonte: Diário do Grande ABC, 22/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, NA_HORA, REPETE, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1229)
