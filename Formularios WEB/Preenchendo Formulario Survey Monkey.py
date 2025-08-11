from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.by import By
import pyautogui as tempoEspera
from selenium.webdriver.support.select import Select


navegador = opcoesSelenium.Chrome()

navegador.get("https://pt.surveymonkey.com/r/7GX9XRZ")

# navegador.set_window_size(1280, 720)  # Largura x Altura
# Ajusta o zoom para 100%
navegador.execute_script("document.body.style.zoom='70%'")

# Aguarda um tempo para processar
tempoEspera.sleep(5)

#Preenche o nome
navegador.find_element(By.NAME, "72542598").send_keys("Roberta Miranda")

# Aguarda um tempo para processar
tempoEspera.sleep(2)

#Preenche o email
navegador.find_element(By.NAME, "72542821").send_keys("roberta@gmail.com")

# Aguarda um tempo para processar
tempoEspera.sleep(3)


sexo = "Feminino"

if sexo == "Masculino":
    #Seleciona o campo masculino
    navegador.find_element(By.ID, "583517054").click()

else:
    #Selecionja o campo feminino
    navegador.find_element(By.ID, "583517055").click()

tempoEspera.sleep(2)

pegaDropdown = navegador.find_element(By.XPATH, '//*[@id="question-field-72543178"]/div/fieldset/div/select')
itemSelecionando = Select(pegaDropdown)
itemSelecionando.select_by_index(2)

tempoEspera.sleep(2)

