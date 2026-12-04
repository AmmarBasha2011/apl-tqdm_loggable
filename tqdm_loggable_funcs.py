"""مولّد تلقائياً — مكتبة tqdm_loggable لـ APL.

مكتبة tqdm_loggable للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية tqdm_loggable، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TQDM_LOGGABLE_FUNCS = {
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل": "tqdm_loggable.tqdm_logging.tqdm_logging",
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل_أغلق": "tqdm_loggable.tqdm_logging.tqdm_logging.close",
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل_ديسبلي": "tqdm_loggable.tqdm_logging.tqdm_logging.display",
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل_شاولد_ثروتل_تسجيل": "tqdm_loggable.tqdm_logging.tqdm_logging.should_throttle_logging",
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل_ضبط_بوستفيكس": "tqdm_loggable.tqdm_logging.tqdm_logging.set_postfix",
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل_ضبط_سجل_معدل": "tqdm_loggable.tqdm_logging.tqdm_logging.set_log_rate",
    "تقدم_لوجابل_تقدم_تسجيل_تقدم_تسجيل_ضبط_ليفيل": "tqdm_loggable.tqdm_logging.tqdm_logging.set_level",
    "تقدم_لوجابل_مانوال_تيستس_مين": "tqdm_loggable.manual_tests.main",
    "تقدم_لوجابل_وتيلس_جلب_فورسيد_بروجريس_نمط": "tqdm_loggable.utils.get_forced_progress_mode",
    "تقدم_لوجابل_وتيلس_هل_ستداوت_فقط_سيسيون": "tqdm_loggable.utils.is_stdout_only_session",
    "تقدم_لوجابل_وتيلس_هل_كونتيناوس_ينتيجراتيون": "tqdm_loggable.utils.is_continous_integration",
    "تقدم_لوجابل_وتيلس_هل_نوتيبوك": "tqdm_loggable.utils.is_notebook",
    "تقدم_لوجابل_وتيلس_هل_ينتيراكتيف_سيسيون": "tqdm_loggable.utils.is_interactive_session",
}

TQDM_LOGGABLE_CONSTS = {
    "تقدم_لوجابل_اوتو_ينتيراكتيف_TQDM": "tqdm_loggable.auto.INTERACTIVE_TQDM",
}

IMPORT_MODULES = ['tqdm_loggable', 'tqdm_loggable.auto', 'tqdm_loggable.manual_tests', 'tqdm_loggable.tqdm_logging', 'tqdm_loggable.utils']
IMPORT_CHECK = r"(?<![\w.])(?:tqdm_loggable)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TQDM_LOGGABLE_HELP = [
    "# tqdm_loggable - مكتبة tqdm_loggable للغة APL",
]

_TQDM_LOGGABLE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _tqdm_loggable_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TQDM_LOGGABLE_CONSTS:
        return TQDM_LOGGABLE_CONSTS[word]
    if word in TQDM_LOGGABLE_FUNCS:
        return TQDM_LOGGABLE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TQDM_LOGGABLE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TQDM_LOGGABLE_TOKEN.sub(_tqdm_loggable_replace, text)
