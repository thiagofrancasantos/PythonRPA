from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.by import By

#Controler teclas computador e tempo / pausa
import pyautogui as tempoEspera

#Trabalharmos com o Excel
import pandas as pd

navegador = opcoesSelenium.Chrome()

listaDataFrame = []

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

        #Populamos os dados no Dataframe
        listaDataFrame.append(linhaAtual.text)

        linha = linha + 1

    i += 1

    tempoEspera.sleep(2)

    #Procura o XPATH do botao proximo e clica
    navegador.find_element(By.XPATH, '//*[@id="tableSandbox_next"]').click()

    tempoEspera.sleep(2)

else:
    print("Dados extraidos com sucesso")

# Criar um DataFrame com os dados
dataFrame = pd.DataFrame(listaDataFrame, columns=['#;ID;Due Date'])

# Salvar o DataFrame em um arquivo Excel
dataFrame.to_excel('dadosSiteRpa.xlsx', sheet_name='Tabela Rpa', index=False)