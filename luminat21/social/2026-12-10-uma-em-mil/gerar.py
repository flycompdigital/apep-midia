"""LuminaT21: "Uma em Mil", longa documental codirigido por um artista com síndrome de Down, chega aos cinemas.
Fontes: Jornal do Comércio, 03/12/2026; Alô Alô Bahia, 05/12/2026. Sem fotos reais: banner ilustrado do kit."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar

ABRE = ('<div class="eb">Cinema e inclusão</div>'
        '<h1>"Uma em Mil" <span>chega aos cinemas</span></h1>')
FOTO = '<img class="foto" src="familias.jpg">'
FONTE = '<p class="av">Fontes: Jornal do Comércio; Alô Alô Bahia</p>'

FILME = ('<div class="eb">O filme</div><h2>Uma família, <span>duas gerações</span></h2>'
         '<div class="cards">'
         '<div class="c"><b>Codireção de um artista com síndrome de Down</b><span>Tiago Rubert, de 27 anos, dirige o documentário ao lado do irmão, Jonatas.</span></div>'
         '<div class="c"><b>Duas gerações com T21</b><span>Tiago e o tio Cleber, no interior do Rio Grande do Sul: autonomia, família e inclusão.</span></div>'
         '<div class="c d"><b>Estreia em 3 de dezembro</b><span>Dia Internacional das Pessoas com Deficiência, com sessões em capitais ao longo do mês.</span></div>'
         '</div>')

PREMIOS = ('<div class="eb">Reconhecimento</div><h2>Um filme <span>premiado</span></h2>'
           '<div class="cards">'
           '<div class="c"><b>Festival do Rio</b><span>Melhor longa-metragem na Mostra Novos Rumos.</span></div>'
           '<div class="c"><b>Festival de Gramado</b><span>Três troféus na Mostra Gaúcha: direção, roteiro e montagem.</span></div>'
           '<div class="c d"><b>Representatividade importa</b><span>Ver pessoas com síndrome de Down contando a própria história, também atrás da câmera.</span></div>'
           '</div>')

CTA = ('<h2>Informação <span>que acolhe</span></h2>'
       '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Tire suas dúvidas com a Lumina, a qualquer hora.</span></div></div>'
       '<div class="ig">Siga <b>@familiast21_zonaleste</b> e conheça a rede de famílias T21 da Zona Leste de SP</div>'
       '<p class="lema">A luz do amor <span class="heart">♥</span> a força da inclusão.</p>')

SLIDES = [ABRE + FOTO + FONTE, FILME, PREMIOS, CTA]

RESUMO = (ABRE.replace('<h1>', '<h1 style="font-size:76px">')
          + '<div class="cards" style="margin-top:22px;gap:14px">'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">Codirigido por um artista com síndrome de Down</b><span>Tiago Rubert, 27 anos, ao lado do irmão Jonatas.</span></div>'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">Duas gerações com T21</b><span>Tiago e o tio Cleber: autonomia, família e inclusão.</span></div>'
          '<div class="c d" style="padding:18px 28px"><b style="font-size:34px">Premiado no Festival do Rio e em Gramado</b><span>Estreou em 3/12, com sessões em capitais em dezembro.</span></div>'
          '</div>'
          '<div class="cta" style="margin-top:22px;padding:22px 30px"><img src="qr.svg" style="width:140px"><div><b style="font-size:46px">luminat21.org</b>'
          '<span>Dúvidas? Converse com a Lumina.</span></div></div>'
          '<p class="av" style="margin-top:14px">Fontes: Jornal do Comércio; Alô Alô Bahia</p>')

STORY = (ABRE + '<img class="foto" src="familias.jpg" style="height:500px;object-fit:cover;margin-top:28px">'
         + '<p class="t" style="font-size:36px;margin-top:22px">Documentário codirigido por um artista com síndrome de Down.</p>'
         '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Siga @familiast21_zonaleste</span></div></div>')

REEL = [ABRE + FOTO + FONTE, FILME, PREMIOS, CTA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="acolhedor", seed=1210)
