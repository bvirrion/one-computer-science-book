"""Book 5 -- pt. Curation only; the rules live in tools/termlink/.

The pt pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang pt --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang pt --apply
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
STOP = {"abstração", "abstrações", "afim", "afins", "agrupada", "agrupadas", "agrupado", "agrupados", "alcançabilidade", "alcançabilidades", "alcançáveis", "alcançável", "aplicação", "aplicações", "armadilha", "armadilhas", "ativo", "ativos", "bloco", "blocos", "capacidade", "capacidades", "cobertura", "coberturas", "codificação", "codificações", "configuração", "configurações", "contêiner", "contêineres", "convidada", "convidadas", "convidado", "convidados", "correta", "corretas", "correto", "corretos", "corte", "cortes", "definição", "definições", "domina", "dominam", "eficiência", "eficiências", "gatilho", "gatilhos", "hospedeira", "hospedeiras", "hospedeiro", "hospedeiros", "linear", "lineares", "lixo", "lixos", "líder", "líderes", "manipulador", "manipuladores", "monitor", "monitores", "não triviais", "não trivial", "núcleo", "núcleos", "ordem", "ordens", "paralelismo", "paralelismos", "ponto de verificação", "pontos de verificação", "prazo", "prazos", "preenchimento", "preenchimentos", "preservação", "preservações", "progresso", "progressos", "página", "páginas", "quadro", "quadros", "quádrupla", "quádruplas", "quádruplo", "quádruplos", "redução", "reduções", "requisito", "requisitos", "segura", "seguras", "seguro", "seguros", "semântica", "semânticas", "semântico", "semânticos", "seriais", "serial", "serialmente", "sombreia", "sombreiam", "stub", "stubs", "temporária", "temporárias", "temporário", "temporários", "token", "tokens", "trabalho", "trabalhos", "verificador", "verificadora", "verificadoras", "verificadores", "viva", "vivacidade", "vivacidades", "vivas", "vivo", "vivos"}  # drafted from book5_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
