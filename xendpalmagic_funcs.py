"""مولّد تلقائياً — مكتبة xendpalmagic لـ APL.

مكتبة xendpalmagic للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xendpalmagic، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XENDPALMAGIC_FUNCS = {
    "كسيندبالماجيك_كور_ملف_سيجناتور_ماتشير": "xendpalmagic.core.FileSignatureMatcher",
    "كسيندبالماجيك_كور_ملف_سيجناتور_ماتشير_أضف_كوستوم_سيجناتور": "xendpalmagic.core.FileSignatureMatcher.add_custom_signature",
    "كسيندبالماجيك_كور_ملف_سيجناتور_ماتشير_أضف_ور_حدّث_ميم_نوع": "xendpalmagic.core.FileSignatureMatcher.add_or_update_mime_type",
    "كسيندبالماجيك_كور_ملف_سيجناتور_ماتشير_اقرأ_ملف_سيجناتور": "xendpalmagic.core.FileSignatureMatcher.read_file_signature",
    "كسيندبالماجيك_كور_ملف_سيجناتور_ماتشير_ديتيرمين_ملف_نوع": "xendpalmagic.core.FileSignatureMatcher.determine_file_type",
    "كسيندبالماجيك_كور_ملف_سيجناتور_ماتشير_طابق_سيجناتور": "xendpalmagic.core.FileSignatureMatcher.match_signature",
    "كسيندبالماجيك_يكسيبتيونس_ملف_نوت_فاوند_خطأ": "xendpalmagic.exceptions.FileNotFoundError",
    "كسيندبالماجيك_يكسيبتيونس_ينفاليد_ريتورن_نوع_خطأ": "xendpalmagic.exceptions.InvalidReturnTypeError",
    "كسيندبالماجيك_يكسيبتيونس_ينفاليد_سيجناتور_خطأ": "xendpalmagic.exceptions.InvalidSignatureError",
    "كسيندبالماجيك_يكسيبتيونس_ينفاليد_يكستينسيون_خطأ": "xendpalmagic.exceptions.InvalidExtensionError",
}

XENDPALMAGIC_CONSTS = {
}

IMPORT_MODULES = ['xendpalmagic', 'xendpalmagic.core', 'xendpalmagic.exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:xendpalmagic)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XENDPALMAGIC_HELP = [
    "# xendpalmagic - مكتبة xendpalmagic للغة APL",
]

_XENDPALMAGIC_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xendpalmagic_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XENDPALMAGIC_CONSTS:
        return XENDPALMAGIC_CONSTS[word]
    if word in XENDPALMAGIC_FUNCS:
        return XENDPALMAGIC_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XENDPALMAGIC_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XENDPALMAGIC_TOKEN.sub(_xendpalmagic_replace, text)
