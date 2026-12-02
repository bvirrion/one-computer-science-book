"""Book 4 -- es. Curation only; the rules live in tools/termlink/.

The es pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang es --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang es --apply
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
STOP = {"Bloqueo", "Bloqueos", "Coherencia", "Composiciones", "Composición", "Resoluciones", "Resolución", "accesible", "accesibles", "acierto", "aciertos", "acumulativamente", "acumulativo", "acumulativos", "aislamiento", "aislamientos", "alcance", "alcances", "ambigua", "ambiguas", "bloqueo", "bloqueos", "borde", "bordes", "caché", "cachés", "caja", "cajas", "captura", "capturas", "característica", "características", "clase", "clases", "clausura", "clausuras", "coherencia", "coherencias", "colisiones", "colisión", "compacto", "compactos", "composiciones", "composición", "concepto", "conceptos", "consistencia", "consistencias", "consistente", "consistentes", "correcto", "correctos", "corte", "cortes", "criterio de enlace", "criterios de enlace", "derivaciones", "derivación", "descarte", "descartes", "descomposiciones", "descomposición", "direcciones de difusión", "dirección de difusión", "ejemplo", "ejemplos", "emparejamiento", "emparejamientos", "enlace", "enlaces", "enumeraciones", "enumeración", "equidad", "equidades", "estrategia", "estrategias", "estructura", "estructuras", "etiqueta", "etiquetas", "exactitud", "exactitudes", "exhaustivamente", "exhaustivo", "exhaustivos", "factor", "factores", "fallo", "fallos", "filtro", "filtros", "flujo", "flujos", "fork", "forks", "fuente", "fuentes", "ganadora", "ganadoras", "generado", "generados", "hijo", "hijos", "huérfano", "huérfanos", "implica", "inmediato", "inmediatos", "invalida", "justo", "justos", "latencia", "latencias", "lenguaje", "lenguajes", "libre", "libres", "lineal", "lineales", "local", "locales", "localmente", "límite", "límites", "manejadores", "modelo", "modelos", "movimiento", "movimientos", "mínimo", "mínimos", "objeto", "objetos", "ocurrencia", "ocurrencias", "oraciones", "oración", "padre", "padres", "palabra", "palabras", "patrones", "patrón", "perezoso", "perezosos", "persistencia", "persistencias", "persistente", "persistentes", "por la derecha", "por la izquierda", "posiciones", "producto", "productos", "pura", "puras", "rebanada", "rebanadas", "recortar", "recurso", "recursos", "referencia", "referencias", "regular", "regulares", "rendimiento", "rendimientos", "residual", "residuales", "resoluciones", "resolución", "restricciones", "restricción", "secuencia", "secuencias", "señal", "señales", "sin pérdida", "sin pérdidas", "sumidero", "sumideros", "sustituciones", "sustitución", "terminales", "trama", "tramas", "trivial", "triviales", "trivialmente", "términos", "valor", "valores", "ventana", "ventanas", "válido", "válidos", "índice", "índices"}  # drafted from book4_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
