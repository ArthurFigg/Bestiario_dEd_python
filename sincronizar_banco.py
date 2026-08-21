"""Popula bestiario_combate.db sem o menu interativo — rodado só no build do Render.

O banco é artefato regenerável e fica fora do git (ver CLAUDE.md, "Estrutura de
arquivos"); no deploy ele nasce vazio a cada build, e este script o preenche antes
do uvicorn subir.
"""

from bestiario.banco import criar_base_de_dados
from bestiario.cliente_api import sincronizar_base_completa

if __name__ == "__main__":
    conexao = criar_base_de_dados()
    sincronizar_base_completa(conexao)
    print("Banco sincronizado para o deploy.")
