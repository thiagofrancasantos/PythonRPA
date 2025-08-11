from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.by import By

import pandas as pd

navegador = opcoesSelenium.Chrome()

# Abrindo o site do rpachallenge
navegador.get("https://rpachallengeocr.azurewebsites.net/")

elementoTabela = navegador.find_element(By.XPATH, '//*[@id="tableSandbox"]')

linhas = elementoTabela.find_elements(By.TAG_NAME, "tr")
colunas = elementoTabela.find_elements(By.TAG_NAME, "td")

dataFrameLista = []

linha = 1

for linhaAtual in linhas:

    print(linhaAtual.text)
    dataFrameLista.append(linhaAtual.text)

    linha = linha + 1

# Criar um DataFrame com os dados
dataFrame = pd.DataFrame(dataFrameLista, columns=['Dados'])

# Salvar o DataFrame em um arquivo Excel
dataFrame.to_excel('dadosSite.xlsx', sheet_name='Sheet1', index=False)