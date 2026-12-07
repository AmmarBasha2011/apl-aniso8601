"""مولّد تلقائياً — مكتبة aniso8601 لـ APL.

مكتبة aniso8601 للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية aniso8601، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

ANISO8601_FUNCS = {
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير": "aniso8601.builders.BaseTimeBuilder",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_تاريخ": "aniso8601.builders.BaseTimeBuilder.build_date",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_تاريخ_ووقت": "aniso8601.builders.BaseTimeBuilder.build_datetime",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_تيميزون": "aniso8601.builders.BaseTimeBuilder.build_timezone",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_دوراتيون": "aniso8601.builders.BaseTimeBuilder.build_duration",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_ريبيتينج_ينتيرفال": "aniso8601.builders.BaseTimeBuilder.build_repeating_interval",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_وقت": "aniso8601.builders.BaseTimeBuilder.build_time",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_ينتيرفال": "aniso8601.builders.BaseTimeBuilder.build_interval",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_تاريخ": "aniso8601.builders.BaseTimeBuilder.range_check_date",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_تيميزون": "aniso8601.builders.BaseTimeBuilder.range_check_timezone",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_دوراتيون": "aniso8601.builders.BaseTimeBuilder.range_check_duration",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_ريبيتينج_ينتيرفال": "aniso8601.builders.BaseTimeBuilder.range_check_repeating_interval",
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_وقت": "aniso8601.builders.BaseTimeBuilder.range_check_time",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير": "aniso8601.builders.python.PythonTimeBuilder",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_تاريخ": "aniso8601.builders.python.PythonTimeBuilder.build_date",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_تاريخ_ووقت": "aniso8601.builders.python.PythonTimeBuilder.build_datetime",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_تيميزون": "aniso8601.builders.python.PythonTimeBuilder.build_timezone",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_دوراتيون": "aniso8601.builders.python.PythonTimeBuilder.build_duration",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_ريبيتينج_ينتيرفال": "aniso8601.builders.python.PythonTimeBuilder.build_repeating_interval",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_وقت": "aniso8601.builders.python.PythonTimeBuilder.build_time",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_ينتيرفال": "aniso8601.builders.python.PythonTimeBuilder.build_interval",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_مدى_تشيك_دوراتيون": "aniso8601.builders.python.PythonTimeBuilder.range_check_duration",
    "انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_مدى_تشيك_ينتيرفال": "aniso8601.builders.python.PythonTimeBuilder.range_check_interval",
    "انيسو_8601_بويلديرس_بيثون_سنة_مدى_تشيك": "aniso8601.builders.python.year_range_check",
    "انيسو_8601_بويلديرس_بيثون_كسري_كومبونينت": "aniso8601.builders.python.FractionalComponent",
    "انيسو_8601_بويلديرس_بيثون_كسري_مدى_تشيك": "aniso8601.builders.python.fractional_range_check",
    "انيسو_8601_بويلديرس_حد": "aniso8601.builders.Limit",
    "انيسو_8601_بويلديرس_صف_بويلدير": "aniso8601.builders.TupleBuilder",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_تاريخ": "aniso8601.builders.TupleBuilder.build_date",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_تاريخ_ووقت": "aniso8601.builders.TupleBuilder.build_datetime",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_تيميزون": "aniso8601.builders.TupleBuilder.build_timezone",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_دوراتيون": "aniso8601.builders.TupleBuilder.build_duration",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_ريبيتينج_ينتيرفال": "aniso8601.builders.TupleBuilder.build_repeating_interval",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_وقت": "aniso8601.builders.TupleBuilder.build_time",
    "انيسو_8601_بويلديرس_صف_بويلدير_بويلد_ينتيرفال": "aniso8601.builders.TupleBuilder.build_interval",
    "انيسو_8601_بويلديرس_كاست": "aniso8601.builders.cast",
    "انيسو_8601_بويلديرس_مدى_تشيك": "aniso8601.builders.range_check",
    "انيسو_8601_تاريخ_بارس_تاريخ": "aniso8601.date.parse_date",
    "انيسو_8601_تاريخ_جلب_تاريخ_ريسولوتيون": "aniso8601.date.get_date_resolution",
    "انيسو_8601_تيميزون_بارس_تيميزون": "aniso8601.timezone.parse_timezone",
    "انيسو_8601_دوراتيون_بارس_دوراتيون": "aniso8601.duration.parse_duration",
    "انيسو_8601_دوراتيون_جلب_دوراتيون_ريسولوتيون": "aniso8601.duration.get_duration_resolution",
    "انيسو_8601_ديسيمالفراكتيون_نورماليز": "aniso8601.decimalfraction.normalize",
    "انيسو_8601_ريسولوتيون_تاريخ_ريسولوتيون": "aniso8601.resolution.DateResolution",
    "انيسو_8601_ريسولوتيون_دوراتيون_ريسولوتيون": "aniso8601.resolution.DurationResolution",
    "انيسو_8601_ريسولوتيون_وقت_ريسولوتيون": "aniso8601.resolution.TimeResolution",
    "انيسو_8601_ريسولوتيون_ينتيرفال_ريسولوتيون": "aniso8601.resolution.IntervalResolution",
    "انيسو_8601_كومبات_هل_نص": "aniso8601.compat.is_string",
    "انيسو_8601_وتكوفسيت_UTC_وفسيت": "aniso8601.utcoffset.UTCOffset",
    "انيسو_8601_وتكوفسيت_UTC_وفسيت_تزنام": "aniso8601.utcoffset.UTCOffset.tzname",
    "انيسو_8601_وتكوفسيت_UTC_وفسيت_دست": "aniso8601.utcoffset.UTCOffset.dst",
    "انيسو_8601_وتكوفسيت_UTC_وفسيت_وتكوفسيت": "aniso8601.utcoffset.UTCOffset.utcoffset",
    "انيسو_8601_وقت_بارس_تاريخ_ووقت": "aniso8601.time.parse_datetime",
    "انيسو_8601_وقت_بارس_وقت": "aniso8601.time.parse_time",
    "انيسو_8601_وقت_جلب_تاريخ_ووقت_ريسولوتيون": "aniso8601.time.get_datetime_resolution",
    "انيسو_8601_وقت_جلب_وقت_ريسولوتيون": "aniso8601.time.get_time_resolution",
    "انيسو_8601_يكسيبتيونس_ISO_فورمات_خطأ": "aniso8601.exceptions.ISOFormatError",
    "انيسو_8601_يكسيبتيونس_أسبوع_اوت_من_باوندس_خطأ": "aniso8601.exceptions.WeekOutOfBoundsError",
    "انيسو_8601_يكسيبتيونس_ثوانٍ_اوت_من_باوندس_خطأ": "aniso8601.exceptions.SecondsOutOfBoundsError",
    "انيسو_8601_يكسيبتيونس_دقائق_اوت_من_باوندس_خطأ": "aniso8601.exceptions.MinutesOutOfBoundsError",
    "انيسو_8601_يكسيبتيونس_ساعات_اوت_من_باوندس_خطأ": "aniso8601.exceptions.HoursOutOfBoundsError",
    "انيسو_8601_يكسيبتيونس_سنة_اوت_من_باوندس_خطأ": "aniso8601.exceptions.YearOutOfBoundsError",
    "انيسو_8601_يكسيبتيونس_شهر_اوت_من_باوندس_خطأ": "aniso8601.exceptions.MonthOutOfBoundsError",
    "انيسو_8601_يكسيبتيونس_ليب_ثانية_خطأ": "aniso8601.exceptions.LeapSecondError",
    "انيسو_8601_يكسيبتيونس_مدى_تشيك_خطأ": "aniso8601.exceptions.RangeCheckError",
    "انيسو_8601_يكسيبتيونس_ميدنيغت_باوندس_خطأ": "aniso8601.exceptions.MidnightBoundsError",
    "انيسو_8601_يكسيبتيونس_يوم_اوت_من_باوندس_خطأ": "aniso8601.exceptions.DayOutOfBoundsError",
    "انيسو_8601_ينتيرفال_بارس_ريبيتينج_ينتيرفال": "aniso8601.interval.parse_repeating_interval",
    "انيسو_8601_ينتيرفال_بارس_ينتيرفال": "aniso8601.interval.parse_interval",
    "انيسو_8601_ينتيرفال_جلب_ريبيتينج_ينتيرفال_ريسولوتيون": "aniso8601.interval.get_repeating_interval_resolution",
    "انيسو_8601_ينتيرفال_جلب_ينتيرفال_ريسولوتيون": "aniso8601.interval.get_interval_resolution",
}

ANISO8601_CONSTS = {
    "انيسو_8601_بويلديرس_أساس_وقت_بويلدير_LEAP_ثوانٍ_سوبورتيد": "aniso8601.builders.BaseTimeBuilder.LEAP_SECONDS_SUPPORTED",
    "انيسو_8601_بويلديرس_بيثون_DAYS_PER_MONTH": "aniso8601.builders.python.DAYS_PER_MONTH",
    "انيسو_8601_بويلديرس_بيثون_DAYS_PER_WEEK": "aniso8601.builders.python.DAYS_PER_WEEK",
    "انيسو_8601_بويلديرس_بيثون_DAYS_PER_YEAR": "aniso8601.builders.python.DAYS_PER_YEAR",
    "انيسو_8601_بويلديرس_بيثون_HOURS_PER_DAY": "aniso8601.builders.python.HOURS_PER_DAY",
    "انيسو_8601_بويلديرس_بيثون_ثوانٍ_PER_DAY": "aniso8601.builders.python.SECONDS_PER_DAY",
    "انيسو_8601_بويلديرس_بيثون_ثوانٍ_PER_دقيقة": "aniso8601.builders.python.SECONDS_PER_MINUTE",
    "انيسو_8601_بويلديرس_بيثون_دقائق_PER_DAY": "aniso8601.builders.python.MINUTES_PER_DAY",
    "انيسو_8601_بويلديرس_بيثون_دقائق_PER_HOUR": "aniso8601.builders.python.MINUTES_PER_HOUR",
    "انيسو_8601_بويلديرس_بيثون_فرق_زمني_MAX_DAYS": "aniso8601.builders.python.TIMEDELTA_MAX_DAYS",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_DAY": "aniso8601.builders.python.MICROSECONDS_PER_DAY",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_HOUR": "aniso8601.builders.python.MICROSECONDS_PER_HOUR",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_MONTH": "aniso8601.builders.python.MICROSECONDS_PER_MONTH",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_WEEK": "aniso8601.builders.python.MICROSECONDS_PER_WEEK",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_YEAR": "aniso8601.builders.python.MICROSECONDS_PER_YEAR",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_ثانية": "aniso8601.builders.python.MICROSECONDS_PER_SECOND",
    "انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_دقيقة": "aniso8601.builders.python.MICROSECONDS_PER_MINUTE",
    "انيسو_8601_كومبات_PY2": "aniso8601.compat.PY2",
}

IMPORT_MODULES = ['aniso8601', 'aniso8601.builders', 'aniso8601.builders.python', 'aniso8601.compat', 'aniso8601.date', 'aniso8601.decimalfraction', 'aniso8601.duration', 'aniso8601.exceptions', 'aniso8601.interval', 'aniso8601.resolution', 'aniso8601.time', 'aniso8601.timezone', 'aniso8601.utcoffset']
IMPORT_CHECK = r"(?<![\w.])(?:aniso8601)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

ANISO8601_HELP = [
    "# aniso8601 - مكتبة aniso8601 للغة APL",
]

_ANISO8601_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _aniso8601_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in ANISO8601_CONSTS:
        return ANISO8601_CONSTS[word]
    if word in ANISO8601_FUNCS:
        return ANISO8601_FUNCS[word] + (open_paren or "")
    return match.group(0)


def ANISO8601_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _ANISO8601_TOKEN.sub(_aniso8601_replace, text)
