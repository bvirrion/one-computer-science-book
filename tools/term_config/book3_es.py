"""Book 3 -- es. Curation only; the rules live in tools/termlink/.

The es pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang es --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang es --apply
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
STOP = {"Pivote", "Relleno", "ancestro", "ancestros", "anchura", "anchuras", "arista", "aristas", "atributo", "atributos", "bisecciones", "bisección", "bucle", "bucles", "camino", "caminos", "campo", "campos", "capacidad", "capacidades", "cauce", "cauces", "celda", "celdas", "centro", "centros", "ciclo", "ciclos", "clave", "claves", "cláusula", "cláusulas", "cola", "colas", "completa", "completas", "completo", "completos", "conectada", "conectadas", "conectado", "conectados", "contador", "contadores", "corte", "cortes", "cruce", "cruces", "direcciones", "dirección", "distancia", "distancias", "divisiones", "división", "diámetro", "diámetros", "dominio", "dominios", "entidad", "entidades", "enumeraciones", "enumeración", "esencial", "esenciales", "especificaciones", "especificación", "estabilidad", "estabilidades", "estable", "establemente", "estables", "estado", "estados", "estructura", "estructuras", "factibilidad", "factibilidades", "factible", "factibles", "filtro", "filtros", "flujo", "flujos", "grado", "grados", "hijo", "hijos", "implementaciones", "implementación", "interfaces", "interfaz", "inversiones", "inversión", "literal", "literales", "literalmente", "llena", "llenas", "lleno", "llenos", "minimal", "minimales", "modelo", "modelos", "montículo", "montículos", "monótona", "monótonas", "monótono", "monótonos", "multiplicidad", "multiplicidades", "objetivo", "objetivos", "oculta", "ocultan", "pila", "pilas", "pivote", "pivotes", "prerrequisito", "prerrequisitos", "prima", "primas", "primo", "primos", "profundidad", "profundidades", "proyecciones", "proyección", "rama", "ramas", "rango", "rangos", "raíces", "raíz", "receta", "recetas", "registro", "registros", "relaciones", "relación", "relajar", "relleno", "rellenos", "renombramiento", "renombramientos", "representante", "representantes", "restricciones", "restricción", "selecciones", "selección", "simple", "simples", "sucesor", "sucesores", "símbolo", "símbolos", "termina", "terminaciones", "terminación", "terminan", "transiciones", "transición", "tupla", "tuplas", "uniones", "unión", "variante", "variantes", "vista", "vistas", "ámbito", "ámbitos", "índice", "índices"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
