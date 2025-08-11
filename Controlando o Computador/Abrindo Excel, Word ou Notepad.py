import pyautogui as escolha_opcao

opcao = escolha_opcao.confirm('Clique no botão desejado',
                              buttons=['Excel', 'Word', 'Notepad'])

#if = se
if opcao == "Excel":
    #Estamos apertando as teclas windows + r
    escolha_opcao.hotkey('win', 'r')

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(2)

    #Digitando a palavra Excel
    escolha_opcao.typewrite('Excel')

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(2)

    #Apertando enter para abrir o programa
    escolha_opcao.press('Enter')

    #Aguarda 4 segundos para o computador processar
    escolha_opcao.sleep(4)

    #Clicando na opcao pasta de trabalho em branco
    escolha_opcao.click(x=383, y=314)

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(3)

    #Digitando no excel
    escolha_opcao.typewrite('Escolhi abrir o Excel')

    print("Voce escolheu abrir o excel")

elif opcao == "Word":

    #Estamos apertando as teclas windows + r
    escolha_opcao.hotkey('win', 'r')

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(2)

    #Digitando a palavra Excel
    escolha_opcao.typewrite('winword')

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(2)

    #Apertando enter para abrir o programa
    escolha_opcao.press('Enter')

    #Aguarda 4 segundos para o computador processar
    escolha_opcao.sleep(4)

    #Clicando na opcao pasta de trabalho em branco
    escolha_opcao.click(x=383, y=314)

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(3)

    #Digitando no excel
    escolha_opcao.typewrite('Escolhi abrir o Word')

    print("Voce escolheu abrir o Word")

else:
    #Estamos apertando as teclas windows + r
    escolha_opcao.hotkey('win', 'r')

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(2)

    #Digitando a palavra Excel
    escolha_opcao.typewrite('notepad')

    #Aguarda 2 segundos para o computador processar
    escolha_opcao.sleep(2)

    #Apertando enter para abrir o programa
    escolha_opcao.press('Enter')

    #Aguarda 4 segundos para o computador processar
    escolha_opcao.sleep(4)

    #Digitando no notepad
    escolha_opcao.typewrite('Escolhi abrir o Notepad')

    print("Voce escolheu abrir o bloco de notas")
