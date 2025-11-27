"""
Módulo: main.py
Descripción: Punto de entrada del Analizador Léxico
Universidad Politécnica de Chiapas - Lenguajes y Autómatas
"""

import os
import sys
from analizador_lexico import AnalizadorLexico


def main():
    """Programa principal del Analizador Léxico."""
    print("=" * 70)
    print("ANALIZADOR LÉXICO - SCANNER")
    print("Universidad Politécnica de Chiapas")
    print("Lenguajes y Autómatas - Proyecto Final")
    print("=" * 70)
    
    # Obtener directorio base del proyecto
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    
    # Rutas de archivos
    archivo_diccionario = os.path.join(base_dir, "data", "diccionario.txt")
    archivo_entrada = os.path.join(base_dir, "data", "examples", "texto_entrada_1.txt")
    archivo_salida = os.path.join(base_dir, "output", "tokens_salida.txt")
    
    # Crear directorio output si no existe
    os.makedirs(os.path.dirname(archivo_salida), exist_ok=True)
    
    try:
        # Crear instancia del analizador
        analizador = AnalizadorLexico(archivo_diccionario)
        
        # Analizar archivo de entrada
        analizador.analizar_archivo(archivo_entrada)
        
        # Generar archivo de salida
        analizador.generar_salida(archivo_salida)
        
        # Mostrar estadísticas finales
        stats = analizador.obtener_estadisticas()
        print("\n" + "=" * 70)
        print("RESUMEN FINAL")
        print("=" * 70)
        print(f"Tokens procesados: {stats['total']}")
        print(f"  • Palabras clave: {stats['palabras_clave']}")
        print(f"  • Identificadores: {stats['identificadores']}")
        print(f"  • Errores léxicos: {stats['errores']}")
        print("=" * 70)
        
        return 0
        
    except Exception as e:
        print(f"\n✗ Error fatal: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
