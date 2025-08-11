from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.by import By
import pyautogui as tempoEspera

from selenium.webdriver.support.select import Select


navegador = opcoesSelenium.Chrome()

navegador.get("https://form.jotform.com/221436066464051")

tempoEspera.sleep(5)

#Preenche o campo Nome
navegador.find_element(By.NAME, "q3_nome[first]").send_keys("Ana Paula")

tempoEspera.sleep(2)

#Preenche o campo Sobrenome
navegador.find_element(By.NAME, "q3_nome[last]").send_keys("Souza")

tempoEspera.sleep(2)

navegador.find_element(By.NAME, "q4_email").send_keys("ana.paula@hotmail.com")

tempoEspera.sleep(3)

pegaDropDown = navegador.find_element(By.ID, "input_5")
itemSelecionado = Select(pegaDropDown)
itemSelecionado.select_by_index(2)

tempoEspera.sleep(3)

filho = "Não"

#if
if filho == "Sim":
    #Marca a opcao tem filho / SIM
    navegador.find_element(By.ID, "label_input_6_0").click()

else:
    elemento = navegador.find_element(By.ID, "label_input_6_1")
    navegador.execute_script("arguments[0].scrollIntoView();", elemento)
    elemento.click()

tempoEspera.sleep(3)

#Marca a opcao cor Azul
navegador.find_element(By.ID, "label_input_7_0").click()

tempoEspera.sleep(3)

#Marca a opcao cor Azul
navegador.find_element(By.ID, "label_input_7_5").click()

#Marquei 5 estrelas
navegador.find_element(By.XPATH, '//*[@id="input_8"]/div[5]').click()

tempoEspera.sleep(3)

#Marca como muito satisfeito a qualidade de servico
navegador.find_element(By.ID, "input_9_0_3").click()

tempoEspera.sleep(2)

#Marca como satisfeito o grau de dificuldade
navegador.find_element(By.ID, "input_9_1_2").click()

tempoEspera.sleep(2)

#Enviar informacoes
navegador.find_element(By.ID, "input_2")
