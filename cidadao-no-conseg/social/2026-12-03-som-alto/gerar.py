"""Som alto e aglomeração: a queixa da rua ganha força em grupo e na pauta do CONSEG.
Fontes: Agência SP, 28/11/2026 (operação da PM em adegas); Gazeta do Tatuapé, 20/11/2026 (CONSEG Tatuapé, 16/11/2026)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

ICONES.update({
 "som": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M11 5 6 9H3v6h3l5 4z"/><path d="M15.5 8.5a5 5 0 0 1 0 7"/><path d="M18.5 5.5a9 9 0 0 1 0 13"/></svg>',
 "relogio": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 7v5l3 2"/></svg>',
 "grupo": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="9" cy="8" r="3"/><path d="M3 20a6 6 0 0 1 12 0"/><circle cx="17" cy="9" r="2.5"/><path d="M15.5 14.2A5 5 0 0 1 21 19"/></svg>',
 "mapa": '<svg viewBox="0 0 24 24" fill="none" stroke="#e3a630" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s7-6.2 7-12a7 7 0 0 0-14 0c0 5.8 7 12 7 12z"/><circle cx="12" cy="10" r="2.5"/></svg>',
})

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: Agência SP, 28/11/2026</p>'

ABRE = ('<div class="eb">Capital paulista</div>'
        '<h1>Som alto na porta <span class="g">tira o sono da rua.</span></h1>')
ABRE_P = ('<p class="s">Entre sexta (27/11) e sábado (28/11), a PM vistoriou 154 adegas na capital. O foco: aglomerações irregulares, '
          'som alto e presença de menores em locais que vendem bebida.</p>')

GRUPO = ('<div class="eb t0">Em grupo pesa mais</div><h2>Uma queixa isolada <span class="g">vira pauta coletiva.</span></h2>'
         '<p class="s" style="font-size:34px">No CONSEG Tatuapé (16/11), a orientação da Polícia Civil para casos de bares, adegas e casas noturnas '
         'foi a denúncia coletiva: no mínimo três pessoas, pessoalmente, na delegacia.</p>'
         + ck("relogio", "Anote datas e horários do barulho")
         + ck("mapa", "Registre o endereço exato do local")
         + ck("grupo", "Combine com os vizinhos quem vai junto")
         + '<p class="f">Fonte: Gazeta do Tatuapé, 20/11/2026</p>')

PASSOS = [
    ("Organize a rua", "O grupo do WhatsApp reúne datas, horários e endereço."),
    ("Registre", "Som de bar ou adega: Psiu, pelo 156. Na hora do barulho, PM pelo 190."),
    ("Leve ao CONSEG", "O tutor apresenta a pauta à PM, à Polícia Civil e à subprefeitura."),
    ("Acompanhe", "Cobre o retorno nas reuniões seguintes."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Sossego é direito</div><h2>Rua unida <span class="g">é ouvida.</span></h2>'
         '<p class="s" style="font-size:36px">Com o Cidadão no CONSEG, a rua registra a demanda, sabe qual órgão atende '
         'e leva a pauta fundamentada à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Em emergência, ligue 190.</b> O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, GRUPO, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:56px;margin-top:26px">Som alto na porta? <span class="g">A queixa pesa mais em grupo.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">A PM vistoriou 154 adegas na capital (27 e 28/11), com foco em som alto e aglomeração. Na sua rua, o caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fontes: Agência SP; Gazeta do Tatuapé · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Som alto na porta? <span class="g">Em grupo, a queixa pesa mais.</span></h1>'
         '<p class="s">Anote datas e horários, registre no Psiu (156) e leve a pauta da rua à reunião do CONSEG.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fontes: Agência SP; Gazeta do Tatuapé</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, GRUPO, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL)
