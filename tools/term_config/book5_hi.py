"""Book 5 -- hi. Curation only; the rules live in tools/termlink/.

The hi pilot edition (2026-11-29). STOP keeps a term linkable in its own chapter and nowhere else; DROP removes it
everywhere. Curated from this edition's link census against the English twin. Regenerate with:
  python3 tools/link_defined_terms.py --book 5 --lang hi --unwrap --apply
  python3 tools/link_defined_terms.py --book 5 --lang hi --apply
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
STOP = {"अतिथि", "अतिथियाँ", "अमूर्तन", "अस्थायी", "आवरण", "आवश्यकता", "आवश्यकताएँ", "एन्कोडिंग", "एप्लिकेशन", "एप्लिकेशनें", "एफ़िन", "कंटेनर", "कंटेनर्स", "कचरा", "कट", "कटें", "कर्नेल", "कर्नेल्स", "कार्य", "कॉन्फ़िगरेशन", "कॉन्फ़िगरेशनें", "क्रम", "क्रमिक", "क्रमिक रूप से", "क्लस्टर्ड", "क्षमता", "क्षमताएँ", "गैर-तुच्छ", "चतुष्टक", "चेकपॉइंट", "चेकपॉइंट्स", "छाया डालता है", "जीवंतता", "टाइल", "टाइल्स", "टोकन", "ट्रिगर", "ट्रिगर्स", "ट्रैप", "ट्रैप्स", "दक्षता", "परिभाषा", "परिभाषाएँ", "पहुँच योग्य", "पहुँचयोग्यता", "पेज", "पैडिंग", "पैडिंग्स", "प्रगति", "प्रभुत्व रखता है", "फ़्रेम", "फ़्रेम्स", "मॉनिटर", "मॉनिटर्स", "रैखिक", "लाइव", "लीडर", "लीडर्स", "शब्दार्थिक", "श्रिंकिंग", "संपत्ति", "संपत्तियाँ", "संरक्षण", "सत्यापनकर्ता", "समय-सीमा", "समय-सीमाएँ", "समानांतरता", "सही", "सुरक्षित", "स्टब", "स्टब्स", "हैंडल", "हैंडल्स", "होस्ट", "होस्ट्स"}  # drafted from book5_en.py STOP by claude-haiku-5-5 (stop_draft.py), 2026-11-29
NO_CAPITAL = set()
EXTRA = {}
DROP = set()
DERIVED = {}
