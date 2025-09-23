import  re

def parse_lines(lines):
    # Usar re.findall para encontrar todas las coincidencias
    # El patrón se compila para mejor rendimiento
    patron = re.compile(r'^(\d{1,2}\s+\w{3})\s+(.*?)\s+(-?\s*\$\d{1,3}(?:,\d{3})*(?:\.\d{2})?)$')

    data = []
    for t in lines:
        m = patron.match(t)
        if m:
            fecha, concepto, monto = m.groups()
            data.append({
                "Fecha": fecha,
                "Descripcion": concepto,
                "Monto": monto
            })
    return  data

