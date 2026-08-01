messages = [
    {"role": "user", "content": prompt_original},
    {"role": "assistant", "content": respuesta_fallida},
    {"role": "user", "content": (
        f"La respuesta anterior falló: {error}.\n"
        f"Regla violada: {regla}. Corrige SOLO el campo afectado."
    )},
]