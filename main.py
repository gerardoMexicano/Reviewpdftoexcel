import pandas as pd
from pdf_extractor import  extract_lines_from_pdf
import parser_bancoNuDebito
import  parser_bancoNuCredito

def main():
    pdf_path = r"D:\Downloads\enero_2025_Credito.pdf"# ruta a tu pdf
    lines = extract_lines_from_pdf(pdf_path)

    #usa el parser correspondiente
    data = parser_bancoNuCredito.parse_lines(lines)


    # Gurada en excel

    df = pd.DataFrame(data)
    df.to_excel("resultados2.xlsx", index= False)
    print("Datos Extraidos y Guardados en resultados.xlsx")

if __name__ == "__main__":
    main()