"""Book 2 -- es. Curation only; the rules live in tools/termlink/.

The es pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang es --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang es --apply
"""
_G = r'(?:[^{}]|\{[^{}]*\})'
# Structural masks: code identifiers, listing and output captions' include arguments, chart heads. Not prose in any
# language.
EXTRA_PROTECT = [
    r'\\texttt\{' + _G + r'*\}',
    r'\\code\{' + _G + r'*\}',
    r'\\omcode\{[^{}]*\}\{[^{}]*\}\{[^{}]*\}',
    r'\\omcodes\{[^{}]*\}\{[^{}]*\}',
    r'\\omoutput(?:\[[^\]]*\])?\{[^{}]*\}',
    r'\\begin\{(?:omchart|openingchart)\}\{[^{}]*\}\{[^{}]*\}',
]
AMBIG_POLICY = "drop"
STOP = {"Agrupación", "Biblioteca", "Capa", "Compresión", "Desempaquetado", "Escalado", "Longitudes", "Recursividad", "agregado", "agregados", "agrupaciones", "agrupación", "alias", "alineamiento", "alineamientos", "anomalía", "anomalías", "apilar", "arista", "aristas", "aserciones", "aserción", "atributo", "atributos", "biblioteca", "bibliotecas", "bus", "cabecera", "cabeceras", "camino", "caminos", "canónica", "canónicas", "canónico", "canónicos", "capa", "capas", "caracteres", "característica", "características", "carácter", "caso de prueba", "casos de prueba", "celda", "celdas", "centro", "centros", "certificado", "certificados", "ciclo", "ciclos", "clase", "clases", "codificaciones", "codificación", "cola", "colas", "comando", "comandos", "compilador", "compiladores", "compresiones", "compresión", "conexa", "conexas", "conexo", "conexos", "conjunto", "conjuntos", "constante", "constantes", "consulta", "consultas", "convergencia", "convergencias", "convergida", "convergidas", "convergido", "convergidos", "correcta", "correctas", "correcto", "correctos", "costo", "costos", "decodificador", "decodificadores", "degenerada", "degeneradas", "degenerado", "degenerados", "desapilar", "desbordamiento", "desbordamientos", "descriptor", "descriptores", "desempaquetado", "desempaquetados", "desplazamiento", "desplazamientos", "distancia", "distancias", "diámetro", "diámetros", "dominio", "dominios", "equilibrada", "equilibradas", "equilibrado", "equilibrados", "escalado", "escalados", "especificaciones", "especificación", "esquema", "esquemas", "estable", "establemente", "estables", "estado", "estados", "etiqueta", "etiquetas", "evento", "eventos", "exponente", "exponentes", "fila", "filas", "forma", "formas", "fragmento", "fragmentos", "grado", "grados", "grupo", "grupos", "hijo", "hijos", "indicador", "indicadores", "instancia", "instancias", "interfaces", "interfaz", "join", "joins", "longitud", "longitudes", "mejor caso", "mejores casos", "metadato", "metadatos", "mezcla", "mezclas", "método", "métodos", "módulo", "módulos", "nodo", "nodos", "objetivo", "objetivos", "ocurrencia", "ocurrencias", "opciones", "opción", "padre", "padres", "parámetro", "parámetros", "patrones", "patrón", "peor caso", "peores casos", "peticiones", "petición", "pila", "pilas", "predecesor", "predecesores", "prefijo", "prefijos", "proceso", "procesos", "profundidad", "profundidades", "protocolo", "protocolos", "proyecciones", "proyección", "quanta", "quantum", "radio", "radios", "raíces", "raíz", "recursividad", "redundancia", "redundancias", "relaciones", "relación", "respuesta", "respuestas", "resumen", "resúmenes", "ruta", "rutas", "sal", "sales", "salto", "saltos", "selecciones", "selección", "sesiones", "sesión", "shell", "signo", "signos", "simulador", "simuladores", "subproblema", "subproblemas", "subárbol", "subárboles", "sucesor", "sucesores", "tamaño", "tamaños", "terminaciones", "terminación", "tiempo de espera", "tiempos de espera", "trama", "tramas", "transiciones", "transición", "tubería", "tuberías", "tupla", "tuplas", "usuario", "usuarios", "variante", "variantes", "vecino", "vecinos", "vértice", "vértices", "árbol", "árboles"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
