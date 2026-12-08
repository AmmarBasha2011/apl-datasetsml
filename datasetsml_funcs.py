"""مولّد تلقائياً — مكتبة datasetsml لـ APL.

مكتبة datasetsml للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية DatasetsML، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DATASETSML_FUNCS = {
    "داتاسيتس_ML_مين_د_1": "DatasetsML.main.d1",
    "داتاسيتس_ML_مين_د_2": "DatasetsML.main.d2",
    "داتاسيتس_ML_مين_ق_1": "DatasetsML.main.q1",
    "داتاسيتس_ML_مين_ق_2": "DatasetsML.main.q2",
    "داتاسيتس_ML_مين_ق_3": "DatasetsML.main.q3",
    "داتاسيتس_ML_مين_ق_4": "DatasetsML.main.q4",
    "داتاسيتس_ML_مين_ق_5": "DatasetsML.main.q5",
    "داتاسيتس_ML_مين_ق_6": "DatasetsML.main.q6",
    "داتاسيتس_ML_مين_ق_7": "DatasetsML.main.q7",
    "داتاسيتس_ML_مين_ق_8": "DatasetsML.main.q8",
    "داتاسيتس_ML_مين_ق_9": "DatasetsML.main.q9",
}

DATASETSML_CONSTS = {
}

IMPORT_MODULES = ['DatasetsML', 'DatasetsML.main']
IMPORT_CHECK = r"(?<![\w.])(?:DatasetsML)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DATASETSML_HELP = [
    "# datasetsml - مكتبة datasetsml للغة APL",
]

_DATASETSML_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _datasetsml_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DATASETSML_CONSTS:
        return DATASETSML_CONSTS[word]
    if word in DATASETSML_FUNCS:
        return DATASETSML_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DATASETSML_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DATASETSML_TOKEN.sub(_datasetsml_replace, text)
