import pyautogui
import time

print("Posicione o mouse sobre o botão Iniciar em 5 segundos...")
time.sleep(5)  # Você tem 5s para mover o mouse até o botão Iniciar
x, y = pyautogui.position()
print(f"Coordenadas do Botão Iniciar: X={x}, Y={y}")