from docx import Document
from docx.shared import Pt

# Abre o arquivo word
arquivoWord = Document("Certificado1.docx")

estilo = arquivoWord.styles["Normal"]

for paragrafo in arquivoWord.paragraphs:

    if "@nome" in paragrafo.text:
        paragrafo.text = "Thiago frança Santos"
        fonte = estilo.font
        fonte.name = "Calibri (Corpo)"
        fonte.size = Pt(24)

arquivoWord.save("Thiago Franca Santos.docx")