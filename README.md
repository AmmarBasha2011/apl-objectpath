# مكتبة objectpath للغة APL

مكتبة objectpath للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `objectpath`.

## التثبيت

```
عمار مكتبة تحميل objectpath
```

أو من داخل مشروعك:

```apl
استورد objectpath
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `objectpath`، فلازم تكون متسطبة:

```
pip install objectpath
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 57، الثوابت: 11).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `وبجيكتباث_شيل_مين` | `objectpath.shell.main` | دالة |
| `وبجيكتباث_كور_بارسير_ادفانك` | `objectpath.core.parser.advance` | دالة |
| `وبجيكتباث_كور_بارسير_بارس` | `objectpath.core.parser.parse` | دالة |
| `وبجيكتباث_كور_بارسير_بريفيكس` | `objectpath.core.parser.prefix` | دالة |
| `وبجيكتباث_كور_بارسير_توكينيز` | `objectpath.core.parser.tokenize` | دالة |
| `وبجيكتباث_كور_بارسير_توكينيز_بيثون` | `objectpath.core.parser.tokenize_python` | دالة |
| `وبجيكتباث_كور_بارسير_سيمبول` | `objectpath.core.parser.symbol` | دالة |
| `وبجيكتباث_كور_بارسير_سيمبول_أساس` | `objectpath.core.parser.symbol_base` | دالة |
| `وبجيكتباث_كور_بارسير_سيمبول_أساس_جلب_تري` | `objectpath.core.parser.symbol_base.getTree` | دالة |
| `وبجيكتباث_كور_بارسير_سيمبول_أساس_ليد` | `objectpath.core.parser.symbol_base.led` | دالة |
| `وبجيكتباث_كور_بارسير_سيمبول_أساس_نود` | `objectpath.core.parser.symbol_base.nud` | دالة |
| `وبجيكتباث_كور_بارسير_كونستانت` | `objectpath.core.parser.constant` | دالة |
| `وبجيكتباث_كور_بارسير_ميثود` | `objectpath.core.parser.method` | دالة |
| `وبجيكتباث_كور_بارسير_يكسبريسيون` | `objectpath.core.parser.expression` | دالة |
| `وبجيكتباث_كور_بارسير_ينفيكس` | `objectpath.core.parser.infix` | دالة |
| `وبجيكتباث_كور_بارسير_ينفيكس_ر` | `objectpath.core.parser.infix_r` | دالة |
| `وبجيكتباث_كور_بروجرامينج_خطأ` | `objectpath.core.ProgrammingError` | دالة |
| `وبجيكتباث_كور_يكسيكوتيون_خطأ` | `objectpath.core.ExecutionError` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_تري` | `objectpath.core.interpreter.Tree` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_تري_ريجيستير_فونكتيون` | `objectpath.core.interpreter.Tree.register_function` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_تري_ضبط_بيانات` | `objectpath.core.interpreter.Tree.setData` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_تري_ضبط_وبجيكت_جيتير` | `objectpath.core.interpreter.Tree.setObjectGetter` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_تري_كومبيل` | `objectpath.core.interpreter.Tree.compile` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_تري_يكسيكوت` | `objectpath.core.interpreter.Tree.execute` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_UTC_2_لوكال` | `objectpath.utils.timeutils.UTC2local` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_أضف_تيميس` | `objectpath.utils.timeutils.addTimes` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_اج` | `objectpath.utils.timeutils.age` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_تاريخ` | `objectpath.utils.timeutils.date` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_تاريخ_2_قائمة` | `objectpath.utils.timeutils.date2list` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_تاريخ_ووقت` | `objectpath.utils.timeutils.dateTime` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_راوند_9_10` | `objectpath.utils.timeutils.round9_10` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_سوب_تيميس` | `objectpath.utils.timeutils.subTimes` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_وقت` | `objectpath.utils.timeutils.time` | دالة |
| `وبجيكتباث_وتيلس_تيميوتيلس_وقت_2_قائمة` | `objectpath.utils.timeutils.time2list` | دالة |
| `وبجيكتباث_وتيلس_جسون_يكست_افتراضي` | `objectpath.utils.json_ext.default` | دالة |
| `وبجيكتباث_وتيلس_جسون_يكست_برينت_JSON` | `objectpath.utils.json_ext.printJSON` | دالة |
| `وبجيكتباث_وتيلس_جسون_يكست_بي_2_JSON` | `objectpath.utils.json_ext.py2JSON` | دالة |
| `وبجيكتباث_وتيلس_جسون_يكست_دومبس` | `objectpath.utils.json_ext.dumps` | دالة |
| `وبجيكتباث_وتيلس_جسون_يكست_لودس` | `objectpath.utils.json_ext.loads` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير` | `objectpath.utils.debugger.Debugger` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_بدء` | `objectpath.utils.debugger.Debugger.start` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_خطأ` | `objectpath.utils.debugger.Debugger.error` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_ديبوج` | `objectpath.utils.debugger.Debugger.debug` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_كريتيكال` | `objectpath.utils.debugger.Debugger.critical` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_كونسوليلوج` | `objectpath.utils.debugger.Debugger.consolelog` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_لينينو` | `objectpath.utils.debugger.Debugger.lineno` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_معلومات` | `objectpath.utils.debugger.Debugger.info` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_نهاية` | `objectpath.utils.debugger.Debugger.end` | دالة |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_وارنينج` | `objectpath.utils.debugger.Debugger.warning` | دالة |
| `وبجيكتباث_وتيلس_سطّح` | `objectpath.utils.flatten` | دالة |
| `وبجيكتباث_وتيلس_سكيب` | `objectpath.utils.skip` | دالة |
| `وبجيكتباث_وتيلس_صفّي_قاموس` | `objectpath.utils.filter_dict` | دالة |
| `وبجيكتباث_وتيلس_كولوريفي_بولد` | `objectpath.utils.colorify.bold` | دالة |
| `وبجيكتباث_وتيلس_كولوريفي_كولور` | `objectpath.utils.colorify.color` | دالة |
| `وبجيكتباث_وتيلس_كولوريفي_كونست` | `objectpath.utils.colorify.const` | دالة |
| `وبجيكتباث_وتيلس_كولوريفي_نص` | `objectpath.utils.colorify.string` | دالة |
| `وبجيكتباث_وتيلس_كولوريفي_وب` | `objectpath.utils.colorify.op` | دالة |
| `وبجيكتباث_كور_ينتيربريتير_يبسيلون` | `objectpath.core.interpreter.EPSILON` | ثابت |
| `وبجيكتباث_وتيلس_تيميوتيلس_HOURS_IN_DAY` | `objectpath.utils.timeutils.HOURS_IN_DAY` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_CUT_AFTER` | `objectpath.utils.debugger.Debugger.CUT_AFTER` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_DEBUG` | `objectpath.utils.debugger.Debugger.DEBUG` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_END` | `objectpath.utils.debugger.Debugger.END` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_ERROR` | `objectpath.utils.debugger.Debugger.ERROR` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_INFO` | `objectpath.utils.debugger.Debugger.INFO` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_START` | `objectpath.utils.debugger.Debugger.START` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_كريتيكال_2` | `objectpath.utils.debugger.Debugger.CRITICAL` | ثابت |
| `وبجيكتباث_وتيلس_ديبوجير_ديبوجير_وارنينج_2` | `objectpath.utils.debugger.Debugger.WARNING` | ثابت |
| `وبجيكتباث_يبسيلون` | `objectpath.EPSILON` | ثابت |
