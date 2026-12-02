"""Book 5 -- es. Curation only; the rules live in tools/termlink/.

The es pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang es --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang es --apply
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
STOP = {"Preservaciones", "Preservación", "Progreso", "Progresos", "Reducciones", "Reducción", "Relleno", "Rellenos", "Viveza", "Vivezas", "abstracciones", "abstracción", "activo", "activos", "afines", "afín", "agrupada", "agrupadas", "agrupado", "agrupados", "alcanzabilidad", "alcanzabilidades", "alcanzable", "alcanzables", "anfitriones", "anfitrión", "aplicaciones", "aplicación", "basura", "basuras", "capacidad", "capacidades", "codificaciones", "codificación", "configuraciones", "configuración", "contenedor", "contenedores", "correcta", "correctas", "correcto", "correctos", "corte", "cortes", "cuádruplo", "cuádruplos", "definiciones", "definición", "disparador", "disparadores", "domina", "dominan", "eficiencia", "eficiencias", "en serie", "huésped", "huéspedes", "lineal", "lineales", "líder", "líderes", "manejador", "manejadores", "marco", "marcos", "monitor", "monitores", "no trivial", "no triviales", "núcleo", "núcleos", "orden", "paralelismo", "paralelismos", "plazo límite", "plazos límite", "preservaciones", "preservación", "progreso", "progresos", "punto de control", "puntos de control", "página", "páginas", "recubrimiento", "recubrimientos", "reducciones", "reducción", "relleno", "rellenos", "requisito", "requisitos", "resguardo", "resguardos", "segura", "seguras", "seguro", "seguros", "semántica", "semánticas", "semántico", "semánticos", "serial", "seriales", "sombra", "sombras", "temporal", "temporales", "tesela", "teselas", "token", "tokens", "trabajo", "trabajos", "trampa", "trampas", "verificador", "verificadores", "viva", "vivas", "viveza", "vivezas", "vivo", "vivos", "órdenes"}  # drafted from book5_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
