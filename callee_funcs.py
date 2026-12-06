"""مولّد تلقائياً — مكتبة callee لـ APL.

مكتبة callee للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية callee، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CALLEE_FUNCS = {
    "كالي_أرقام_راتيونال": "callee.numbers.Rational",
    "كالي_أرقام_رقم": "callee.numbers.Number",
    "كالي_أرقام_ريل": "callee.numbers.Real",
    "كالي_أرقام_عشري": "callee.numbers.Float",
    "كالي_أرقام_فراكتيون": "callee.numbers.Fraction",
    "كالي_أرقام_كومبليكس": "callee.numbers.Complex",
    "كالي_أرقام_لونج": "callee.numbers.Long",
    "كالي_أرقام_نوميريك_ماتشير": "callee.numbers.NumericMatcher",
    "كالي_أرقام_نوميريك_ماتشير_طابق": "callee.numbers.NumericMatcher.match",
    "كالي_أرقام_ينتيجرال": "callee.numbers.Integral",
    "كالي_أرقام_ينتيجير": "callee.numbers.Integer",
    "كالي_أساس_أساس_ماتشير": "callee.base.BaseMatcher",
    "كالي_أساس_أساس_ماتشير_طابق": "callee.base.BaseMatcher.match",
    "كالي_أساس_أساس_ماتشير_ميتاكلاس": "callee.base.BaseMatcherMetaclass",
    "كالي_أساس_اند": "callee.base.And",
    "كالي_أساس_اند_طابق": "callee.base.And.match",
    "كالي_أساس_ماتشير": "callee.base.Matcher",
    "كالي_أساس_نوت": "callee.base.Not",
    "كالي_أساس_نوت_طابق": "callee.base.Not.match",
    "كالي_أساس_هل": "callee.base.Is",
    "كالي_أساس_هل_طابق": "callee.base.Is.match",
    "كالي_أساس_هل_نوت": "callee.base.IsNot",
    "كالي_أساس_هل_نوت_طابق": "callee.base.IsNot.match",
    "كالي_أساس_ور": "callee.base.Or",
    "كالي_أساس_ور_طابق": "callee.base.Or.match",
    "كالي_أساس_يثير": "callee.base.Either",
    "كالي_أساس_يثير_طابق": "callee.base.Either.match",
    "كالي_أساس_يق": "callee.base.Eq",
    "كالي_أساس_يق_طابق": "callee.base.Eq.match",
    "كالي_أنواع_سوبكلاس_من": "callee.types.SubclassOf",
    "كالي_أنواع_سوبكلاس_من_طابق": "callee.types.SubclassOf.match",
    "كالي_أنواع_كلاس": "callee.types.Class",
    "كالي_أنواع_كلاس_طابق": "callee.types.Class.match",
    "كالي_أنواع_نوع": "callee.types.Type",
    "كالي_أنواع_نوع_طابق": "callee.types.Type.match",
    "كالي_أنواع_نوع_ماتشير": "callee.types.TypeMatcher",
    "كالي_أنواع_ينستانك_من": "callee.types.InstanceOf",
    "كالي_أنواع_ينستانك_من_طابق": "callee.types.InstanceOf.match",
    "كالي_اتريبوتيس_اتر": "callee.attributes.Attr",
    "كالي_اتريبوتيس_اترس": "callee.attributes.Attrs",
    "كالي_اتريبوتيس_اترس_طابق": "callee.attributes.Attrs.match",
    "كالي_اتريبوتيس_يملك_اتر": "callee.attributes.HasAttr",
    "كالي_اتريبوتيس_يملك_اترس": "callee.attributes.HasAttrs",
    "كالي_جينيرال_أي": "callee.general.Any",
    "كالي_جينيرال_أي_طابق": "callee.general.Any.match",
    "كالي_جينيرال_كابتور": "callee.general.Captor",
    "كالي_جينيرال_كابتور_طابق": "callee.general.Captor.match",
    "كالي_جينيرال_كابتور_يملك_قيمة": "callee.general.Captor.has_value",
    "كالي_جينيرال_ماتشينج": "callee.general.Matching",
    "كالي_جينيرال_ماتشينج_طابق": "callee.general.Matching.match",
    "كالي_سترينجس_جلوب": "callee.strings.Glob",
    "كالي_سترينجس_جلوب_طابق": "callee.strings.Glob.match",
    "كالي_سترينجس_ريجيكس": "callee.strings.Regex",
    "كالي_سترينجس_ريجيكس_طابق": "callee.strings.Regex.match",
    "كالي_سترينجس_ستارتس_ويث": "callee.strings.StartsWith",
    "كالي_سترينجس_ستارتس_ويث_طابق": "callee.strings.StartsWith.match",
    "كالي_سترينجس_نص": "callee.strings.String",
    "كالي_سترينجس_نص_نوع_ماتشير": "callee.strings.StringTypeMatcher",
    "كالي_سترينجس_نص_نوع_ماتشير_طابق": "callee.strings.StringTypeMatcher.match",
    "كالي_سترينجس_نهاية_ويث": "callee.strings.EndsWith",
    "كالي_سترينجس_نهاية_ويث_طابق": "callee.strings.EndsWith.match",
    "كالي_سترينجس_ونيكود": "callee.strings.Unicode",
    "كالي_فونكتيونس_جينيراتور_فونكتيون": "callee.functions.GeneratorFunction",
    "كالي_فونكتيونس_جينيراتور_فونكتيون_طابق": "callee.functions.GeneratorFunction.match",
    "كالي_فونكتيونس_فونكتيون": "callee.functions.Function",
    "كالي_فونكتيونس_فونكتيون_طابق": "callee.functions.Function.match",
    "كالي_فونكتيونس_فونكتيون_ماتشير": "callee.functions.FunctionMatcher",
    "كالي_فونكتيونس_كالابل": "callee.functions.Callable",
    "كالي_فونكتيونس_كالابل_طابق": "callee.functions.Callable.match",
    "كالي_فونكتيونس_كوراوتين_فونكتيون": "callee.functions.CoroutineFunction",
    "كالي_فونكتيونس_كوراوتين_فونكتيون_طابق": "callee.functions.CoroutineFunction.match",
    "كالي_كوليكتيونس_تسلسل": "callee.collections.Sequence",
    "كالي_كوليكتيونس_جينيراتور": "callee.collections.Generator",
    "كالي_كوليكتيونس_جينيراتور_طابق": "callee.collections.Generator.match",
    "كالي_كوليكتيونس_ضبط": "callee.collections.Set",
    "كالي_كوليكتيونس_قائمة": "callee.collections.List",
    "كالي_كوليكتيونس_قاموس": "callee.collections.Dict",
    "كالي_كوليكتيونس_كوليكتيون_ماتشير": "callee.collections.CollectionMatcher",
    "كالي_كوليكتيونس_كوليكتيون_ماتشير_طابق": "callee.collections.CollectionMatcher.match",
    "كالي_كوليكتيونس_مابينج": "callee.collections.Mapping",
    "كالي_كوليكتيونس_مابينج_ماتشير": "callee.collections.MappingMatcher",
    "كالي_كوليكتيونس_مابينج_ماتشير_طابق": "callee.collections.MappingMatcher.match",
    "كالي_كوليكتيونس_ورديريد_قاموس": "callee.collections.OrderedDict",
    "كالي_كوليكتيونس_ورديريد_قاموس_طابق": "callee.collections.OrderedDict.match",
    "كالي_كوليكتيونس_يتيرابل": "callee.collections.Iterable",
    "كالي_وبجيكتس_بايتات": "callee.objects.Bytes",
    "كالي_وبجيكتس_بايتات_طابق": "callee.objects.Bytes.match",
    "كالي_وبجيكتس_كوراوتين": "callee.objects.Coroutine",
    "كالي_وبجيكتس_كوراوتين_طابق": "callee.objects.Coroutine.match",
    "كالي_وبجيكتس_ملف_ليك": "callee.objects.FileLike",
    "كالي_وبجيكتس_ملف_ليك_طابق": "callee.objects.FileLike.match",
    "كالي_وبجيكتس_هل_ميثود": "callee.objects.is_method",
    "كالي_وبجيكتس_وبجيكت_ماتشير": "callee.objects.ObjectMatcher",
    "كالي_وبيراتورس_جريتير": "callee.operators.Greater",
    "كالي_وبيراتورس_جريتير_OP": "callee.operators.Greater.OP",
    "كالي_وبيراتورس_جريتير_ور_يكوال": "callee.operators.GreaterOrEqual",
    "كالي_وبيراتورس_جريتير_ور_يكوال_OP": "callee.operators.GreaterOrEqual.OP",
    "كالي_وبيراتورس_شورتير": "callee.operators.Shorter",
    "كالي_وبيراتورس_شورتير_OP": "callee.operators.Shorter.OP",
    "كالي_وبيراتورس_شورتير_ور_يكوال": "callee.operators.ShorterOrEqual",
    "كالي_وبيراتورس_شورتير_ور_يكوال_OP": "callee.operators.ShorterOrEqual.OP",
    "كالي_وبيراتورس_طول_ماتشير": "callee.operators.LengthMatcher",
    "كالي_وبيراتورس_طول_ماتشير_ترانسفورم": "callee.operators.LengthMatcher.TRANSFORM",
    "كالي_وبيراتورس_لونجير": "callee.operators.Longer",
    "كالي_وبيراتورس_لونجير_OP": "callee.operators.Longer.OP",
    "كالي_وبيراتورس_لونجير_ور_يكوال": "callee.operators.LongerOrEqual",
    "كالي_وبيراتورس_لونجير_ور_يكوال_OP": "callee.operators.LongerOrEqual.OP",
    "كالي_وبيراتورس_ليس": "callee.operators.Less",
    "كالي_وبيراتورس_ليس_OP": "callee.operators.Less.OP",
    "كالي_وبيراتورس_ليس_ور_يكوال": "callee.operators.LessOrEqual",
    "كالي_وبيراتورس_ليس_ور_يكوال_OP": "callee.operators.LessOrEqual.OP",
    "كالي_وبيراتورس_وبيراتور_ماتشير": "callee.operators.OperatorMatcher",
    "كالي_وبيراتورس_وبيراتور_ماتشير_طابق": "callee.operators.OperatorMatcher.match",
    "كالي_وبيراتورس_يحتوي": "callee.operators.Contains",
    "كالي_وبيراتورس_يحتوي_OP": "callee.operators.Contains.OP",
    "كالي_وبيراتورس_ين": "callee.operators.In",
    "كالي_وبيراتورس_ين_OP": "callee.operators.In.OP",
}

CALLEE_CONSTS = {
    "كالي_أرقام_IS_PY3": "callee.numbers.IS_PY3",
    "كالي_أساس_IS_PY3": "callee.base.IS_PY3",
    "كالي_جينيرال_IS_PY3": "callee.general.IS_PY3",
    "كالي_جينيرال_ماتشينج_MAX_DESC_طول": "callee.general.Matching.MAX_DESC_LENGTH",
    "كالي_سترينجس_IS_PY3": "callee.strings.IS_PY3",
    "كالي_سترينجس_جلوب_افتراضي_CASE": "callee.strings.Glob.DEFAULT_CASE",
}

IMPORT_MODULES = ['callee', 'callee.attributes', 'callee.base', 'callee.collections', 'callee.functions', 'callee.general', 'callee.numbers', 'callee.objects', 'callee.operators', 'callee.strings', 'callee.types']
IMPORT_CHECK = r"(?<![\w.])(?:callee)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CALLEE_HELP = [
    "# callee - مكتبة callee للغة APL",
]

_CALLEE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _callee_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CALLEE_CONSTS:
        return CALLEE_CONSTS[word]
    if word in CALLEE_FUNCS:
        return CALLEE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CALLEE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CALLEE_TOKEN.sub(_callee_replace, text)
