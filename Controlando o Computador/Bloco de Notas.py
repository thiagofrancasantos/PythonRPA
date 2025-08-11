import pyautogui as posicaoAbreArquivos

#Aguarda um tempo para o computador processar informacoes
posicaoAbreArquivos.sleep(2)

#Mesama coisa que pressionar as teclas do teclado
# Windows + R
posicaoAbreArquivos.hotkey('win', 'r')

#Aguarda um tempo para o computador processar informacoes
posicaoAbreArquivos.sleep(2)

#Digitando notepad na caixa de executar para abrir o bloco de notas
posicaoAbreArquivos.typewrite('notepad')

#Aguarda um tempo para o computador processar informacoes
posicaoAbreArquivos.sleep(2)

#Apertar a tecla enter para abrir o bloco de notas
posicaoAbreArquivos.press('enter')

#Aguarda um tempo para o computador processar informacoes
posicaoAbreArquivos.sleep(2)

#Escrevendo no bloco de notas
posicaoAbreArquivos.typewrite('Abri o bloco de notas com o python')

#Aguarda um tempo para o computador processar informacoes
posicaoAbreArquivos.sleep(2)

# Permite pegar a janela que esta ativa
fecharBlocoDeNotas = posicaoAbreArquivos.getActiveWindow()

#Aguarda um tempo para o computador processar informacoes
posicaoAbreArquivos.sleep(2)

#Aciona a opcao para fechar janela ativa
fecharBlocoDeNotas.close()