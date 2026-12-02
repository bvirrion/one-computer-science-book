"""Book 2 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 2 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 2 --lang pt --apply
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
STOP = {"Agrupamento", "Agrupamentos", "Biblioteca", "Bibliotecas", "Camada", "Camadas", "Compressão", "Compressões", "Comprimento", "Comprimentos", "Desempacotamento", "Escalonamento", "Escalonamentos", "Recursão", "agregado", "agregados", "agrupamento", "agrupamentos", "alias", "aliases", "alinhamento", "alinhamentos", "anomalia", "anomalias", "aresta", "arestas", "asserção", "asserções", "atributo", "atributos", "balanceada", "balanceadas", "balanceado", "balanceados", "barramento", "barramentos", "biblioteca", "bibliotecas", "cabeçalho", "cabeçalhos", "camada", "camadas", "caminho", "caminhos", "canônica", "canônicas", "canônico", "canônicos", "caractere", "caracteres", "caso de teste", "casos de teste", "centro", "centros", "certificado", "certificados", "ciclo", "ciclos", "classe", "classes", "codificação", "codificações", "comando", "comandos", "compilador", "compiladores", "compressão", "compressões", "comprimento", "comprimentos", "conexa", "conexas", "conexo", "conexos", "conjunto", "conjuntos", "constante", "constantes", "consulta", "consultas", "convergida", "convergidas", "convergido", "convergidos", "convergência", "convergências", "correta", "corretas", "correto", "corretos", "custo", "custos", "célula", "células", "decodificador", "decodificadores", "degenerada", "degeneradas", "degenerado", "degenerados", "descritor", "descritores", "desempacotamento", "desempilhar", "deslocamento", "deslocamentos", "distância", "distâncias", "diâmetro", "diâmetros", "domínio", "domínios", "empilhar", "escalonamento", "escalonamentos", "especificação", "especificações", "esquema", "esquemas", "estado", "estados", "estavelmente", "estouro", "estouros", "estáveis", "estável", "evento", "eventos", "expoente", "expoentes", "fila", "filas", "filha", "filhas", "filho", "filhos", "flag", "flags", "forma", "formas", "fragmento", "fragmentos", "grau", "graus", "grupo", "grupos", "instância", "instâncias", "intercalação", "intercalações", "interface", "interfaces", "junção", "junções", "linha", "linhas", "melhor caso", "melhores casos", "metadados", "método", "métodos", "módulo", "módulos", "nó", "nós", "objetivo", "objetivos", "ocorrência", "ocorrências", "opção", "opções", "padrão", "padrões", "pai", "pais", "parâmetro", "parâmetros", "pilha", "pilhas", "pior caso", "piores casos", "pipe", "pipes", "predecessor", "predecessores", "prefixo", "prefixos", "processo", "processos", "profundidade", "profundidades", "projeção", "projeções", "protocolo", "protocolos", "quadro", "quadros", "quanta", "quantum", "raio", "raios", "raiz", "raízes", "recursão", "redundância", "redundâncias", "relação", "relações", "requisição", "requisições", "resposta", "respostas", "rota", "rotas", "rótulo", "rótulos", "sais", "sal", "salto", "saltos", "seleção", "seleções", "sessão", "sessões", "shell", "shells", "simulador", "simuladores", "sinais", "sinal", "subproblema", "subproblemas", "subárvore", "subárvores", "sucessor", "sucessores", "tamanho", "tamanhos", "tempo limite", "tempos limite", "terminação", "terminações", "transição", "transições", "tupla", "tuplas", "usuário", "usuários", "variante", "variantes", "vizinha", "vizinhas", "vizinho", "vizinhos", "vértice", "vértices", "árvore", "árvores"}  # drafted from book2_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
