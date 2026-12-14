"""LuminaT21: festas de fim de ano com lugar para todos.
Fonte: Instituto Mano Down, 11/12/2026 ("Como tornar as festas de fim de ano mais inclusivas"). Sem fotos reais: banner ilustrado do kit."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar

ABRE = ('<div class="eb">Fim de ano</div>'
        '<h1>Festa boa <span>tem lugar para todos</span></h1>')
FOTO = '<img class="foto" src="familias.jpg">'
FONTE = '<p class="av">Fonte: Instituto Mano Down</p>'

ANTES = ('<div class="eb">Antes da festa</div><h2>Combine <span>com calma</span></h2>'
         '<div class="cards">'
         '<div class="c"><b>Conte como vai ser</b><span>Explique antes quem vem, onde vai ser e quanto tempo vai durar.</span></div>'
         '<div class="c"><b>Pergunte e ouça</b><span>O que a pessoa quer fazer? Respeite as escolhas e o tempo de cada um.</span></div>'
         '<div class="c d"><b>Um cantinho mais calmo</b><span>Menos barulho e um lugar para descansar, se precisar.</span></div>'
         '</div>')

DURANTE = ('<div class="eb">Durante a festa</div><h2>Participar, <span>não só estar</span></h2>'
           '<div class="cards">'
           '<div class="c"><b>Uma tarefa de verdade</b><span>Ajudar numa receita, arrumar a mesa, escolher a música, receber os convidados.</span></div>'
           '<div class="c"><b>Sem superproteção</b><span>Apoio quando precisar, sem decidir pela pessoa.</span></div>'
           '<div class="c d"><b>Sem cobranças</b><span>Cada um participa do seu jeito e no seu ritmo.</span></div>'
           '</div>')

CTA = ('<h2>Dúvidas? <span>A Lumina ajuda</span></h2>'
       '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Informação acolhedora para famílias T21, a qualquer hora.</span></div></div>'
       '<div class="ig">Siga <b>@familiast21_zonaleste</b> e conheça a rede de famílias T21 da Zona Leste de SP</div>'
       '<p class="lema">Boas festas, com todo mundo junto <span class="heart">♥</span></p>')

SLIDES = [ABRE + FOTO + FONTE, ANTES, DURANTE, CTA]

RESUMO = (ABRE.replace('<h1>', '<h1 style="font-size:76px">')
          + '<div class="cards" style="margin-top:22px;gap:14px">'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">Combine com calma</b><span>Conte antes como vai ser e ouça o que a pessoa quer.</span></div>'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">Um cantinho mais calmo</b><span>Menos barulho e um lugar para descansar.</span></div>'
          '<div class="c d" style="padding:18px 28px"><b style="font-size:34px">Participar, não só estar</b><span>Uma tarefa de verdade, sem superproteção nem cobranças.</span></div>'
          '</div>'
          '<div class="cta" style="margin-top:22px;padding:22px 30px"><img src="qr.svg" style="width:140px"><div><b style="font-size:46px">luminat21.org</b>'
          '<span>Dúvidas? Converse com a Lumina.</span></div></div>'
          '<p class="av" style="margin-top:14px">Fonte: Instituto Mano Down</p>')

STORY = (ABRE + '<img class="foto" src="familias.jpg" style="height:500px;object-fit:cover;margin-top:28px">'
         + '<p class="t" style="font-size:36px;margin-top:22px">Combine com calma, ouça a pessoa e deixe todo mundo participar.</p>'
         '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Siga @familiast21_zonaleste</span></div></div>')

REEL = [ABRE + FOTO + FONTE, ANTES, DURANTE, CTA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="acolhedor", seed=1217)
