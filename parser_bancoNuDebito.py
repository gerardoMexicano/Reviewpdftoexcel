# parser_banco1.py
import re

def parse_lines(lines):
    """
    Recibe líneas de texto y devuelve lista de dict con Fecha, Descripción, Monto.
    Ajusta el regex según tu estado de cuenta.
    """
    data = []
    # Patrón para montos negativos
    patron_negativo = re.compile(r'^(\d{2} \w{3} \d{4})\s(.*)-\$(\d{1,3}(?:,\d{3})*(?:\.\d{2}))')
    # Patrón para montos positivos
    patron_positivo = re.compile(r'^(\d{2} \w{3} \d{4})\s(.*)\+\$(\d{1,3}(?:,\d{3})*(?:\.\d{2}))')
    for line in lines:
        #m = re.search(r"(\d{2}/\d{2}/\d{4})\s+(.*?)\s+([\-\+]?\d+\.\d{2})", line)


        match_negativo = patron_negativo.match(line)
        match_positivo = patron_positivo.match(line)
        if match_negativo:
            fecha = match_negativo.group(1)
            concepto = match_negativo.group(2).strip()
            monto = float(match_negativo.group(3).replace(',', '')) * -1
            data.append({
                "Fecha": fecha,
                "Descripcion": concepto,
                "Monto": monto
            })
        elif match_positivo:
            fecha = match_positivo.group(1)
            concepto = match_positivo.group(2).strip()
            monto = float(match_positivo.group(3).replace(',', ''))  # Convertir a float
            data.append({
                "Fecha":fecha,
                'concepto': concepto,
                'monto': monto
            })
    return data
