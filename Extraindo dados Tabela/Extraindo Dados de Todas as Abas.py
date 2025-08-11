from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.by import By
import pyautogui as tempoEspera

navegador = opcoesSelenium.Chrome()

# Abrindo o site do rpachallenge
navegador.get("https://rpachallengeocr.azurewebsites.net/")



linha = 1

i = 1

while i < 4:
    elementoTabela = navegador.find_element(By.XPATH, '//*[@id="tableSandbox"]')

    linhas = elementoTabela.find_elements(By.TAG_NAME, "tr")
    colunas = elementoTabela.find_elements(By.TAG_NAME, "td")

    for linhaAtual in linhas:
        print(linhaAtual.text)

        linha = linha + 1

    i += 1

    tempoEspera.sleep(2)

    #Procura o XPATH do botao proximo e clica
    navegador.find_element(By.XPATH, '//*[@id="tableSandbox_next"]').click()

    tempoEspera.sleep(2)

else:
    print("Dados extraidos com sucesso")