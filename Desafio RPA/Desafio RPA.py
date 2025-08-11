from selenium import webdriver as opcoesSelenium
from selenium.webdriver.common.keys import Keys
import pyautogui as tempoEspera

from selenium.webdriver.common.by import By

navegador = opcoesSelenium.Chrome()
navegador.get("https://rpachallenge.com/")

tempoEspera.sleep(3)

# localiza o campo e FirstName envia o texto
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelFirstName"]').send_keys("Amanda")

tempoEspera.sleep(3)

#Localiza o LastName
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelLastName"]').send_keys("Alves")

tempoEspera.sleep(3)

#Localiza Company Name
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelCompanyName"]').send_keys("Cursos Python")

tempoEspera.sleep(3)

#Localiza RoleLabel
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelRole"]').send_keys("Diretor")

tempoEspera.sleep(3)

# Localiza o campo Endereco
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelAddress"]').send_keys("Rua Alvarez Centro, 400")

tempoEspera.sleep(3)

# Localiza o campo Email
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelEmail"]').send_keys("amanda@gmail.com")

tempoEspera.sleep(3)

# Localiza o campo Phone Number
# //*[@]
navegador.find_element(By.XPATH, '//*[@ng-reflect-name="labelPhone"]').send_keys("99999-9999")

tempoEspera.sleep(3)

navegador.find_element(By.XPATH, '/html/body/app-root/div[2]/app-rpa1/div/div[2]/form/input')

print("Dados enviados com sucesso!")