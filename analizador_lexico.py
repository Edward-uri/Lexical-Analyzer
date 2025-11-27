"""
Módulo: analizador_lexico.py
Descripción: Implementación del Analizador Léxico (Scanner)
Universidad Politécnica de Chiapas - Lenguajes y Autómatas
"""

import re
from typing import List, Tuple, Dict


class AnalizadorLexico:
    """
    Analizador Léxico para reconocer palabras clave e identificadores.
    
    Atributos:
        diccionario (dict): HashMap con palabras clave
        tokens (list): Lista de tokens encontrados (tipo, lexema)
        patron_identificador (re.Pattern): RegEx para validar identificadores
    """
    
    def __init__(self, archivo_diccionario: str):
        """
        Inicializa el analizador léxico.
        
        Args:
            archivo_diccionario: Ruta al archivo diccionario.txt
        """
        self.diccionario: Dict[str, str] = {}
        self.tokens: List[Tuple[str, str]] = []
        
        # RegEx para IDENTIFICADOR: [UEHM][iehm0-7_&#]*
        self.patron_identificador = re.compile(r'^[UEHM][iehm0-7_&#]*$')
        
        self.cargar_diccionario(archivo_diccionario)
    
    def cargar_diccionario(self, archivo: str) -> None:
        """
        Carga el diccionario de palabras clave desde archivo.
        Tarea 2.1: Lector del Diccionario
        
        Args:
            archivo: Ruta al archivo diccionario.txt
            
        Raises:
            FileNotFoundError: Si el archivo no existe
        """
        try:
            with open(archivo, 'r', encoding='utf-8') as f:
                for linea in f:
                    linea = linea.strip()
                    if linea and not linea.startswith('#'):
                        partes = linea.split()
                        if len(partes) == 2:
                            tipo_token, lexema = partes
                            self.diccionario[lexema] = tipo_token
            
            print(f"✓ Diccionario cargado: {len(self.diccionario)} palabras clave")
            print(f"  Palabras: {list(self.diccionario.keys())}")
        
        except FileNotFoundError:
            print(f"✗ Error: Archivo {archivo} no encontrado")
            raise
        except Exception as e:
            print(f"✗ Error al cargar diccionario: {e}")
            raise
    
    def es_palabra_clave(self, palabra: str) -> str:
        """
        Verifica si una palabra está en el diccionario de palabras clave.
        
        Args:
            palabra: String a verificar
            
        Returns:
            Tipo de token si es palabra clave, None en caso contrario
        """
        return self.diccionario.get(palabra)
    
    def es_identificador_valido(self, palabra: str) -> bool:
        """
        Verifica si una palabra cumple con la expresión regular de IDENTIFICADOR.
        Tarea 2.2: Definición de IDENTIFICADOR
        
        RegEx: [UEHM][iehm0-7_&#]*
        
        Args:
            palabra: String a verificar
            
        Returns:
            True si es un identificador válido, False en caso contrario
        """
        return self.patron_identificador.match(palabra) is not None
    
    def clasificar_token(self, palabra: str) -> Tuple[str, str]:
        """
        Clasifica una palabra como: PALABRA_CLAVE, IDENTIFICADOR o ERROR_LEXICO.
        Tarea 2.3: Programa Principal (Scanner)
        
        Args:
            palabra: String a clasificar
            
        Returns:
            Tupla (tipo_token, lexema)
        """
        # Paso 1: Verificar si es palabra clave
        tipo_kw = self.es_palabra_clave(palabra)
        if tipo_kw:
            return (tipo_kw, palabra)
        
        # Paso 2: Verificar si es identificador válido
        if self.es_identificador_valido(palabra):
            return ("IDENTIFICADOR", palabra)
        
        # Paso 3: Si no es ninguno, es un error léxico
        return ("ERROR_LEXICO", palabra)
    
    def analizar_archivo(self, archivo_entrada: str) -> None:
        """
        Lee y analiza el archivo de entrada, clasificando cada palabra.
        Tarea 2.3: Programa Principal (Scanner)
        
        Args:
            archivo_entrada: Ruta al archivo texto_entrada.txt
        """
        self.tokens = []
        
        try:
            with open(archivo_entrada, 'r', encoding='utf-8') as f:
                contenido = f.read()
            
            # Dividir el texto en palabras (tokens)
            palabras = contenido.split()
            
            print(f"\n Analizando archivo: {archivo_entrada}")
            print(f"   Total de palabras encontradas: {len(palabras)}\n")
            
            # Clasificar cada palabra
            for palabra in palabras:
                tipo_token, lexema = self.clasificar_token(palabra)
                self.tokens.append((tipo_token, lexema))
                
                # Mostrar progreso en consola
                simbolo = "✓" if tipo_token != "ERROR_LEXICO" else "✗"
                print(f"{simbolo} {tipo_token:20} | {lexema}")
            
            print(f"\n✓ Análisis completado: {len(self.tokens)} tokens procesados")
            
        except FileNotFoundError:
            print(f"✗ Error: Archivo {archivo_entrada} no encontrado")
            raise
        except Exception as e:
            print(f"✗ Error al analizar archivo: {e}")
            raise
    
    def generar_salida(self, archivo_salida: str) -> None:
        """
        Genera el archivo tokens_salida.txt con los tokens encontrados.
        Tarea 3.1: Archivo tokens_salida.txt
        
        Args:
            archivo_salida: Ruta al archivo de salida
        """
        try:
            with open(archivo_salida, 'w', encoding='utf-8') as f:
                # Encabezado
                f.write("=" * 70 + "\n")
                f.write("ANALIZADOR LÉXICO - RESULTADOS\n")
                f.write("Universidad Politécnica de Chiapas\n")
                f.write("Lenguajes y Autómatas - Cuatrimestre 7\n")
                f.write("=" * 70 + "\n\n")
                
                # Tabla de tokens
                f.write(f"{'TOKEN':<25} | {'LEXEMA':<35}\n")
                f.write("-" * 70 + "\n")
                
                for tipo_token, lexema in self.tokens:
                    f.write(f"{tipo_token:<25} | {lexema:<35}\n")
                
                f.write("-" * 70 + "\n")
                
                # Estadísticas
                stats = self.obtener_estadisticas()
                f.write(f"\nESTADÍSTICAS:\n")
                f.write(f"{'':>2}Total de tokens procesados: {stats['total']}\n")
                f.write(f"{'':>2}Palabras clave reconocidas: {stats['palabras_clave']}\n")
                f.write(f"{'':>2}Identificadores válidos: {stats['identificadores']}\n")
                f.write(f"{'':>2}Errores léxicos detectados: {stats['errores']}\n")
                f.write("\n" + "=" * 70 + "\n")
            
            print(f"✓ Archivo de salida generado: {archivo_salida}")
            
        except Exception as e:
            print(f"✗ Error al generar archivo de salida: {e}")
            raise
    
    def obtener_estadisticas(self) -> Dict[str, int]:
        """
        Retorna estadísticas del análisis léxico.
        
        Returns:
            Diccionario con estadísticas
        """
        total = len(self.tokens)
        errores = sum(1 for t, _ in self.tokens if t == "ERROR_LEXICO")
        identificadores = sum(1 for t, _ in self.tokens if t == "IDENTIFICADOR")
        palabras_clave = total - errores - identificadores
        
        return {
            'total': total,
            'palabras_clave': palabras_clave,
            'identificadores': identificadores,
            'errores': errores
        }
