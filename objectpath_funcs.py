"""مولّد تلقائياً — مكتبة objectpath لـ APL.

مكتبة objectpath للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية objectpath، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OBJECTPATH_FUNCS = {
    "وبجيكتباث_شيل_مين": "objectpath.shell.main",
    "وبجيكتباث_كور_بارسير_ادفانك": "objectpath.core.parser.advance",
    "وبجيكتباث_كور_بارسير_بارس": "objectpath.core.parser.parse",
    "وبجيكتباث_كور_بارسير_بريفيكس": "objectpath.core.parser.prefix",
    "وبجيكتباث_كور_بارسير_توكينيز": "objectpath.core.parser.tokenize",
    "وبجيكتباث_كور_بارسير_توكينيز_بيثون": "objectpath.core.parser.tokenize_python",
    "وبجيكتباث_كور_بارسير_سيمبول": "objectpath.core.parser.symbol",
    "وبجيكتباث_كور_بارسير_سيمبول_أساس": "objectpath.core.parser.symbol_base",
    "وبجيكتباث_كور_بارسير_سيمبول_أساس_جلب_تري": "objectpath.core.parser.symbol_base.getTree",
    "وبجيكتباث_كور_بارسير_سيمبول_أساس_ليد": "objectpath.core.parser.symbol_base.led",
    "وبجيكتباث_كور_بارسير_سيمبول_أساس_نود": "objectpath.core.parser.symbol_base.nud",
    "وبجيكتباث_كور_بارسير_كونستانت": "objectpath.core.parser.constant",
    "وبجيكتباث_كور_بارسير_ميثود": "objectpath.core.parser.method",
    "وبجيكتباث_كور_بارسير_يكسبريسيون": "objectpath.core.parser.expression",
    "وبجيكتباث_كور_بارسير_ينفيكس": "objectpath.core.parser.infix",
    "وبجيكتباث_كور_بارسير_ينفيكس_ر": "objectpath.core.parser.infix_r",
    "وبجيكتباث_كور_بروجرامينج_خطأ": "objectpath.core.ProgrammingError",
    "وبجيكتباث_كور_يكسيكوتيون_خطأ": "objectpath.core.ExecutionError",
    "وبجيكتباث_كور_ينتيربريتير_تري": "objectpath.core.interpreter.Tree",
    "وبجيكتباث_كور_ينتيربريتير_تري_ريجيستير_فونكتيون": "objectpath.core.interpreter.Tree.register_function",
    "وبجيكتباث_كور_ينتيربريتير_تري_ضبط_بيانات": "objectpath.core.interpreter.Tree.setData",
    "وبجيكتباث_كور_ينتيربريتير_تري_ضبط_وبجيكت_جيتير": "objectpath.core.interpreter.Tree.setObjectGetter",
    "وبجيكتباث_كور_ينتيربريتير_تري_كومبيل": "objectpath.core.interpreter.Tree.compile",
    "وبجيكتباث_كور_ينتيربريتير_تري_يكسيكوت": "objectpath.core.interpreter.Tree.execute",
    "وبجيكتباث_وتيلس_تيميوتيلس_UTC_2_لوكال": "objectpath.utils.timeutils.UTC2local",
    "وبجيكتباث_وتيلس_تيميوتيلس_أضف_تيميس": "objectpath.utils.timeutils.addTimes",
    "وبجيكتباث_وتيلس_تيميوتيلس_اج": "objectpath.utils.timeutils.age",
    "وبجيكتباث_وتيلس_تيميوتيلس_تاريخ": "objectpath.utils.timeutils.date",
    "وبجيكتباث_وتيلس_تيميوتيلس_تاريخ_2_قائمة": "objectpath.utils.timeutils.date2list",
    "وبجيكتباث_وتيلس_تيميوتيلس_تاريخ_ووقت": "objectpath.utils.timeutils.dateTime",
    "وبجيكتباث_وتيلس_تيميوتيلس_راوند_9_10": "objectpath.utils.timeutils.round9_10",
    "وبجيكتباث_وتيلس_تيميوتيلس_سوب_تيميس": "objectpath.utils.timeutils.subTimes",
    "وبجيكتباث_وتيلس_تيميوتيلس_وقت": "objectpath.utils.timeutils.time",
    "وبجيكتباث_وتيلس_تيميوتيلس_وقت_2_قائمة": "objectpath.utils.timeutils.time2list",
    "وبجيكتباث_وتيلس_جسون_يكست_افتراضي": "objectpath.utils.json_ext.default",
    "وبجيكتباث_وتيلس_جسون_يكست_برينت_JSON": "objectpath.utils.json_ext.printJSON",
    "وبجيكتباث_وتيلس_جسون_يكست_بي_2_JSON": "objectpath.utils.json_ext.py2JSON",
    "وبجيكتباث_وتيلس_جسون_يكست_دومبس": "objectpath.utils.json_ext.dumps",
    "وبجيكتباث_وتيلس_جسون_يكست_لودس": "objectpath.utils.json_ext.loads",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير": "objectpath.utils.debugger.Debugger",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_بدء": "objectpath.utils.debugger.Debugger.start",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_خطأ": "objectpath.utils.debugger.Debugger.error",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_ديبوج": "objectpath.utils.debugger.Debugger.debug",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_كريتيكال": "objectpath.utils.debugger.Debugger.critical",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_كونسوليلوج": "objectpath.utils.debugger.Debugger.consolelog",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_لينينو": "objectpath.utils.debugger.Debugger.lineno",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_معلومات": "objectpath.utils.debugger.Debugger.info",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_نهاية": "objectpath.utils.debugger.Debugger.end",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_وارنينج": "objectpath.utils.debugger.Debugger.warning",
    "وبجيكتباث_وتيلس_سطّح": "objectpath.utils.flatten",
    "وبجيكتباث_وتيلس_سكيب": "objectpath.utils.skip",
    "وبجيكتباث_وتيلس_صفّي_قاموس": "objectpath.utils.filter_dict",
    "وبجيكتباث_وتيلس_كولوريفي_بولد": "objectpath.utils.colorify.bold",
    "وبجيكتباث_وتيلس_كولوريفي_كولور": "objectpath.utils.colorify.color",
    "وبجيكتباث_وتيلس_كولوريفي_كونست": "objectpath.utils.colorify.const",
    "وبجيكتباث_وتيلس_كولوريفي_نص": "objectpath.utils.colorify.string",
    "وبجيكتباث_وتيلس_كولوريفي_وب": "objectpath.utils.colorify.op",
}

OBJECTPATH_CONSTS = {
    "وبجيكتباث_كور_ينتيربريتير_يبسيلون": "objectpath.core.interpreter.EPSILON",
    "وبجيكتباث_وتيلس_تيميوتيلس_HOURS_IN_DAY": "objectpath.utils.timeutils.HOURS_IN_DAY",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_CUT_AFTER": "objectpath.utils.debugger.Debugger.CUT_AFTER",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_DEBUG": "objectpath.utils.debugger.Debugger.DEBUG",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_END": "objectpath.utils.debugger.Debugger.END",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_ERROR": "objectpath.utils.debugger.Debugger.ERROR",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_INFO": "objectpath.utils.debugger.Debugger.INFO",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_START": "objectpath.utils.debugger.Debugger.START",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_كريتيكال_2": "objectpath.utils.debugger.Debugger.CRITICAL",
    "وبجيكتباث_وتيلس_ديبوجير_ديبوجير_وارنينج_2": "objectpath.utils.debugger.Debugger.WARNING",
    "وبجيكتباث_يبسيلون": "objectpath.EPSILON",
}

IMPORT_MODULES = ['objectpath', 'objectpath.core', 'objectpath.core.interpreter', 'objectpath.core.parser', 'objectpath.shell', 'objectpath.utils', 'objectpath.utils.colorify', 'objectpath.utils.debugger', 'objectpath.utils.json_ext', 'objectpath.utils.timeutils']
IMPORT_CHECK = r"(?<![\w.])(?:objectpath)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OBJECTPATH_HELP = [
    "# objectpath - مكتبة objectpath للغة APL",
]

_OBJECTPATH_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _objectpath_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OBJECTPATH_CONSTS:
        return OBJECTPATH_CONSTS[word]
    if word in OBJECTPATH_FUNCS:
        return OBJECTPATH_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OBJECTPATH_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OBJECTPATH_TOKEN.sub(_objectpath_replace, text)
