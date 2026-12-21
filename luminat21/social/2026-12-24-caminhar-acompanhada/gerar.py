"""LuminaT21: toda família merece caminhar acompanhada (divulgação do portal e da rede de famílias, véspera de Natal).
Conteúdo baseado no próprio portal luminat21.org (Lumina 24h, Guia para Famílias por fase da vida, grupo de famílias).
Sem fotos reais: banner ilustrado do kit."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar

ABRE = ('<div class="eb">Natal em família</div>'
        '<h1>Toda família merece <span>caminhar acompanhada</span></h1>')
FOTO = '<img class="foto" src="familias.jpg">'
ABRE_P = '<p class="t" style="font-size:34px;margin-top:24px">Neste Natal e o ano todo, o LuminaT21 está perto das famílias de pessoas com síndrome de Down.</p>'

LUMINA = ('<div class="eb">Acolhimento 24h</div><h2>Dúvida não <span>tem hora</span></h2>'
          '<div class="cards">'
          '<div class="c"><b>A Lumina responde</b><span>Tire dúvidas a qualquer hora, inclusive em feriados, em linguagem simples.</span></div>'
          '<div class="c"><b>Baseada no Guia T21</b><span>Revisado por famílias que vivem a jornada.</span></div>'
          '<div class="c d"><b>Orienta e encaminha</b><span>Não substitui médicos e terapeutas, e não pede dados pessoais.</span></div>'
          '</div>')

GUIA = ('<div class="eb">Guia para Famílias</div><h2>Um passo <span>de cada vez</span></h2>'
        '<p class="t" style="font-size:34px">O que fazer, por que fazer e a quem procurar, em cada fase da vida:</p>'
        '<div class="fases"><i>0 a 1 mês</i><i>0 a 12 meses</i><i>1 a 12 anos</i><i>Adolescência e vida adulta</i><i>Acima de 40 anos</i></div>'
        '<p class="lema">Cada conquista no seu tempo <span class="heart">♥</span></p>')

CTA = ('<h2>Faça parte <span>da nossa rede</span></h2>'
       '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Converse com a Lumina e cadastre-se no grupo de famílias.</span></div></div>'
       '<div class="ig">Siga <b>@familiast21_zonaleste</b> e conheça a rede de famílias T21 da Zona Leste de SP</div>'
       '<p class="lema">Feliz Natal, com todo mundo junto <span class="heart">♥</span></p>')

FOTO_F = '<img class="foto" src="familias.jpg" style="height:470px;object-fit:cover;margin-top:26px">'
SLIDES = [ABRE.replace('<h1>', '<h1 style="font-size:80px">') + FOTO_F + ABRE_P, LUMINA, GUIA, CTA]

RESUMO = (ABRE.replace('<h1>', '<h1 style="font-size:72px">')
          + '<div class="cards" style="margin-top:22px;gap:14px">'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">A Lumina responde 24h</b><span>Dúvidas a qualquer hora, em linguagem simples.</span></div>'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">Guia para cada fase</b><span>Do primeiro mês à longevidade, com a quem procurar.</span></div>'
          '<div class="c d" style="padding:18px 28px"><b style="font-size:34px">Uma rede de famílias</b><span>@familiast21_zonaleste, na Zona Leste de SP.</span></div>'
          '</div>'
          '<div class="cta" style="margin-top:22px;padding:22px 30px"><img src="qr.svg" style="width:140px"><div><b style="font-size:46px">luminat21.org</b>'
          '<span>Orienta e encaminha; não substitui médicos e terapeutas.</span></div></div>')

STORY = (ABRE + '<img class="foto" src="familias.jpg" style="height:500px;object-fit:cover;margin-top:28px">'
         + '<p class="t" style="font-size:36px;margin-top:22px">A Lumina responde às dúvidas das famílias a qualquer hora, também no Natal.</p>'
         '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Siga @familiast21_zonaleste</span></div></div>')

REEL = [ABRE + FOTO + ABRE_P, LUMINA, GUIA, CTA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="acolhedor", seed=1224)
