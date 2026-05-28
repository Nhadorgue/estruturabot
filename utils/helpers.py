import os

class Streamlit():
    def criar_projeto_streamlit(nome):
        estrutura = [
            f"../{nome}/src",
            f"../{nome}/assets",
            f"../{nome}/connection",
            f"../{nome}/pages",
            f"../{nome}/Documentacao",
            f"../{nome}/utils/archives",
            f"../{nome}/utils/notebooks",
        ]

        for pasta in estrutura:
            os.makedirs(pasta, exist_ok=True)

        # -------------------------
        # Conteúdos dos arquivos
        # -------------------------
        arquivos = {
            f"../{nome}/src/app.py": f"""
import os
from utils.helpers import *

def main():
                """,
            f"../{nome}/main.py": """ 
from src.app import main

if __name__ == "__main__":
    main()
            """,
            f"../{nome}/src/config.py": """
from dotenv import load_dotenv
import os 

load_dotenv()
DEBUG = os.getenv("DEBUG", "True") == "True"
            """,
            f"../{nome}/README.md": "",
            f"../{nome}/utils/notebooks/test.ipynb": "",
            f"../{nome}/connection/connection.py": "",
            f"../{nome}/requirements.txt": """
python-dotenv
            """,
            f"../{nome}/.env": "",
            f"../{nome}/.gitignore": """
pycache/
*.pyc
utils/archives
utils/notebooks

venv/
.env

*.log
logs/

.DS_Store
Thumbs.db

.vscode/
.idea/

data/
            """,
            f"../{nome}/utils/helpers.py": """
import sys
import os
import polars as pl
import pandas as pd
from sqlalchemy import create_engine
from datetime import date
from dateutil.relativedelta import relativedelta

# Sobe até a raiz do projeto e entra em src/
sys.path.append(os.path.abspath(os.path.join(os.getcwd(), '../../src')))
from config import *

hoje = date.today()

dt_Y_1 = hoje - relativedelta(years=1)
dt_Y_1_formatado = dt_Y_1.strftime('%Y-%m-%d')

# =========================
# CONEXÃO COM O BANCO
# =========================
def criar_conexao():
    conn_str = f"postgresql://{DB_PEDIDOS_CONFIG['user']}:{DB_PEDIDOS_CONFIG['password']}@{DB_PEDIDOS_CONFIG['host']}:{DB_PEDIDOS_CONFIG['port']}/{DB_PEDIDOS_CONFIG['database']}"
    return create_engine(conn_str)

engine = criar_conexao()

def consultar_informacoes(sql):
    try:
        return pl.read_database(sql, engine)
    
    except Exception as e:
        print("Erro inesperado:", e)



            """,
            f"../{nome}/utils/GUIA_GITHUB.txt": """
-PASSOS PARA SUBIR NO GITHUB-

1 - Crie um diretório/projeto no GitHub com o mesmo nome do projeto que vc quer subir (só para facilitar as coisas)
2 - Abra o diretório principal do projeto no terminal
3 - (Se for o primeiro commit) Digite "git init" para começar a preparar os arquivos para subir
4 - Digite "git add ." (vc pode trocar o '.' por algum arquivo único que vc queira subir individualmente)
5 - Digite 'git commit -m "[descrição para o seu commit]" '
6 - (Se for o primeiro commit) Digite "git remote add origin [link do diretório do GitHub no projeto criado no passo 1].git"
7 - Digite "git push -u origin main"

-PASSOS PARA PUXAR DO GITHUB-

1 - Na sua pasta em seu computador local aonde deseja salvar o projeto: Digite "git clone [diretório do projeto que vc quer clonar do GitHub para o seu pc].git"
        
            """
        }

        # -------------------------
        # Criar arquivos
        # -------------------------
        for caminho, conteudo in arquivos.items():
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(conteudo)

        print(f"Projeto '{nome}' criado com sucesso!")



class Python():
    def criar_projeto_python(nome):
        estrutura = [
            f"../{nome}/connection",
            f"../{nome}/Documentacao",
            f"../{nome}/logs",
            f"../{nome}/src",
            f"../{nome}/src/api",
            f"../{nome}/src/config",
            f"../{nome}/src/services",
            f"../{nome}/utils/archives",
            f"../{nome}/utils/notebooks",
        ]
        
        for pasta in estrutura:
            os.makedirs(pasta, exist_ok=True)


        # -------------------------
        # Conteúdos dos arquivos
        # -------------------------
        arquivos = {
            f"../{nome}/src/app.py": f"""
import os
from utils.helpers import *

def main():
                """,
            f"../{nome}/main.py": """ 
from src.app import main

if __name__ == "__main__":
    main()
            """,
            f"../{nome}/src/config.py": """
import os from dotenv 
import load_dotenv

load_dotenv()
DEBUG = os.getenv("DEBUG", "True") == "True"
                """,
            f"../{nome}/README.md": "",
            f"../{nome}/requirements.txt": """
python-dotenv
                """,
            f"../{nome}/.env": "",
            f"../{nome}/.gitignore": """
pycache/
*.pyc
utils/archives
utils/notebooks

venv/
.env

*.log
logs/

.DS_Store
Thumbs.db

.vscode/
.idea/

data/
                """,
            f"../{nome}/utils/helpers.py": "",
            f"../{nome}/utils/GUIA_GITHUB.txt": """
-PASSOS PARA SUBIR NO GITHUB-

1 - Crie um diretório/projeto no GitHub com o mesmo nome do projeto que vc quer subir (só para facilitar as coisas)
2 - Abra o diretório principal do projeto no terminal
3 - (Se for o primeiro commit) Digite "git init" para começar a preparar os arquivos para subir
4 - Digite "git add ." (vc pode trocar o '.' por algum arquivo único que vc queira subir individualmente)
5 - Digite 'git commit -m "[descrição para o seu commit]" '
6 - (Se for o primeiro commit) Digite "git remote add origin [link do diretório do GitHub no projeto criado no passo 1].git"
7 - Digite "git push -u origin main"

-PASSOS PARA PUXAR DO GITHUB-

1 - Na sua pasta em seu computador local aonde deseja salvar o projeto: Digite "git clone [diretório do projeto que vc quer clonar do GitHub para o seu pc].git"
        
            """
            }

        # -------------------------
        # Criar arquivos
        # -------------------------
        for caminho, conteudo in arquivos.items():
            with open(caminho, "w", encoding="utf-8") as f:
                f.write(conteudo)

        print(f"👍 Projeto {nome} criado com sucesso!")