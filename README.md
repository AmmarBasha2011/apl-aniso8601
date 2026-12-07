# مكتبة aniso8601 للغة APL

مكتبة aniso8601 للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `aniso8601`.

## التثبيت

```
عمار مكتبة تحميل aniso8601
```

أو من داخل مشروعك:

```apl
استورد aniso8601
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `aniso8601`، فلازم تكون متسطبة:

```
pip install aniso8601
```

## الكلمات اللي بتضيفها

**89 عنصراً عربياً** (الدوال: 71، الثوابت: 18).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير` | `aniso8601.builders.BaseTimeBuilder` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_تاريخ` | `aniso8601.builders.BaseTimeBuilder.build_date` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_تاريخ_ووقت` | `aniso8601.builders.BaseTimeBuilder.build_datetime` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_تيميزون` | `aniso8601.builders.BaseTimeBuilder.build_timezone` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_دوراتيون` | `aniso8601.builders.BaseTimeBuilder.build_duration` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_ريبيتينج_ينتيرفال` | `aniso8601.builders.BaseTimeBuilder.build_repeating_interval` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_وقت` | `aniso8601.builders.BaseTimeBuilder.build_time` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_بويلد_ينتيرفال` | `aniso8601.builders.BaseTimeBuilder.build_interval` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_تاريخ` | `aniso8601.builders.BaseTimeBuilder.range_check_date` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_تيميزون` | `aniso8601.builders.BaseTimeBuilder.range_check_timezone` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_دوراتيون` | `aniso8601.builders.BaseTimeBuilder.range_check_duration` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_ريبيتينج_ينتيرفال` | `aniso8601.builders.BaseTimeBuilder.range_check_repeating_interval` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_مدى_تشيك_وقت` | `aniso8601.builders.BaseTimeBuilder.range_check_time` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير` | `aniso8601.builders.python.PythonTimeBuilder` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_تاريخ` | `aniso8601.builders.python.PythonTimeBuilder.build_date` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_تاريخ_ووقت` | `aniso8601.builders.python.PythonTimeBuilder.build_datetime` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_تيميزون` | `aniso8601.builders.python.PythonTimeBuilder.build_timezone` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_دوراتيون` | `aniso8601.builders.python.PythonTimeBuilder.build_duration` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_ريبيتينج_ينتيرفال` | `aniso8601.builders.python.PythonTimeBuilder.build_repeating_interval` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_وقت` | `aniso8601.builders.python.PythonTimeBuilder.build_time` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_بويلد_ينتيرفال` | `aniso8601.builders.python.PythonTimeBuilder.build_interval` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_مدى_تشيك_دوراتيون` | `aniso8601.builders.python.PythonTimeBuilder.range_check_duration` | دالة |
| `انيسو_8601_بويلديرس_بيثون_بيثون_وقت_بويلدير_مدى_تشيك_ينتيرفال` | `aniso8601.builders.python.PythonTimeBuilder.range_check_interval` | دالة |
| `انيسو_8601_بويلديرس_بيثون_سنة_مدى_تشيك` | `aniso8601.builders.python.year_range_check` | دالة |
| `انيسو_8601_بويلديرس_بيثون_كسري_كومبونينت` | `aniso8601.builders.python.FractionalComponent` | دالة |
| `انيسو_8601_بويلديرس_بيثون_كسري_مدى_تشيك` | `aniso8601.builders.python.fractional_range_check` | دالة |
| `انيسو_8601_بويلديرس_حد` | `aniso8601.builders.Limit` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير` | `aniso8601.builders.TupleBuilder` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_تاريخ` | `aniso8601.builders.TupleBuilder.build_date` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_تاريخ_ووقت` | `aniso8601.builders.TupleBuilder.build_datetime` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_تيميزون` | `aniso8601.builders.TupleBuilder.build_timezone` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_دوراتيون` | `aniso8601.builders.TupleBuilder.build_duration` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_ريبيتينج_ينتيرفال` | `aniso8601.builders.TupleBuilder.build_repeating_interval` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_وقت` | `aniso8601.builders.TupleBuilder.build_time` | دالة |
| `انيسو_8601_بويلديرس_صف_بويلدير_بويلد_ينتيرفال` | `aniso8601.builders.TupleBuilder.build_interval` | دالة |
| `انيسو_8601_بويلديرس_كاست` | `aniso8601.builders.cast` | دالة |
| `انيسو_8601_بويلديرس_مدى_تشيك` | `aniso8601.builders.range_check` | دالة |
| `انيسو_8601_تاريخ_بارس_تاريخ` | `aniso8601.date.parse_date` | دالة |
| `انيسو_8601_تاريخ_جلب_تاريخ_ريسولوتيون` | `aniso8601.date.get_date_resolution` | دالة |
| `انيسو_8601_تيميزون_بارس_تيميزون` | `aniso8601.timezone.parse_timezone` | دالة |
| `انيسو_8601_دوراتيون_بارس_دوراتيون` | `aniso8601.duration.parse_duration` | دالة |
| `انيسو_8601_دوراتيون_جلب_دوراتيون_ريسولوتيون` | `aniso8601.duration.get_duration_resolution` | دالة |
| `انيسو_8601_ديسيمالفراكتيون_نورماليز` | `aniso8601.decimalfraction.normalize` | دالة |
| `انيسو_8601_ريسولوتيون_تاريخ_ريسولوتيون` | `aniso8601.resolution.DateResolution` | دالة |
| `انيسو_8601_ريسولوتيون_دوراتيون_ريسولوتيون` | `aniso8601.resolution.DurationResolution` | دالة |
| `انيسو_8601_ريسولوتيون_وقت_ريسولوتيون` | `aniso8601.resolution.TimeResolution` | دالة |
| `انيسو_8601_ريسولوتيون_ينتيرفال_ريسولوتيون` | `aniso8601.resolution.IntervalResolution` | دالة |
| `انيسو_8601_كومبات_هل_نص` | `aniso8601.compat.is_string` | دالة |
| `انيسو_8601_وتكوفسيت_UTC_وفسيت` | `aniso8601.utcoffset.UTCOffset` | دالة |
| `انيسو_8601_وتكوفسيت_UTC_وفسيت_تزنام` | `aniso8601.utcoffset.UTCOffset.tzname` | دالة |
| `انيسو_8601_وتكوفسيت_UTC_وفسيت_دست` | `aniso8601.utcoffset.UTCOffset.dst` | دالة |
| `انيسو_8601_وتكوفسيت_UTC_وفسيت_وتكوفسيت` | `aniso8601.utcoffset.UTCOffset.utcoffset` | دالة |
| `انيسو_8601_وقت_بارس_تاريخ_ووقت` | `aniso8601.time.parse_datetime` | دالة |
| `انيسو_8601_وقت_بارس_وقت` | `aniso8601.time.parse_time` | دالة |
| `انيسو_8601_وقت_جلب_تاريخ_ووقت_ريسولوتيون` | `aniso8601.time.get_datetime_resolution` | دالة |
| `انيسو_8601_وقت_جلب_وقت_ريسولوتيون` | `aniso8601.time.get_time_resolution` | دالة |
| `انيسو_8601_يكسيبتيونس_ISO_فورمات_خطأ` | `aniso8601.exceptions.ISOFormatError` | دالة |
| `انيسو_8601_يكسيبتيونس_أسبوع_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.WeekOutOfBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_ثوانٍ_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.SecondsOutOfBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_دقائق_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.MinutesOutOfBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_ساعات_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.HoursOutOfBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_سنة_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.YearOutOfBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_شهر_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.MonthOutOfBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_ليب_ثانية_خطأ` | `aniso8601.exceptions.LeapSecondError` | دالة |
| `انيسو_8601_يكسيبتيونس_مدى_تشيك_خطأ` | `aniso8601.exceptions.RangeCheckError` | دالة |
| `انيسو_8601_يكسيبتيونس_ميدنيغت_باوندس_خطأ` | `aniso8601.exceptions.MidnightBoundsError` | دالة |
| `انيسو_8601_يكسيبتيونس_يوم_اوت_من_باوندس_خطأ` | `aniso8601.exceptions.DayOutOfBoundsError` | دالة |
| `انيسو_8601_ينتيرفال_بارس_ريبيتينج_ينتيرفال` | `aniso8601.interval.parse_repeating_interval` | دالة |
| `انيسو_8601_ينتيرفال_بارس_ينتيرفال` | `aniso8601.interval.parse_interval` | دالة |
| `انيسو_8601_ينتيرفال_جلب_ريبيتينج_ينتيرفال_ريسولوتيون` | `aniso8601.interval.get_repeating_interval_resolution` | دالة |
| `انيسو_8601_ينتيرفال_جلب_ينتيرفال_ريسولوتيون` | `aniso8601.interval.get_interval_resolution` | دالة |
| `انيسو_8601_بويلديرس_أساس_وقت_بويلدير_LEAP_ثوانٍ_سوبورتيد` | `aniso8601.builders.BaseTimeBuilder.LEAP_SECONDS_SUPPORTED` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_DAYS_PER_MONTH` | `aniso8601.builders.python.DAYS_PER_MONTH` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_DAYS_PER_WEEK` | `aniso8601.builders.python.DAYS_PER_WEEK` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_DAYS_PER_YEAR` | `aniso8601.builders.python.DAYS_PER_YEAR` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_HOURS_PER_DAY` | `aniso8601.builders.python.HOURS_PER_DAY` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ثوانٍ_PER_DAY` | `aniso8601.builders.python.SECONDS_PER_DAY` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ثوانٍ_PER_دقيقة` | `aniso8601.builders.python.SECONDS_PER_MINUTE` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_دقائق_PER_DAY` | `aniso8601.builders.python.MINUTES_PER_DAY` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_دقائق_PER_HOUR` | `aniso8601.builders.python.MINUTES_PER_HOUR` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_فرق_زمني_MAX_DAYS` | `aniso8601.builders.python.TIMEDELTA_MAX_DAYS` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_DAY` | `aniso8601.builders.python.MICROSECONDS_PER_DAY` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_HOUR` | `aniso8601.builders.python.MICROSECONDS_PER_HOUR` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_MONTH` | `aniso8601.builders.python.MICROSECONDS_PER_MONTH` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_WEEK` | `aniso8601.builders.python.MICROSECONDS_PER_WEEK` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_YEAR` | `aniso8601.builders.python.MICROSECONDS_PER_YEAR` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_ثانية` | `aniso8601.builders.python.MICROSECONDS_PER_SECOND` | ثابت |
| `انيسو_8601_بويلديرس_بيثون_ميكروسيكوندس_PER_دقيقة` | `aniso8601.builders.python.MICROSECONDS_PER_MINUTE` | ثابت |
| `انيسو_8601_كومبات_PY2` | `aniso8601.compat.PY2` | ثابت |
