# 🚀 Gerador de Estrutura de Projetos Python

## 📌 Sobre o projeto

Este projeto tem como objetivo **automatizar a criação de estruturas padronizadas de projetos em Python**, permitindo iniciar novos projetos de forma rápida, organizada e escalável.

Com apenas alguns inputs no terminal, o sistema cria automaticamente:

- 📁 Estrutura de pastas organizada
- 📄 Arquivos essenciais já configurados
- ⚙️ Arquivos de configuração (.env, requirements, etc.)
- 🧠 Base pronta para desenvolvimento

Ele suporta atualmente dois tipos de projetos:

- 🖥️ **Streamlit** (focado em dashboards e aplicações web)
- 🐍 **Python padrão** (scripts, APIs, automações, etc.)

---

## ⚙️ Tecnologias utilizadas

- **Python 3**
- Biblioteca padrão:
  - `os` → criação de diretórios e arquivos
- Configuração de ambiente:
  - `python-dotenv`

---

## 🧠 Como funciona

Ao executar o script, o usuário escolhe:

1. Tipo de projeto
2. Nome do projeto

A partir disso, o sistema:

✅ Cria toda a estrutura de diretórios  
✅ Gera arquivos base automaticamente  
✅ Aplica boas práticas de organização  
✅ Deixa o projeto pronto para versionamento no GitHub  

---

## 📂 Estrutura gerada

### 🔹 Para projetos Streamlit
```text
nome_projeto/
│
├── src/
│ ├── app.py
│ └── config.py
│
├── assets/
├── connection/
├── pages/
├── Documentacao/
│
├── utils/
│ ├── archives/
│ ├── notebooks/
│ ├── helpers.py
│ └── GUIA_GITHUB.txt
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

### 🔹 Para projetos Python
```text
nome_projeto/
│
├── src/
│ ├── app.py
│ ├── config.py
│ ├── api/
│ ├── services/
│ └── config/
│
├── connection/
├── Documentacao/
├── logs/
│
├── utils/
│ ├── archives/
│ ├── notebooks/
│ ├── helpers.py
│ └── GUIA_GITHUB.txt
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ▶️ Como executar

1. Clone ou baixe o projeto
2. Execute o script principal:
```bash
python nome_do_arquivo.py
```

3. Escolha o tipo de projeto:
```text
1 - Streamlit
2 - Python
```

4. Digite o nome do projeto

✨ Pronto! Sua estrutura será criada automaticamente.

---

## 📦 Arquivos gerados automaticamente
- `app.py` → ponto de entrada do projeto
- `config.py` → configuração com variáveis de ambiente
- `.env` → variáveis sensíveis
- `.gitignore` → arquivos ignorados no Git
- `requirements.txt` → dependências
- `GUIA_GITHUB.txt` → passo a passo para subir no GitHub

---

## 💡 Diferenciais
- ⚡ Ganho de produtividade na criação de projetos
- 📐 Padronização de estrutura
- 🧩 Fácil adaptação para novos tipos de projeto
- 🧑‍💻 Ideal para quem cria muitos projetos (freelancer/dev)

---

## 🔮 Possíveis melhorias futuras
- Adicionar suporte a:
    - 🧪 Testes automatizados (pytest)
    - 🌐 APIs (FastAPI / Flask)
    - 🐳 Docker
- Interface gráfica (GUI)
- Templates personalizados
- Integração direta com GitHub API

---

## 🤝 Contribuição
Sinta-se à vontade para contribuir com melhorias, sugestões ou novos templates de projeto!

---

## 📜 Licença
Este projeto pode ser utilizado livremente para fins de estudo e produtividade.

---

> **💭 "Qualquer pessoa que para de aprender é velha, seja aos 20 ou aos 80. Qualquer pessoa que continua aprendendo permanece jovem."**  
> — *Henry Ford* 🚀