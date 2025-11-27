def generar_diccionario():
    """Genera el archivo diccionario.txt con las palabras clave."""
    
    palabras_clave = [
        ("KWSI", "si"),
        ("KWSINO", "sino"),
        ("KWMIENTRAS", "mientras"),
        ("KWREPITE", "repite"),
        ("KWHASTA", "hasta"),
        ("KWINICIO", "inicio"),
        ("KWFIN", "fin"),
        ("KWIMPRIMIR", "imprimir")
    ]
    
    with open("../data/diccionario.txt", "w", encoding="utf-8") as f:
        for tipo_token, lexema in palabras_clave:
            f.write(f"{tipo_token} {lexema}\n")
    
    print("✓ Archivo diccionario.txt generado exitosamente")
    print(f"  Total de palabras clave: {len(palabras_clave)}")


if __name__ == "__main__":
    generar_diccionario()
