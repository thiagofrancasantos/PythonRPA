from docx import Document
from docx.shared import Pt

from openpyxl import load_workbook
import os

# Pegando caminho do arquivo
nome_arquivo_alunos = "Alunos.xlsx"
planilhaDadosAlunos = load_workbook(nome_arquivo_alunos)

sheet_selecionada = planilhaDadosAlunos["Nomes"]

for linha in range(2, len(sheet_selecionada["A"]) + 1):
    # Abre o arquivo word
    arquivoWord = Document("Certificado2.docx")

    estilo = arquivoWord.styles["Normal"]

    #pegando o nome do aluno quando passa na celula
    nomeAluno = sheet_selecionada['A%s' % linha].value

    for paragrafo in arquivoWord.paragraphs:

        if "@nome" in paragrafo.text:
            paragrafo.text = nomeAluno
            fonte = estilo.font
            fonte.name = "Calibri (Corpo)"
            fonte.size = Pt(24)

    # Pegando o caminho da pasta e configurando o nome do certificado
    caminhoCertificados = "C:\\Users\\USER\\OneDrive\\Área de Trabalho\\Python\\Word\\Certificados\\" + nomeAluno + ".docx"

    arquivoWord.save(caminhoCertificados)

print("certificados gerados com sucesso")