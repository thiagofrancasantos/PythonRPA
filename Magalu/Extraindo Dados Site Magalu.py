from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

import pyautogui as tempoEspera
import pyautogui as funcoesTeclado

navegador = opcoesSelenium.Chrome()
navegador.maximize_window()
# Preparando o site
navegador.get("https://www.magazineluiza.com.br/")

# Por este:
campo_pesquisa = WebDriverWait(navegador, 20).until(
    EC.presence_of_element_located((By.ID, "inpHeaderSearch"))
)
campo_pesquisa.send_keys("teclado mecanico")

# Tempo para o computador processas as informações
tempoEspera.sleep(5)

# Apertando a tecla do teclado enter para pesquisar o produto
funcoesTeclado.press("enter")

# Tempo para o computador processas as informações
tempoEspera.sleep(10)

