"""مولّد تلقائياً — مكتبة cron_validator لـ APL.

مكتبة cron_validator للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cron_validator، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CRON_VALIDATOR_FUNCS = {
    "كرون_فاليداتور_ريجيكسيس_طابق_آخر_يليمينت": "cron_validator.regexes.MatchLastElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_آخر_يليمينت_طابق": "cron_validator.regexes.MatchLastElement.match",
    "كرون_فاليداتور_ريجيكسيس_طابق_أسبوع_يوم_يليمينت": "cron_validator.regexes.MatchWeekDayElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_أسبوع_يوم_يليمينت_طابق": "cron_validator.regexes.MatchWeekDayElement.match",
    "كرون_فاليداتور_ريجيكسيس_طابق_أسبوع_يوم_يليمينت_كالكولات_كلوسيست_ويكدي": "cron_validator.regexes.MatchWeekDayElement.calculate_closest_weekday",
    "كرون_فاليداتور_ريجيكسيس_طابق_سبيسيفيك_يليمينت": "cron_validator.regexes.MatchSpecificElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_سبيسيفيك_يليمينت_طابق": "cron_validator.regexes.MatchSpecificElement.match",
    "كرون_فاليداتور_ريجيكسيس_طابق_ستيب_يليمينت": "cron_validator.regexes.MatchStepElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_ستيب_يليمينت_طابق": "cron_validator.regexes.MatchStepElement.match",
    "كرون_فاليداتور_ريجيكسيس_طابق_قائمة_يليمينت": "cron_validator.regexes.MatchListElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_قائمة_يليمينت_طابق": "cron_validator.regexes.MatchListElement.match",
    "كرون_فاليداتور_ريجيكسيس_طابق_كل_يليمينت": "cron_validator.regexes.MatchAllElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_كل_يليمينت_طابق": "cron_validator.regexes.MatchAllElement.match",
    "كرون_فاليداتور_ريجيكسيس_طابق_مدى_يليمينت": "cron_validator.regexes.MatchRangeElement",
    "كرون_فاليداتور_ريجيكسيس_طابق_مدى_يليمينت_طابق": "cron_validator.regexes.MatchRangeElement.match",
    "كرون_فاليداتور_ريجيكسيس_فيرسيون": "cron_validator.regexes.Version",
    "كرون_فاليداتور_ريجيكسيس_يليمينت": "cron_validator.regexes.Element",
    "كرون_فاليداتور_ريجيكسيس_يليمينت_جزء": "cron_validator.regexes.ElementPart",
    "كرون_فاليداتور_ريجيكسيس_يليمينت_طابق": "cron_validator.regexes.Element.match",
    "كرون_فاليداتور_ريجيكسيس_يليمينت_كيند": "cron_validator.regexes.ElementKind",
    "كرون_فاليداتور_ستشيدولير_كرون_ستشيدولير": "cron_validator.scheduler.CronScheduler",
    "كرون_فاليداتور_ستشيدولير_كرون_ستشيدولير_وقت_فور_يكسيكوتيون": "cron_validator.scheduler.CronScheduler.time_for_execution",
    "كرون_فاليداتور_فاليداتور_كرون_فاليداتور": "cron_validator.validator.CronValidator",
    "كرون_فاليداتور_فاليداتور_كرون_فاليداتور_بارس": "cron_validator.validator.CronValidator.parse",
    "كرون_فاليداتور_فاليداتور_كرون_فاليداتور_جلب_يكسيكوتيون_وقت": "cron_validator.validator.CronValidator.get_execution_time",
    "كرون_فاليداتور_فاليداتور_كرون_فاليداتور_طابق_تاريخ_ووقت": "cron_validator.validator.CronValidator.match_datetime",
    "كرون_فاليداتور_فاليداتور_كرون_فاليداتور_طابق_تيميستامب": "cron_validator.validator.CronValidator.match_timestamp",
    "كرون_فاليداتور_وتيل_تس_إلى_تاريخ_ووقت": "cron_validator.util.ts_to_datetime",
    "كرون_فاليداتور_وتيل_جلب_تز": "cron_validator.util.get_tz",
    "كرون_فاليداتور_وتيل_ريبلاك_ناميس": "cron_validator.util.replace_names",
    "كرون_فاليداتور_وتيل_نص_إلى_تاريخ_ووقت": "cron_validator.util.str_to_datetime",
}

CRON_VALIDATOR_CONSTS = {
}

IMPORT_MODULES = ['cron_validator', 'cron_validator.regexes', 'cron_validator.scheduler', 'cron_validator.util', 'cron_validator.validator']
IMPORT_CHECK = r"(?<![\w.])(?:cron_validator)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CRON_VALIDATOR_HELP = [
    "# cron_validator - مكتبة cron_validator للغة APL",
]

_CRON_VALIDATOR_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cron_validator_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CRON_VALIDATOR_CONSTS:
        return CRON_VALIDATOR_CONSTS[word]
    if word in CRON_VALIDATOR_FUNCS:
        return CRON_VALIDATOR_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CRON_VALIDATOR_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CRON_VALIDATOR_TOKEN.sub(_cron_validator_replace, text)
