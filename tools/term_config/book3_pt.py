"""Book 3 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 3 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 3 --lang pt --apply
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
STOP = {"Pivô", "Pivôs", "Preenchimento", "Preenchimentos", "alvo", "alvos", "ancestrais", "ancestral", "aresta", "arestas", "atributo", "atributos", "bisseção", "bisseções", "caminho", "caminhos", "campo", "campos", "capacidade", "capacidades", "cardinalidade", "cardinalidades", "centro", "centros", "chave", "chaves", "cheia", "cheias", "cheio", "cheios", "ciclo", "ciclos", "cláusula", "cláusulas", "completa", "completas", "completo", "completos", "conexa", "conexas", "conexo", "conexos", "contador", "contadores", "corte", "cortes", "cruza", "cruzamento", "cruzamentos", "célula", "células", "distância", "distâncias", "divisão", "divisões", "diâmetro", "diâmetros", "domínio", "domínios", "endereço", "endereços", "entidade", "entidades", "enumeração", "enumerações", "escopo", "escopos", "especificação", "especificações", "essenciais", "essencial", "estabilidade", "estabilidades", "estado", "estados", "estavelmente", "estrutura", "estruturas", "estáveis", "estável", "fila", "filas", "filha", "filhas", "filho", "filhos", "filtro", "filtros", "fluxo", "fluxos", "grau", "graus", "heap", "heaps", "implementação", "implementações", "interface", "interfaces", "inversão", "inversões", "largura", "larguras", "laço", "laços", "literais", "literal", "literalmente", "loop", "minimais", "minimal", "modelo", "modelos", "monte", "montes", "monótona", "monótonas", "monótono", "monótonos", "oculta", "ocultam", "pilha", "pilhas", "pipeline", "pipelines", "pivô", "pivôs", "preenchimento", "preenchimentos", "primo", "primos", "profundidade", "profundidades", "projeção", "projeções", "pré-requisito", "pré-requisitos", "raiz", "ramo", "ramos", "rank", "ranks", "raízes", "receita", "receitas", "registrador", "registradores", "relacionamento", "relacionamentos", "relaxar", "relação", "relações", "renomeação", "renomeações", "representante", "representantes", "restrição", "restrições", "seleção", "seleções", "simples", "sucessor", "sucessores", "símbolo", "símbolos", "termina", "terminam", "terminação", "terminações", "transição", "transições", "tupla", "tuplas", "união", "uniões", "variante", "variantes", "viabilidade", "viabilidades", "visão", "visões", "viáveis", "viável", "índice", "índices"}  # drafted from book3_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
