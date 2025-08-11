import pyautogui as posicaoMouse
import pyautogui as tempoEspera

#Temmpo de espera para que o computador possa pensar
tempoEspera.sleep(2)

#Movendo o mouse até o botao iniciar
posicaoMouse.moveTo(605, 1042)

#Temmpo de espera para que o computador possa pensar
tempoEspera.sleep(2)

#Clicando na posicão
posicaoMouse.click(605, 1042)

#Temmpo de espera para que o computador possa pensar
tempoEspera.sleep(2)

#Digitando o nome do navegador Google Chrome
posicaoMouse.typewrite('Dólar')

#Apertando a tecla enter para pesquisar o dolar
posicaoMouse.press("enter")