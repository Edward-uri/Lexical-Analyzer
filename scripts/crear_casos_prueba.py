def crear_casos_prueba():
    """Genera archivos de prueba con diferentes escenarios."""
    
    # Caso 1: Básico (solo válidos)
    caso1 = """inicio
si M7 mientras He_#
repite U012 hasta
imprimir E&#_test sino
fin"""
    
    # Caso 2: Con errores
    caso2 = """inicio
si Hola test123 mientras
abc invalid E8 H9test
M7 He_# sino
fin"""
    
    # Caso 3: Complejo (mix)
    caso3 = """inicio
si M7 mientras
repite U0 E1 H2 M3
He_# Ei&m U_&#_7
test abc hola E8
imprimir Miem_7 H#i&e
sino hasta fin"""
    
    casos = [
        ("texto_entrada_1.txt", caso1),
        ("texto_entrada_2.txt", caso2),
        ("texto_entrada_3.txt", caso3)
    ]
    
    for nombre, contenido in casos:
        with open(f"../data/ejemplos/{nombre}", "w", encoding="utf-8") as f:
            f.write(contenido)
        print(f"✓ Creado: {nombre}")
    
    print(f"\n✓ Total de casos creados: {len(casos)}")


if __name__ == "__main__":
    crear_casos_prueba()
