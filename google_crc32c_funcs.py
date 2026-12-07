"""مولّد تلقائياً — مكتبة google_crc32c لـ APL.

مكتبة google_crc32c للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية google_crc32c، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

GOOGLE_CRC32C_FUNCS = {
    "جوجل_كرك_32_ك_بيثون_تشيكسوم": "google_crc32c.python.Checksum",
    "جوجل_كرك_32_ك_بيثون_تشيكسوم_حدّث": "google_crc32c.python.Checksum.update",
    "جوجل_كرك_32_ك_بيثون_قيمة": "google_crc32c.python.value",
    "جوجل_كرك_32_ك_بيثون_مدّد": "google_crc32c.python.extend",
    "جوجل_كرك_32_ك_سيكست_تشيكسوم": "google_crc32c.cext.Checksum",
    "جوجل_كرك_32_ك_سيكست_تشيكسوم_حدّث": "google_crc32c.cext.Checksum.update",
}

GOOGLE_CRC32C_CONSTS = {
    "جوجل_كرك_32_ك_GIL_ريليس_ثريشولد": "google_crc32c.GIL_RELEASE_THRESHOLD",
    "جوجل_كرك_32_ك_بيثون_GIL_ريليس_ثريشولد": "google_crc32c.python.GIL_RELEASE_THRESHOLD",
    "جوجل_كرك_32_ك_سيكست_GIL_ريليس_ثريشولد": "google_crc32c.cext.GIL_RELEASE_THRESHOLD",
}

IMPORT_MODULES = ['google_crc32c', 'google_crc32c.cext', 'google_crc32c.python']
IMPORT_CHECK = r"(?<![\w.])(?:google_crc32c)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

GOOGLE_CRC32C_HELP = [
    "# google_crc32c - مكتبة google_crc32c للغة APL",
]

_GOOGLE_CRC32C_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _google_crc32c_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in GOOGLE_CRC32C_CONSTS:
        return GOOGLE_CRC32C_CONSTS[word]
    if word in GOOGLE_CRC32C_FUNCS:
        return GOOGLE_CRC32C_FUNCS[word] + (open_paren or "")
    return match.group(0)


def GOOGLE_CRC32C_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _GOOGLE_CRC32C_TOKEN.sub(_google_crc32c_replace, text)
