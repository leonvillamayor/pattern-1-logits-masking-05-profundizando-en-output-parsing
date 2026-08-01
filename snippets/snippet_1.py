import re
respuesta = "Total: 1234,56 EUR. Vence: 2026-03-15."
importe = re.search(r"\d+,\d{2}", respuesta).group(0)