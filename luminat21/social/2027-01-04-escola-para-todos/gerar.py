"""LuminaT21: escola é lugar de todo mundo (volta às aulas 2027).
Fonte: Migalhas, 21/12/2026 ("Escola indenizará por negar contraturno a criança com síndrome de Down", decisão da
10ª Câmara de Direito Civil do TJ/SC: escola de São José (SC) recusou uma criança com síndrome de Down numa atividade de
contraturno oferecida aos alunos; o tribunal entendeu que a Lei Brasileira de Inclusão se aplica e que a escola não fez
avaliação individual nem mostrou que adaptar era inviável). Direitos: Lei 13.146/2015 (LBI), art. 27 e art. 28, §1º.
Sem fotos reais: banner ilustrado do kit. Sem valores da indenização."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1]))
from semanal import gerar

ABRE = ('<div class="eb">Volta às aulas 2027</div>'
        '<h1>Escola é lugar <span>de todo mundo</span></h1>')
ABRE_P = ('<p class="t" style="font-size:34px;margin-top:24px">Uma decisão recente da Justiça reforça: a escola não pode '
          'deixar um aluno de fora de uma atividade por causa da deficiência.</p>')
FOTO_F = '<img class="foto" src="familias.jpg" style="height:440px;object-fit:cover;margin-top:26px">'

DECISAO = ('<div class="eb">O que a Justiça decidiu</div><h2>Atividade oferecida <span>a todos é de todos</span></h2>'
           '<div class="cards">'
           '<div class="c"><b>O caso</b><span>Em Santa Catarina, uma escola recusou uma criança com síndrome de Down numa atividade de contraturno oferecida aos colegas.</span></div>'
           '<div class="c"><b>A decisão</b><span>O Tribunal de Justiça entendeu que a Lei Brasileira de Inclusão vale também para essas atividades.</span></div>'
           '<div class="c d"><b>O ponto central</b><span>A escola não avaliou a criança individualmente nem mostrou que adaptar era inviável.</span></div>'
           '</div><p class="av">Fonte: Migalhas, 21/12/2026</p>')

DIREITOS = ('<div class="eb">Bom saber</div><h2>O que diz <span>a lei</span></h2>'
            '<div class="cards">'
            '<div class="c"><b>Educação inclusiva</b><span>A Lei Brasileira de Inclusão (Lei 13.146/2015) garante educação inclusiva em todos os níveis.</span></div>'
            '<div class="c"><b>Sem cobrança extra</b><span>Escola particular não pode cobrar valor adicional por causa da inclusão.</span></div>'
            '<div class="c d"><b>Guarde os registros</b><span>Peça as respostas da escola por escrito e anote datas das conversas.</span></div>'
            '</div>')

CTA = ('<h2>Dúvida sobre <span>a matrícula?</span></h2>'
       '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>A Lumina orienta as famílias e indica a quem procurar.</span></div></div>'
       '<div class="ig">Siga <b>@familiast21_zonaleste</b> e conheça a rede de famílias T21 da Zona Leste de SP</div>'
       '<p class="av">A Lumina orienta e encaminha; não substitui advogado, Defensoria Pública, médicos nem terapeutas.</p>')

SLIDES = [ABRE.replace('<h1>', '<h1 style="font-size:84px">') + FOTO_F + ABRE_P, DECISAO, DIREITOS, CTA]

RESUMO = (ABRE.replace('<h1>', '<h1 style="font-size:72px">')
          + '<div class="cards" style="margin-top:22px;gap:14px">'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">A decisão</b><span>Justiça de SC: atividade oferecida aos alunos não pode excluir quem tem deficiência.</span></div>'
          '<div class="c" style="padding:18px 28px"><b style="font-size:34px">A lei</b><span>Educação inclusiva garantida e sem cobrança extra (Lei 13.146/2015).</span></div>'
          '<div class="c d" style="padding:18px 28px"><b style="font-size:34px">Na prática</b><span>Respostas da escola por escrito e registros guardados.</span></div>'
          '</div>'
          '<div class="cta" style="margin-top:22px;padding:22px 30px"><img src="qr.svg" style="width:140px"><div><b style="font-size:46px">luminat21.org</b>'
          '<span>Fonte: Migalhas, 21/12/2026</span></div></div>')

STORY = (ABRE + '<img class="foto" src="familias.jpg" style="height:480px;object-fit:cover;margin-top:28px">'
         + '<p class="t" style="font-size:36px;margin-top:22px">A Lei Brasileira de Inclusão garante educação inclusiva. Dúvida sobre a matrícula? Converse com a Lumina.</p>'
         '<div class="cta"><img src="qr.svg"><div><b>luminat21.org</b><span>Siga @familiast21_zonaleste</span></div></div>')

FOTO = '<img class="foto" src="familias.jpg">'
REEL = [ABRE + FOTO + ABRE_P, DECISAO, DIREITOS, CTA]

if __name__ == "__main__":
    gerar(pathlib.Path(__file__).parent, SLIDES, RESUMO, STORY, REEL, estilo="acolhedor", seed=104)
