# APEP Brasil · mídia e documentos públicos

Repositório público da APEP Brasil (Associação Poder Emana do Povo) com tudo o que é público nos projetos da associação: cópias dos dados oficiais que os sites usam (para não dependermos de terceiros), posts de redes sociais e materiais impressos.

## Projetos

| Pasta | Projeto | O que tem |
|---|---|---|
| `cidadao-no-conseg/` | Cidadão no CONSEG (https://cidadaonoconseg.com.br/sp), que faz parte dos CONSEGs no Brasil (https://con.seg.br) com a Mesa do CONSEG (https://mesadoconseg.com.br/sp) | Dados públicos dos CONSEGs de São Paulo (`dados-ssp/`), coletores (`scripts/`), documentos, posts, impressos e marca. Detalhes em `cidadao-no-conseg/README.md`. |
| `luminat21/` | LuminaT21 (https://luminat21.org) | Identidade visual, posts e materiais de divulgação. |
| `apep/` | APEP Brasil (https://apepbrasil.org) | Cartão e camiseta (`out/`), fontes (`src/`) e o gerador (`render.py`). |
| `musica/` | Posts com vídeo | `trilha.py`: trilha de fundo original dos Reels. |

`ler_legenda.py` imprime uma seção de um `legenda.md` de post (por exemplo, `"## Instagram"`).

## Dados públicos da SSP-SP

- Fonte: portal da Coordenadoria Estadual dos CONSEG (SSP-SP), seções Localize, Downloads e História.
- A rotina `.github/workflows/atualizar-ssp.yml` roda toda segunda-feira (3h13 em Brasília) e também pode ser disparada à mão. Quando algo muda, ela abre um PR para revisão; nada vai direto para a `main`.
- Última cópia na `main`: 15/12/2026 (446 CONSEGs).
- Os sites leem estes arquivos; a base de conhecimento abre primeiro a cópia daqui e, sem ela, a fonte oficial.

## Regras

- Só conteúdo público. Nada de dados pessoais além do que o poder público já publica (dos presidentes dos CONSEGs, a foto que a SSP publica; dos demais cargos, só nome e cargo).
- Sem fotos de crianças da família.
- Obras com autor (livros, monografias, músicas) não são copiadas: só o título e o link da fonte.

Mantido pela APEP Brasil, associação civil sem fins lucrativos e apartidária. Desenvolvido pela FlyComp Digital.
