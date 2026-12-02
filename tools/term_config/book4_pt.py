"""Book 4 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 4 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 4 --lang pt --apply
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
STOP = {"Bloqueio", "Bloqueios", "Coerência", "Composição", "Composições", "Resolução", "Resoluções", "acerto", "acertos", "acessíveis", "acessível", "acurácia", "acurácias", "ambígua", "ambíguas", "ambíguo", "ambíguos", "aparar", "bloqueante", "bloqueantes", "bloqueio", "bloqueios", "borda", "bordas", "cache", "caches", "caixa", "caixas", "captura", "capturas", "característica", "características", "classe", "classes", "closure", "coerência", "colisão", "colisões", "compacta", "compactas", "compacto", "compactos", "composição", "composições", "conceito", "conceitos", "consistente", "consistentes", "consistência", "consistências", "correta", "corretas", "correto", "corretos", "corte", "cortes", "critério de ligação", "critérios de ligação", "cumulativa", "cumulativamente", "cumulativas", "cumulativo", "cumulativos", "decomposição", "decomposições", "derivação", "derivações", "descarte", "descartes", "emparelhamento", "emparelhamentos", "endereço de broadcast", "endereços de broadcast", "enumeração", "enumerações", "equidade", "escopo", "escopos", "estratégia", "estratégias", "estrutura", "estruturas", "exaustiva", "exaustivamente", "exaustivas", "exaustivo", "exaustivos", "exemplo", "exemplos", "falha", "falhas", "fatia", "fatias", "fator", "fatores", "filha", "filhas", "filho", "filhos", "filtro", "filtros", "fluxo", "fluxos", "fonte", "fontes", "fork", "forks", "gerada", "geradas", "gerado", "gerados", "imediata", "imediatamente", "imediatas", "imediato", "imediatos", "implica", "implicam", "implicar", "invalida", "invalidar", "isolamento", "isolamentos", "janela", "janelas", "justa", "justas", "justo", "justos", "latência", "latências", "limite", "limites", "linear", "lineares", "linguagem", "linguagens", "link", "links", "livre", "livres", "locais", "local", "localmente", "mais à direita", "mais à esquerda", "manipulador", "manipuladores", "modelo", "modelos", "movimento", "movimentos", "objeto", "objetos", "ocorrência", "ocorrências", "padrão", "padrões", "pai", "pais", "palavra", "palavras", "persistente", "persistentes", "persistência", "persistências", "posição", "posições", "preguiçosa", "preguiçosas", "preguiçoso", "preguiçosos", "produto", "produtos", "pura", "puras", "puro", "puros", "quadro", "quadros", "recurso", "recursos", "referência", "referências", "regular", "regulares", "residuais", "residual", "resolução", "resoluções", "restrição", "restrições", "resíduo", "resíduos", "rótulo", "rótulos", "sem perdas", "sentença", "sentenças", "sequência", "sequências", "sinais", "sinal", "substituição", "substituições", "sumidouro", "sumidouros", "terminais", "terminal", "termo", "termos", "triviais", "trivial", "trivialmente", "valor", "valores", "vazão", "vazões", "vencedor", "vencedora", "vencedoras", "vencedores", "válida", "válidas", "válido", "válidos", "índice", "índices", "órfã", "órfão", "órfãos", "órfãs"}  # drafted from book4_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
