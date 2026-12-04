# مكتبة cron_validator للغة APL

مكتبة cron_validator للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cron_validator`.

## التثبيت

```
عمار مكتبة تحميل cron_validator
```

أو من داخل مشروعك:

```apl
استورد cron_validator
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cron_validator`، فلازم تكون متسطبة:

```
pip install cron-validator
```

## الكلمات اللي بتضيفها

**31 عنصراً عربياً** (الدوال: 31، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كرون_فاليداتور_ريجيكسيس_طابق_آخر_يليمينت` | `cron_validator.regexes.MatchLastElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_آخر_يليمينت_طابق` | `cron_validator.regexes.MatchLastElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_أسبوع_يوم_يليمينت` | `cron_validator.regexes.MatchWeekDayElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_أسبوع_يوم_يليمينت_طابق` | `cron_validator.regexes.MatchWeekDayElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_أسبوع_يوم_يليمينت_كالكولات_كلوسيست_ويكدي` | `cron_validator.regexes.MatchWeekDayElement.calculate_closest_weekday` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_سبيسيفيك_يليمينت` | `cron_validator.regexes.MatchSpecificElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_سبيسيفيك_يليمينت_طابق` | `cron_validator.regexes.MatchSpecificElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_ستيب_يليمينت` | `cron_validator.regexes.MatchStepElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_ستيب_يليمينت_طابق` | `cron_validator.regexes.MatchStepElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_قائمة_يليمينت` | `cron_validator.regexes.MatchListElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_قائمة_يليمينت_طابق` | `cron_validator.regexes.MatchListElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_كل_يليمينت` | `cron_validator.regexes.MatchAllElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_كل_يليمينت_طابق` | `cron_validator.regexes.MatchAllElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_مدى_يليمينت` | `cron_validator.regexes.MatchRangeElement` | دالة |
| `كرون_فاليداتور_ريجيكسيس_طابق_مدى_يليمينت_طابق` | `cron_validator.regexes.MatchRangeElement.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_فيرسيون` | `cron_validator.regexes.Version` | دالة |
| `كرون_فاليداتور_ريجيكسيس_يليمينت` | `cron_validator.regexes.Element` | دالة |
| `كرون_فاليداتور_ريجيكسيس_يليمينت_جزء` | `cron_validator.regexes.ElementPart` | دالة |
| `كرون_فاليداتور_ريجيكسيس_يليمينت_طابق` | `cron_validator.regexes.Element.match` | دالة |
| `كرون_فاليداتور_ريجيكسيس_يليمينت_كيند` | `cron_validator.regexes.ElementKind` | دالة |
| `كرون_فاليداتور_ستشيدولير_كرون_ستشيدولير` | `cron_validator.scheduler.CronScheduler` | دالة |
| `كرون_فاليداتور_ستشيدولير_كرون_ستشيدولير_وقت_فور_يكسيكوتيون` | `cron_validator.scheduler.CronScheduler.time_for_execution` | دالة |
| `كرون_فاليداتور_فاليداتور_كرون_فاليداتور` | `cron_validator.validator.CronValidator` | دالة |
| `كرون_فاليداتور_فاليداتور_كرون_فاليداتور_بارس` | `cron_validator.validator.CronValidator.parse` | دالة |
| `كرون_فاليداتور_فاليداتور_كرون_فاليداتور_جلب_يكسيكوتيون_وقت` | `cron_validator.validator.CronValidator.get_execution_time` | دالة |
| `كرون_فاليداتور_فاليداتور_كرون_فاليداتور_طابق_تاريخ_ووقت` | `cron_validator.validator.CronValidator.match_datetime` | دالة |
| `كرون_فاليداتور_فاليداتور_كرون_فاليداتور_طابق_تيميستامب` | `cron_validator.validator.CronValidator.match_timestamp` | دالة |
| `كرون_فاليداتور_وتيل_تس_إلى_تاريخ_ووقت` | `cron_validator.util.ts_to_datetime` | دالة |
| `كرون_فاليداتور_وتيل_جلب_تز` | `cron_validator.util.get_tz` | دالة |
| `كرون_فاليداتور_وتيل_ريبلاك_ناميس` | `cron_validator.util.replace_names` | دالة |
| `كرون_فاليداتور_وتيل_نص_إلى_تاريخ_ووقت` | `cron_validator.util.str_to_datetime` | دالة |
