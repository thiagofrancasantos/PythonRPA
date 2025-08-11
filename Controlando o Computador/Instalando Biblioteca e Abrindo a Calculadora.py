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

#Estou escrevendo a palavra calc / calculadora
posicaoMouse.typewrite('calc')

#Temmpo de espera para que o computador possa pensar
tempoEspera.sleep(1)

#Movendo o mouse até o aplicativo da calculadora
posicaoMouse.moveTo(639, 332)

#Temmpo de espera para que o computador possa pensar
tempoEspera.sleep(2)

#Clicando na calculadora
posicaoMouse.click(639, 332)

#Temmpo de espera para que o computador possa pensar
tempoEspera.sleep(2)

#print(posicaoMouse.position())

