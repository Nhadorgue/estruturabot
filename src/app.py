import os
from utils.helpers import Streamlit, Python

tipos_projeto = {
    1: "Streamlit",
    2: "Python",
    
}


def main():
    print("🚀 Projeto estruturabot iniciado com sucesso!")

    print("""
             ________________________________________
            |                                        |
            |  INÍCIO - FLUXO DE CRIAÇÃO DE PROJETO  |
            |________________________________________|
            """)
    
    tp_projeto = print("""
        \n- Digite o número correspondente ao tipo de projeto:
    """)

    for opcao in tipos_projeto:
        print(f"""{opcao} - {tipos_projeto[opcao]}""")

    tp_projeto = ''
    
    while tp_projeto == '':
        try:
            tp_projeto = int(input("Tipo:"))

        except ValueError:
            print("Digite um número inteiro!!!")

    if tp_projeto == 1 or tp_projeto == 2:
        print(f"""\n|{" " * 3 + tipos_projeto[tp_projeto]} - ESTRUTURAR PROJETO{" " * 3}|""")
        
        nome_projeto = input("Nome do projeto: ")

        if tp_projeto == 1:
            Streamlit.criar_projeto_streamlit(nome_projeto)

        else:
            Python.criar_projeto_python(nome_projeto)

        print(f"""|   {tipos_projeto[tp_projeto]} - PROJETO ESTRUTURADO   |""")

    else:
        print("OPÇÃO INVÁLIDA!!! CANCELANDO...")

    print(f"\n🚨 O projeto {nome_projeto} encontra-se no mesmo nível que o projeto estruturabot!🚨")
 
    print("""
             ________________________________________
            |                                        |
            |    FIM - FLUXO DE CRIAÇÃO DE PROJETO   |
            |________________________________________|
            """)
