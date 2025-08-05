from tkinter import *
from tkinter import ttk
import random

escolhas = ["Pedra", "Papel", "Tesoura"]

def play(user_choice):
    computer_choice = random.choice(escolhas)
    result = get_result(user_choice, computer_choice)
    result_label.config(text=f"Você: {user_choice}\nMáquina: {computer_choice}\n{result}")

def get_result(user, comp):
    if user == comp:
        return "Temos um empate!"
    elif (user == "Pedra" and comp == "Tesoura") or \
         (user == "Tesoura" and comp == "Papel") or \
         (user == "Papel" and comp == "Pedra"):
        return "Você venceu!!! B^)"
    else:
        return "Você perdeu... :^("

# Define a janela principal e seu titulo.
raiz = Tk()
raiz.title("Pedra-Papel-Tesoura")

# Segura o conteudo principal do nosso joguinho, os botoes.
mainframe = ttk.Frame(raiz, padding="3 3 12 12")
mainframe.grid(column=0, row=0, sticky=(N, W, E, S))
raiz.columnconfigure(0, weight=1)
raiz.rowconfigure(0, weight=1)

# Botões de escolha do usuário
pedra_button = ttk.Button(mainframe, text="Pedra", command=lambda: play("Pedra"))
pedra_button.grid(column=1, row=2, padx=5, pady=5)

papel_button = ttk.Button(mainframe, text="Papel", command=lambda: play("Papel"))
papel_button.grid(column=2, row=2, padx=5, pady=5)

tesoura_button = ttk.Button(mainframe, text="Tesoura", command=lambda: play("Tesoura"))
tesoura_button.grid(column=3, row=2, padx=5, pady=5)

# Label para mostrar o resultado
result_label = ttk.Label(mainframe, text="Vamos jogar?")
result_label.grid(column=1, row=1, columnspan=3, pady=10)

# Padding geral
for child in mainframe.winfo_children():
    child.grid_configure(padx=10, pady=10)

raiz.mainloop()
