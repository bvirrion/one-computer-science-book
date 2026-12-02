"""Book 1 -- hi. Curation only; the rules live in tools/termlink/.

The hi pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 1 --lang hi --unwrap --apply
  python3 tools/link_defined_terms.py --book 1 --lang hi --apply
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
STOP = {'फ़ॉर्मूले', 'क्षेत्र', 'कुंजी', 'एंट्रीज़', 'प्रकारों', 'लंबाई', 'रिकॉर्ड', 'विंडो', 'क्षेत्रों', 'क्लॉक्स', 'टाइप्स', 'घड़ियाँ', 'खंड', 'लंबाइयाँ', 'विंडोज़', 'टाइप', 'क्लासेज़', 'क्लॉक', 'अभिलेख', 'फ़ील्ड', 'फ़ॉर्मूला', 'की', 'क्लास', 'कोर', 'फ़ील्ड्स', 'सूत्रों', 'अक्षर', 'खिड़कियाँ', 'ब्लॉक', 'वर्ग', 'अपडेट', 'प्रकार', 'वर्गों', 'अपडेट्स', 'आर्गुमेंट', 'कुंजियाँ', 'आर्गुमेंट्स', 'प्रविष्टि', 'खंडों', 'अभिलेखों', 'शाखा', 'शाखाएँ', 'प्रविष्टियाँ', 'घड़ी', 'सूत्र', 'खिड़की', 'एंट्री', 'ब्लॉक्स', 'कोरें', 'रिकॉर्ड्स'}  # + two-sense words from the per-target link census (2026-12-02)
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
