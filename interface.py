import tkinter as tk
from tkinter import messagebox

LIMITE = 5
pessoas = []

def cadastrar():
    if len(pessoas) >= LIMITE:
        messagebox.showwarning("Aviso", "Deu limite de pessoas cadastradas!!")
        return

    nome_texto = entrada_nome.get().strip()
    cpf = entrada_cpf.get().strip()
    idade_texto = entrada_idade.get().strip()
    
    if not nome_texto or not cpf or not idade_texto:
        messagebox.showerror("Erro", "Preencha todos os campos!")
        return
    if any(letra.isdigit() for letra in nome_texto):
        messagebox.showerror("Erro", "O Nome não pode conter números!")
        return
    cpf_limpo = cpf.replace(".", "").replace("-", "")
    if not cpf_limpo.isdigit():
        messagebox.showerror("Erro", "O CPF deve conter apenas números!")
        return
    try:
        idade = int(idade_texto)
    except ValueError:
        messagebox.showerror("Erro", "A Idade precisa ser um número!")
        return

    pessoas.append({"nome": nome_texto, "cpf": cpf, "idade": idade_texto})

    entrada_nome.delete(0, tk.END)
    entrada_cpf.delete(0, tk.END)
    entrada_idade.delete(0, tk.END)

    messagebox.showinfo("Sucesso", "Cadastro realizado com sucesso!")

def visualizar():
    if not pessoas:
        label_resultado.config(text="> Nenhum dado encontrado!")
        return

    texto = "=== DADOS CADASTRADOS ===\n"
    for p in pessoas:
        texto += f"• {p['nome']} | CPF: {p['cpf']} | {p['idade']} anos\n"

    label_resultado.config(text=texto.strip())

def buscar():
    nome_buscar = entrada_busca.get().strip()
    if not nome_buscar:
        messagebox.showerror("Erro", "Digite um nome para buscar!")
        return

    for p in pessoas:
        if p["nome"].lower() == nome_buscar.lower():
            texto = (
                f"=== RESULTADO DA BUSCA ===\n"
                f"Nome:  {p['nome']}\n"
                f"CPF: {p['cpf']}\n"
                f"Idade: {p['idade']} anos"
            )
            label_resultado.config(text=texto)
            return

    label_resultado.config(text="> Dados nao encontrado!!!")

def nascimento():
    nome_buscar = entrada_busca.get().strip()
    if not nome_buscar:
        messagebox.showerror("Erro", "Digite um nome para calcular!")
        return

    for p in pessoas:
        if p["nome"].lower() == nome_buscar.lower():
            ano_nascimento = 2026 - int(p["idade"])
            texto = (
                f"=== CALCULO DE NASCIMENTO ===\n"
                f"Caçador: {p['nome']}\n"
                f"Idade: {p['idade']} anos\n"
                f"Nasceu em: {ano_nascimento}"
            )
            label_resultado.config(text=texto)
            return

    label_resultado.config(text="> Cadastro nao encontrados!!!")

def aplicar_hover(botao, cor_normal, cor_hover):
    botao.bind("<Enter>", lambda e: botao.config(bg=cor_hover))
    botao.bind("<Leave>", lambda e: botao.config(bg=cor_normal))

janela = tk.Tk()
janela.title("Pokédex - Cadastro de Caçadores")
janela.geometry("680x650")
janela.configure(bg="#F0F2F5")

header = tk.Frame(janela, bg="#E3350D", height=70)
header.pack(fill="x")
header.pack_propagate(False)

canvas_luzes = tk.Canvas(header, width=110, height=70, bg="#E3350D", highlightthickness=0)
canvas_luzes.pack(side="left", padx=(20, 5))
canvas_luzes.create_oval(10, 15, 50, 55, fill="#28AAFD", outline="#FFFFFF", width=3) # Lente azul
canvas_luzes.create_oval(60, 18, 72, 30, fill="#FF3B30", outline="#800000", width=1) # Luz vermelha
canvas_luzes.create_oval(78, 18, 90, 30, fill="#FFCC00", outline="#806600", width=1) # Luz amarela
canvas_luzes.create_oval(96, 18, 108, 30, fill="#4CD964", outline="#1B5E20", width=1) # Luz verde

tk.Label(
    header,
    text="CADASTRO DE CAÇADORES",
    bg="#E3350D",
    fg="#FFFFFF",
    font=("Segoe UI", 15, "bold")
).pack(side="left", padx=10)

import os

pasta_do_codigo = os.path.dirname(os.path.abspath(__file__))
caminho_png = os.path.join(pasta_do_codigo, "charizard.png")

try:
    img_pokemon = tk.PhotoImage(file=caminho_png)
    
    largura = img_pokemon.width()
    altura = img_pokemon.height()
    for x in range(largura):
        for y in range(altura):
            r, g, b = img_pokemon.get(x, y)
            if r > 240 and g > 240 and b > 240:
                img_pokemon.put("#F0F2F5", (x, y))

    label_pokemon = tk.Label(janela, image=img_pokemon, bg="#F0F2F5", bd=0)
    label_pokemon.place(relx=0.80, rely=0.62, anchor="center")
    label_pokemon.lower()
except Exception:
    pass

card = tk.Frame(
    janela,
    bg="#FFFFFF",
    highlightbackground="#D8DEE4",
    highlightthickness=1,
    padx=28,
    pady=22
)

card.pack(pady=22)

def criar_campo(pai, texto_label):
    tk.Label(
        pai,
        text=texto_label,
        bg="#FFFFFF",
        fg="#334155",
        font=("Segoe UI", 9, "bold"),
        anchor="w"
    ).pack(fill="x", pady=(6, 2))

    campo = tk.Entry(
        pai,
        bg="#F8FAFC",
        fg="#0F172A",
        font=("Segoe UI", 10),
        relief="flat",
        highlightthickness=1,
        highlightbackground="#CBD5E1",
        highlightcolor="#2A75BB",
        width=38
    )
    
    campo.pack(fill="x", ipady=5)
    return campo

entrada_nome = criar_campo(card, "NOME DO CAÇADOR")
entrada_cpf = criar_campo(card, "CPF")
entrada_idade = criar_campo(card, "IDADE")

frame_botoes_top = tk.Frame(card, bg="#FFFFFF")
frame_botoes_top.pack(fill="x", pady=(14, 6))

botao_cadastrar = tk.Button(
    frame_botoes_top,
    text="Cadastrar",
    bg="#2A75BB",
    fg="#FFFFFF",
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    cursor="hand2",
    command=cadastrar
)

botao_cadastrar.pack(side="left", expand=True, fill="x", ipady=6, padx=(0, 5))
aplicar_hover(botao_cadastrar, "#2A75BB", "#1D5A96")

botao_visualizar = tk.Button(
    frame_botoes_top,
    text="Visualizar Todos",
    bg="#FFCB05",
    fg="#1E293B",
    font=("Segoe UI", 10, "bold"),
    relief="flat",
    cursor="hand2",
    command=visualizar
)

botao_visualizar.pack(side="left", expand=True, fill="x", ipady=6, padx=(5, 0))
aplicar_hover(botao_visualizar, "#FFCB05", "#E5B500")


tk.Frame(card, bg="#E2E8F0", height=1).pack(fill="x", pady=14)

entrada_busca = criar_campo(card, "BUSCAR OU CALCULAR NASCIMENTO (DIGITE O NOME)")

frame_botoes_busca = tk.Frame(card, bg="#FFFFFF")
frame_botoes_busca.pack(fill="x", pady=(10, 14))

botao_buscar = tk.Button(
    frame_botoes_busca,
    text="Buscar Cadastro",
    bg="#E2E8F0",
    fg="#1E293B",
    font=("Segoe UI", 9, "bold"),
    relief="flat",
    cursor="hand2",
    command=buscar
)

botao_buscar.pack(side="left", expand=True, fill="x", ipady=5, padx=(0, 5))
aplicar_hover(botao_buscar, "#E2E8F0", "#CBD5E1")

botao_nascimento = tk.Button(
    frame_botoes_busca,
    text="Calcular Nascimento",
    bg="#E2E8F0",
    fg="#1E293B",
    font=("Segoe UI", 9, "bold"),
    relief="flat",
    cursor="hand2",
    command=nascimento
)
botao_nascimento.pack(side="left", expand=True, fill="x", ipady=5, padx=(5, 0))
aplicar_hover(botao_nascimento, "#E2E8F0", "#CBD5E1")

visor = tk.Frame(card, bg="#1E242B", padx=14, pady=12)
visor.pack(fill="x")

label_resultado = tk.Label(
    visor,
    text="> Aguardando comando...",
    justify="left",
    anchor="nw",
    bg="#1E242B",
    fg="#4ADE80",
    font=("Consolas", 9),
    height=6
)

label_resultado.pack(fill="both")

janela.mainloop()
