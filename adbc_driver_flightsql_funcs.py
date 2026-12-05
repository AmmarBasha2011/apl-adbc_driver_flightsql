"""مولّد تلقائياً — مكتبة adbc_driver_flightsql لـ APL.

مكتبة adbc_driver_flightsql للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية adbc_driver_flightsql، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ADBC_DRIVER_FLIGHTSQL_FUNCS = {
    "ادبك_دريفير_فليغتسقل_O_اوث_توكين_نوع": "adbc_driver_flightsql.OAuthTokenType",
    "ادبك_دريفير_فليغتسقل_O_اوث_فلو_نوع": "adbc_driver_flightsql.OAuthFlowType",
    "ادبك_دريفير_فليغتسقل_داتاباس_خيارات": "adbc_driver_flightsql.DatabaseOptions",
    "ادبك_دريفير_فليغتسقل_دبابي_كونيكت": "adbc_driver_flightsql.dbapi.connect",
    "ادبك_دريفير_فليغتسقل_ستاتيمينت_خيارات": "adbc_driver_flightsql.StatementOptions",
    "ادبك_دريفير_فليغتسقل_كونيكت": "adbc_driver_flightsql.connect",
    "ادبك_دريفير_فليغتسقل_كونيكتيون_خيارات": "adbc_driver_flightsql.ConnectionOptions",
}

ADBC_DRIVER_FLIGHTSQL_CONSTS = {
}

IMPORT_MODULES = ['adbc_driver_flightsql', 'adbc_driver_flightsql.dbapi']
IMPORT_CHECK = r"(?<![\w.])(?:adbc_driver_flightsql)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ADBC_DRIVER_FLIGHTSQL_HELP = [
    "# adbc_driver_flightsql - مكتبة adbc_driver_flightsql للغة APL",
]

_ADBC_DRIVER_FLIGHTSQL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _adbc_driver_flightsql_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ADBC_DRIVER_FLIGHTSQL_CONSTS:
        return ADBC_DRIVER_FLIGHTSQL_CONSTS[word]
    if word in ADBC_DRIVER_FLIGHTSQL_FUNCS:
        return ADBC_DRIVER_FLIGHTSQL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ADBC_DRIVER_FLIGHTSQL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ADBC_DRIVER_FLIGHTSQL_TOKEN.sub(_adbc_driver_flightsql_replace, text)
