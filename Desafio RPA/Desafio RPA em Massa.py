from openpyxl import load_workbook

nome_arquivo_challeng = "Arquivo_Challenge.xlsx"
planilhaDadosChalleng = load_workbook(nome_arquivo_challeng)

#Seleciona a sheet com as informacoes
sheet_selecionada = planilhaDadosChalleng["Dados"]

from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.keys import Keys
import pyautogui as tempoEspera

from selenium.webdriver.common.by import By

navegador = opcoesSelenium.Chrome()
navegador.get("https://rpachallenge.com/")

tempoEspera.sleep(3)

for linha in range(2, len(sheet_selecionada['A']) + 1):

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna A
    firstName = sheet_selecionada['A%s' % linha].value

    # localiza o campo e FirstName envia o texto
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelFirstName"]').send_keys(firstName)

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna B
    lastName = sheet_selecionada['B%s' % linha].value

    # Localiza o LastName
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelLastName"]').send_keys(lastName)

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna C
    companyName = sheet_selecionada['C%s' % linha].value

    # Localiza Company Name
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelCompanyName"]').send_keys(companyName)

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna D
    role = sheet_selecionada['D%s' % linha].value

    # Localiza RoleLabel
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelRole"]').send_keys(role)

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna E
    address = sheet_selecionada['E%s' % linha].value

    # Localiza o campo Endereco
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelAddress"]').send_keys(address)

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna F
    email = sheet_selecionada['F%s' % linha].value

    # Localiza o campo Email
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelEmail"]').send_keys(email)

    tempoEspera.sleep(3)

    # Pega o valor que esta celula que esta na coluna G
    phoneNumber = sheet_selecionada['G%s' % linha].value

    # Localiza o campo Phone Number
    # //*[@]
    navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelPhone"]').send_keys(phoneNumber)

    tempoEspera.sleep(3)

    navegador.find_element(By.XPATH, '/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/input')


print("Dados enviados com sucesso!")