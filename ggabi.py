import flet as gabi
import csv


def main(page:gabi.Page):
    page.title = "Cadatro longin"
    page.theme_mode = "dark"
    def clique (e):
        valor_login = texto_login.value
        valor_senha = texto_senha.value
        print(valor_login,valor_senha)
        with open("dados3.csv","a",newline = "") as arquivo:
            escrever=csv.writer(arquivo)
            escrever.writerow([valor_login,valor_senha])

    texto_login = gabi.TextField(label="login")
    texto_senha = gabi.TextField(label="senha",password=True,can_reveal_password=True)

    botao = gabi.ElevatedButton("Cadastro",on_click=clique)

    page.add(texto_login,texto_senha,botao)



gabi.app(target=main)