"""Imprime o texto exato de uma seção de um legenda.md (do título até a próxima linha "## ").
Uso: python3 ler_legenda.py <caminho/legenda.md> "## Instagram"
"""
import sys, pathlib

arq, secao = pathlib.Path(sys.argv[1]), sys.argv[2].strip()
linhas, dentro, saida = arq.read_text(encoding="utf-8").splitlines(), False, []
for ln in linhas:
    if ln.strip() == secao:
        dentro = True
        continue
    if dentro and ln.startswith("## "):
        break
    if dentro:
        saida.append(ln)
texto = "\n".join(saida).strip()
if not texto:
    sys.exit(f"Seção {secao!r} não encontrada ou vazia em {arq}")
print(texto)
