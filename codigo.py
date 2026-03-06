#   bibliotecas = pacotes de código
# pip install pyautogui

import pyautogui
import time

# pyautogui.click -> clica
# pyautogui.write -> escreve um texto
# pyautogui.press -> aperta uma tecla
# pyautogui.hotkey -> aperta um atalho (hotkey)
pyautogui.PAUSE = 0.5
link = "https://dlp.hashtagtreinamentos.com/python/intensivao/login"
#  passo a passo do seu programa
# Passo 1: entrar no sistema da empresa
#  abriria o navegador
pyautogui.press("win")
pyautogui.write("chrome")
pyautogui.press("enter")

# Passo 2: fazer login
pyautogui.write(link)
pyautogui.press("enter")
 # fazer uma pausa maior pro site carregar
time.sleep(3)
# clicar no campo d email
pyautogui.click(x=866, y=412)
pyautogui.write("veniciusmarconeteste@gmail.com")
pyautogui.press("tab") #passar para proximo campo
pyautogui.write("teste")
pyautogui.press("tab") #passar para proximo campo 
pyautogui.press("enter")
# fazer uma pausa maior pro site carregar
time.sleep(4)


# passo 3: Abrir a base de dados (importr o arquivo)
#  pip install pandas openpyxl
import pandas

tabela = pandas.read_csv("produtos.csv")
print(tabela)

#para cada linha na minha tabela eu vou escrever este codigo todo
for linha in tabela.index:
    # passo 4: cadastrar 1 produto
    #Código
    pyautogui.click(x=682, y=298) #clicar no campo do código do produto
    codigo = str(tabela.loc[linha, "codigo"])
    pyautogui.write(codigo)
    pyautogui.press("tab") # passar para proximo campo 
    #marca
    marca = str(tabela.loc[linha, "marca"])
    pyautogui.write(marca)
    pyautogui.press("tab")
    #tipo
    tipo = str(tabela.loc[linha, "tipo"])
    pyautogui.write(tipo)
    pyautogui.press("tab")
    #categoria
    categoria = str(tabela.loc[linha, "categoria"])
    pyautogui.write(categoria)
    pyautogui.press("tab")
    #preco
    preco = str(tabela.loc[linha, "preco_unitario"])
    pyautogui.write(preco)
    pyautogui.press("tab")
    #custo
    custo = str(tabela.loc[linha, "custo"])
    pyautogui.write(custo)
    pyautogui.press("tab")
    #obs
    obs = str(tabela.loc[linha, "obs"])
    if obs != "nan":
        pyautogui.write(obs)
    pyautogui.press("tab") # passar para o botao enviar

    pyautogui.press("enter") # clicou no enviar

    #voltar para o inicio da tela
    pyautogui.scroll(5000000)

# Passo 5: repetir o passo 4 ate acabar a lista de produtos



