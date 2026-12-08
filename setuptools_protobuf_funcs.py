"""مولّد تلقائياً — مكتبة setuptools_protobuf لـ APL.

مكتبة setuptools_protobuf للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية setuptools_protobuf، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SETUPTOOLS_PROTOBUF_FUNCS = {
    "سيتوبتولس_بروتوبوف_بروتوبوف": "setuptools_protobuf.Protobuf",
    "سيتوبتولس_بروتوبوف_بروتوبوف_اوتبوتس": "setuptools_protobuf.Protobuf.outputs",
    "سيتوبتولس_بروتوبوف_بروتوبوف_اوتبوتس_مسار": "setuptools_protobuf.Protobuf.outputs_path",
    "سيتوبتولس_بروتوبوف_بروتوبوفس": "setuptools_protobuf.protobufs",
    "سيتوبتولس_بروتوبوف_بويلد_بروتوبوف": "setuptools_protobuf.build_protobuf",
    "سيتوبتولس_بروتوبوف_بويلد_بروتوبوف_جلب_اوتبوتس": "setuptools_protobuf.build_protobuf.get_outputs",
    "سيتوبتولس_بروتوبوف_بويلد_بروتوبوف_جلب_ساورك_فيليس": "setuptools_protobuf.build_protobuf.get_source_files",
    "سيتوبتولس_بروتوبوف_بويلد_بروتوبوف_شغّل": "setuptools_protobuf.build_protobuf.run",
    "سيتوبتولس_بروتوبوف_بويلد_بروتوبوف_فيناليز_خيارات": "setuptools_protobuf.build_protobuf.finalize_options",
    "سيتوبتولس_بروتوبوف_بويلد_بروتوبوف_ينيتياليز_خيارات": "setuptools_protobuf.build_protobuf.initialize_options",
    "سيتوبتولس_بروتوبوف_بيبروجيكتومل_إعداد": "setuptools_protobuf.pyprojecttoml_config",
    "سيتوبتولس_بروتوبوف_جد_يكسيكوتابل": "setuptools_protobuf.find_executable",
    "سيتوبتولس_بروتوبوف_جلب_بروتوك": "setuptools_protobuf.get_protoc",
    "سيتوبتولس_بروتوبوف_حمّل_بيبروجيكت_إعداد": "setuptools_protobuf.load_pyproject_config",
    "سيتوبتولس_بروتوبوف_كلين_بروتوبوف": "setuptools_protobuf.clean_protobuf",
    "سيتوبتولس_بروتوبوف_كلين_بروتوبوف_شغّل": "setuptools_protobuf.clean_protobuf.run",
    "سيتوبتولس_بروتوبوف_كلين_بروتوبوف_فيناليز_خيارات": "setuptools_protobuf.clean_protobuf.finalize_options",
    "سيتوبتولس_بروتوبوف_كلين_بروتوبوف_ينيتياليز_خيارات": "setuptools_protobuf.clean_protobuf.initialize_options",
    "سيتوبتولس_بروتوبوف_يملك_بروتوبوف": "setuptools_protobuf.has_protobuf",
}

SETUPTOOLS_PROTOBUF_CONSTS = {
}

IMPORT_MODULES = ['setuptools_protobuf']
IMPORT_CHECK = r"(?<![\w.])(?:setuptools_protobuf)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SETUPTOOLS_PROTOBUF_HELP = [
    "# setuptools_protobuf - مكتبة setuptools_protobuf للغة APL",
]

_SETUPTOOLS_PROTOBUF_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _setuptools_protobuf_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SETUPTOOLS_PROTOBUF_CONSTS:
        return SETUPTOOLS_PROTOBUF_CONSTS[word]
    if word in SETUPTOOLS_PROTOBUF_FUNCS:
        return SETUPTOOLS_PROTOBUF_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SETUPTOOLS_PROTOBUF_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SETUPTOOLS_PROTOBUF_TOKEN.sub(_setuptools_protobuf_replace, text)
