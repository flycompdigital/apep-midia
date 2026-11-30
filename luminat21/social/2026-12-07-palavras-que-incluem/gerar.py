"""LuminaT21: palavras que incluem (linguagem respeitosa sobre síndrome de Down).
Divulgação do portal luminat21.org (Lumina) e do perfil @familiast21_zonaleste. Sem fotos reais."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar

ABRE = ('<div class="eb">Linguagem que respeita</div>'
        '<h1>Palavras <span>que incluem</span></h1>')
FOTO = '<img class="foto" src="familias.jpg">'

PESSOA = ('<div class="eb">Primeiro, a pessoa</div><h2>Como falar <span>com respeito</span></h2>'
          '<div class="cards">'
          '<div class="c"><b>Diga: pessoa com síndrome de Down</b><span>A pessoa vem antes da condição.</span></div>'
          '<div class="c d"><b>Evite: "portador"</b><span>A síndrome não é algo que se carrega ou se tira.</span></div>'
          '<div class="c d"><b>Evite: "sofre de"</b><span>Síndrome de Down é uma condição genética, não um sofrimento.</span></div>'
          '</div>')

SABIA = ('<div class="eb">Você sabia?</div><h2>T21, Down <span>e cada pessoa</span></h2>'
         '<div class="cards">'
         '<div class="c"><b>T21 = trissomia do 21</b><span>A pessoa tem três cópias do cromossomo 21, em vez de duas.</span></div>'
         '<div class="c"><b>Down, com D maiúsculo</b><span>O nome homenageia o médico inglês John Langdon Down, que descreveu a síndrome em 1866.</span></div>'
         '<div class="c d"><b>Cada pessoa é única</b><span>Com seus gostos, talentos e o seu próprio ritmo.</span></div>'
         '</div>')

CTA = ('<h2>Informação <span>que acolhe</span></h2>'
       '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Tire suas dúvidas com a Lumina, a qualquer hora.</span></div></div>'
       '<div class="ig">Siga <b>@familiast21_zonaleste</b> e conheça a rede de famílias T21 da Zona Leste de SP</div>'
       '<p class="lema">A luz do amor <span class="heart">♥</span> a força da inclusão.</p>')

SLIDES = [ABRE + FOTO, PESSOA, SABIA, CTA]

RESUMO = (ABRE.replace('<h1>', '<h1 style="font-size:76px">')
          + '<div class="cards" style="margin-top:22px;gap:14px">'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">Diga: pessoa com síndrome de Down</b><span>A pessoa vem antes da condição.</span></div>'
          '<div class="c d" style="padding:18px 28px"><b style="font-size:34px">Evite "portador" e "sofre de"</b><span>A síndrome não se carrega e não é sofrimento: é uma condição genética.</span></div>'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">T21 = trissomia do 21</b><span>Três cópias do cromossomo 21. Down, com D maiúsculo, homenageia o médico John Langdon Down.</span></div>'
          '</div>'
          '<div class="cta" style="margin-top:22px;padding:22px 30px"><img src="qr.svg" style="width:140px"><div><b style="font-size:46px">luminat21.org</b>'
          '<span>Dúvidas? Converse com a Lumina.</span></div></div>')

STORY = (ABRE + FOTO + '<p class="t">Diga "pessoa com síndrome de Down". A pessoa vem antes da condição.</p>'
         '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Siga @familiast21_zonaleste</span></div></div>')

REEL = [ABRE + FOTO, PESSOA, SABIA, CTA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL)
