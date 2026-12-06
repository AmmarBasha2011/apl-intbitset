"""مولّد تلقائياً — مكتبة intbitset لـ APL.

مكتبة intbitset للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية intbitset، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

INTBITSET_FUNCS = {
    "ينتبيتسيت_ينتبيتسيت": "intbitset.intbitset",
    "ينتبيتسيت_ينتبيتسيت_أضف": "intbitset.intbitset.add",
    "ينتبيتسيت_ينتبيتسيت_اتحاد": "intbitset.intbitset.union",
    "ينتبيتسيت_ينتبيتسيت_اتحاد_حدّث": "intbitset.intbitset.union_update",
    "ينتبيتسيت_ينتبيتسيت_احذف": "intbitset.intbitset.remove",
    "ينتبيتسيت_ينتبيتسيت_اسحب": "intbitset.intbitset.pop",
    "ينتبيتسيت_ينتبيتسيت_امسح": "intbitset.intbitset.clear",
    "ينتبيتسيت_ينتبيتسيت_انسخ": "intbitset.intbitset.copy",
    "ينتبيتسيت_ينتبيتسيت_تجاهل": "intbitset.intbitset.discard",
    "ينتبيتسيت_ينتبيتسيت_تقاطع": "intbitset.intbitset.intersection",
    "ينتبيتسيت_ينتبيتسيت_تقاطع_حدّث": "intbitset.intbitset.intersection_update",
    "ينتبيتسيت_ينتبيتسيت_توليست": "intbitset.intbitset.tolist",
    "ينتبيتسيت_ينتبيتسيت_جزئية": "intbitset.intbitset.issubset",
    "ينتبيتسيت_ينتبيتسيت_جلب_الوكاتيد": "intbitset.intbitset.get_allocated",
    "ينتبيتسيت_ينتبيتسيت_جلب_حجم": "intbitset.intbitset.get_size",
    "ينتبيتسيت_ينتبيتسيت_جلب_وردبيتسيز": "intbitset.intbitset.get_wordbitsize",
    "ينتبيتسيت_ينتبيتسيت_جلب_وردبيتسيز_2": "intbitset.intbitset.get_wordbytsize",
    "ينتبيتسيت_ينتبيتسيت_حدّث": "intbitset.intbitset.update",
    "ينتبيتسيت_ينتبيتسيت_حدّث_ويث_سيجنس": "intbitset.intbitset.update_with_signs",
    "ينتبيتسيت_ينتبيتسيت_ستربيتس": "intbitset.intbitset.strbits",
    "ينتبيتسيت_ينتبيتسيت_شاملة": "intbitset.intbitset.issuperset",
    "ينتبيتسيت_ينتبيتسيت_فاستدومب": "intbitset.intbitset.fastdump",
    "ينتبيتسيت_ينتبيتسيت_فاستلود": "intbitset.intbitset.fastload",
    "ينتبيتسيت_ينتبيتسيت_فرق": "intbitset.intbitset.difference",
    "ينتبيتسيت_ينتبيتسيت_فرق_حدّث": "intbitset.intbitset.difference_update",
    "ينتبيتسيت_ينتبيتسيت_متماثل_فرق": "intbitset.intbitset.symmetric_difference",
    "ينتبيتسيت_ينتبيتسيت_متماثل_فرق_حدّث": "intbitset.intbitset.symmetric_difference_update",
    "ينتبيتسيت_ينتبيتسيت_مكرر": "intbitset.intbitset_iterator",
    "ينتبيتسيت_ينتبيتسيت_هل_ينفينيت": "intbitset.intbitset.is_infinite",
    "ينتبيتسيت_ينتبيتسيت_يسديسجوينت": "intbitset.intbitset.isdisjoint",
    "ينتبيتسيت_ينتبيتسيت_يكستراكت_فينيت_قائمة": "intbitset.intbitset.extract_finite_list",
}

INTBITSET_CONSTS = {
    "ينتبيتسيت_CFG_ينتبيتسيت_ينابل_سانيتي_تشيكس": "intbitset.CFG_INTBITSET_ENABLE_SANITY_CHECKS",
}

IMPORT_MODULES = ['intbitset']
IMPORT_CHECK = r"(?<![\w.])(?:intbitset)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

INTBITSET_HELP = [
    "# intbitset - مكتبة intbitset للغة APL",
]

_INTBITSET_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _intbitset_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in INTBITSET_CONSTS:
        return INTBITSET_CONSTS[word]
    if word in INTBITSET_FUNCS:
        return INTBITSET_FUNCS[word] + (open_paren or "")
    return match.group(0)


def INTBITSET_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _INTBITSET_TOKEN.sub(_intbitset_replace, text)
