"""مولّد تلقائياً — مكتبة fillmore لـ APL.

مكتبة fillmore للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية fillmore، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FILLMORE_FUNCS = {
    "فيلمور_سكروبير_بويلد_سكروب_كوكيس": "fillmore.scrubber.build_scrub_cookies",
    "فيلمور_سكروبير_بويلد_سكروب_كويري_نص": "fillmore.scrubber.build_scrub_query_string",
    "فيلمور_سكروبير_ثينج_2_فون": "fillmore.scrubber.thing2fun",
    "فيلمور_سكروبير_رول": "fillmore.scrubber.Rule",
    "فيلمور_سكروبير_رول_خطأ": "fillmore.scrubber.RuleError",
    "فيلمور_سكروبير_رول_مسار_خطأ": "fillmore.scrubber.RulePathError",
    "فيلمور_سكروبير_سكروب": "fillmore.scrubber.scrub",
    "فيلمور_سكروبير_سكروبير": "fillmore.scrubber.Scrubber",
    "فيلمور_سكروبير_نص_2_قائمة": "fillmore.scrubber.str2list",
    "فيلمور_ليبسينتري_ضبط_وب_سينتري": "fillmore.libsentry.set_up_sentry",
}

FILLMORE_CONSTS = {
    "فيلمور_سكروبير_MASK_TEXT": "fillmore.scrubber.MASK_TEXT",
    "فيلمور_سكروبير_مودول_NAME": "fillmore.SCRUBBER_MODULE_NAME",
    "فيلمور_ليبسينتري_سكروبير_مودول_NAME": "fillmore.libsentry.SCRUBBER_MODULE_NAME",
}

IMPORT_MODULES = ['fillmore', 'fillmore.libsentry', 'fillmore.scrubber']
IMPORT_CHECK = r"(?<![\w.])(?:fillmore)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FILLMORE_HELP = [
    "# fillmore - مكتبة fillmore للغة APL",
]

_FILLMORE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _fillmore_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FILLMORE_CONSTS:
        return FILLMORE_CONSTS[word]
    if word in FILLMORE_FUNCS:
        return FILLMORE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FILLMORE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FILLMORE_TOKEN.sub(_fillmore_replace, text)
