"""مولّد تلقائياً — مكتبة stdlibs لـ APL.

مكتبة stdlibs للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية stdlibs، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

STDLIBS_FUNCS = {
    "ستدليبس_ستدليب_مودول_ناميس": "stdlibs.stdlib_module_names",
    "ستدليبس_فيتش_اكتب_تمبل": "stdlibs.fetch.write_tmpl",
    "ستدليبس_فيتش_تري_بارس": "stdlibs.fetch.try_parse",
    "ستدليبس_فيتش_ريجين": "stdlibs.fetch.regen",
    "ستدليبس_فيتش_ريجين_كل": "stdlibs.fetch.regen_all",
    "ستدليبس_فيتش_ريليسيس_جلب_لينكس": "stdlibs.fetch_releases.get_links",
    "ستدليبس_فيتش_ريليسيس_ريجين_ورلس": "stdlibs.fetch_releases.regen_urls",
    "ستدليبس_فيتش_يكستينسيون_فيسيتور": "stdlibs.fetch.ExtensionVisitor",
    "ستدليبس_فيتش_يكستينسيون_فيسيتور_فيسيت_استدعاء": "stdlibs.fetch.ExtensionVisitor.visit_Call",
    "ستدليبس_فيتش_يكستينسيون_فيسيتور_فيسيت_اسيجن": "stdlibs.fetch.ExtensionVisitor.visit_Assign",
}

STDLIBS_CONSTS = {
    "ستدليبس_ALL": "stdlibs.ALL",
    "ستدليبس_فيتش_API_TMPL": "stdlibs.fetch.API_TMPL",
    "ستدليبس_فيتش_API_انتشور": "stdlibs.fetch.API_ANCHOR",
    "ستدليبس_فيتش_KNOWN_TMPL": "stdlibs.fetch.KNOWN_TMPL",
    "ستدليبس_فيتش_MY_كوبيريغت_هيدير": "stdlibs.fetch.MY_COPYRIGHT_HEADER",
    "ستدليبس_فيتش_جينيراتيد_TMPL": "stdlibs.fetch.GENERATED_TMPL",
    "ستدليبس_فيتش_ريليسيس_BASE_URL": "stdlibs.fetch_releases.BASE_URL",
}

IMPORT_MODULES = ['stdlibs', 'stdlibs.fetch', 'stdlibs.fetch_releases']
IMPORT_CHECK = r"(?<![\w.])(?:stdlibs)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

STDLIBS_HELP = [
    "# stdlibs - مكتبة stdlibs للغة APL",
]

_STDLIBS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _stdlibs_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in STDLIBS_CONSTS:
        return STDLIBS_CONSTS[word]
    if word in STDLIBS_FUNCS:
        return STDLIBS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def STDLIBS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _STDLIBS_TOKEN.sub(_stdlibs_replace, text)
