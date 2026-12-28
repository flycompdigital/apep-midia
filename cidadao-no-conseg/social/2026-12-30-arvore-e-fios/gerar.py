"""Árvore de risco: a rua identifica os sinais, pede avaliação antes do próximo temporal e leva a pauta ao CONSEG.
Fonte: G1 São Paulo, 25/12/2026 ("Árvore cai sobre dois carros e arrasta fios no Jaraguá, na Zona Norte de SP": na noite
de Natal, árvore de grande porte caiu sobre dois carros estacionados e arrastou fios energizados; moradores de quatro casas
ficaram impedidos de sair; sem feridos; Corpo de Bombeiros cortou a árvore; segundo o CGE, a chuva de dezembro chegou a
251,7 mm, cerca de 36,8% acima dos 184 mm esperados para o mês)."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar, ck, passos, ICONES

LG = '<img class="lg" src="cidadao-no-conseg-assinatura.svg">'
FONTE = '<p class="f">Fonte: G1 São Paulo, 25/12/2026</p>'

ABRE = ('<div class="eb">Jaraguá, Zona Norte de SP</div>'
        '<h1>Árvore de risco: <span class="g">a rua avisa antes.</span></h1>')
ABRE_P = ('<p class="s">Na noite de Natal, uma árvore de grande porte caiu sobre dois carros e arrastou fios. '
          'Moradores de quatro casas ficaram sem conseguir sair. Ninguém se feriu, e os Bombeiros cortaram a árvore.</p>')

SINAIS = ('<div class="eb t0">Fique de olho</div><h2>Sinais de que <span class="g">a árvore pede avaliação.</span></h2>'
          + ck("arvore", "Inclinada ou com rachaduras no tronco")
          + ck("oco", "Tronco oco, podre ou com cupim")
          + ck("fio", "Galhos encostando na fiação")
          + ck("calcada", "Raízes levantando a calçada"))

CHUVA = ('<div class="eb t0">Dezembro chuvoso</div><div class="big" style="margin-top:20px">+37%</div>'
         '<h2 style="font-size:60px">de chuva na capital <span class="g">em dezembro.</span></h2>'
         '<p class="s" style="font-size:36px">Segundo o CGE, até o Natal choveu cerca de 37% acima do esperado para o mês. '
         'Com solo encharcado e vento, é hora de pedir a avaliação antes do próximo temporal.</p>')

PASSOS = [
    ("Organize a rua", "No grupo do WhatsApp, o tutor lista as árvores com foto, data e local aproximado."),
    ("Registre no órgão certo", "Avaliação e poda: em SP, a subprefeitura, pelo SP156. Galho na fiação: a distribuidora de energia."),
    ("Leve ao CONSEG", "Com a lista e os protocolos, a rua leva a pauta à reunião mensal da região."),
    ("Acompanhe", "Na reunião seguinte, confira o retorno e atualize a lista da rua."),
]
CAMINHO = '<div class="eb t0">O caminho</div>' + passos(PASSOS)

FECHA = ('<div class="eb t0">Rua prevenida</div><h2>Rua organizada <span class="g">é ouvida.</span></h2>'
         '<p class="s" style="font-size:36px">Com a lista das árvores e os protocolos, a rua leva a pauta, bem fundamentada, '
         'à reunião mensal do CONSEG da região.</p>'
         '<div class="alerta"><b>Árvore caída ou fio no chão:</b> afaste-se e ligue 193. <b>Em emergência, ligue 190.</b> '
         'O Cidadão no CONSEG não é canal de emergência.</div>'
         '<span class="btn">cidadaonoconseg.com.br</span>')

SLIDES = [LG + ABRE + ABRE_P + FONTE, SINAIS, CHUVA, CAMINHO, FECHA]

RESUMO = (LG + '<h2 style="font-size:60px;margin-top:26px">Árvore de risco: <span class="g">a rua avisa antes.</span></h2>'
          '<p class="s" style="font-size:30px;margin-top:12px">Inclinada, oca, com galho na fiação ou raiz na calçada? O caminho:</p>'
          + passos(PASSOS, compacto=True)
          + '<p class="f" style="margin-top:16px">Fio no chão: afaste-se e ligue 193 · Fonte: G1 São Paulo · <span class="g">cidadaonoconseg.com.br</span></p>')

STORY = (LG + '<h1 style="margin-top:40px">Árvore de risco: <span class="g">a rua avisa antes.</span></h1>'
         '<p class="s">Árvore inclinada, oca ou com galhos na fiação? Registre o pedido de avaliação e leve a pauta ao CONSEG antes do próximo temporal.</p>'
         '<span class="btn">cidadaonoconseg.com.br</span><p class="f">Fio no chão: afaste-se e ligue 193<br>Fonte: G1 São Paulo, 25/12/2026</p>')

REEL = [LG + ABRE + ABRE_P + FONTE, SINAIS, CHUVA, CAMINHO, FECHA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="civico", seed=1230)
