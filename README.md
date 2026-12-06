# مكتبة callee للغة APL

مكتبة callee للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `callee`.

## التثبيت

```
عمار مكتبة تحميل callee
```

أو من داخل مشروعك:

```apl
استورد callee
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `callee`، فلازم تكون متسطبة:

```
pip install callee
```

## الكلمات اللي بتضيفها

**123 عنصراً عربياً** (الدوال: 117، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كالي_أرقام_راتيونال` | `callee.numbers.Rational` | دالة |
| `كالي_أرقام_رقم` | `callee.numbers.Number` | دالة |
| `كالي_أرقام_ريل` | `callee.numbers.Real` | دالة |
| `كالي_أرقام_عشري` | `callee.numbers.Float` | دالة |
| `كالي_أرقام_فراكتيون` | `callee.numbers.Fraction` | دالة |
| `كالي_أرقام_كومبليكس` | `callee.numbers.Complex` | دالة |
| `كالي_أرقام_لونج` | `callee.numbers.Long` | دالة |
| `كالي_أرقام_نوميريك_ماتشير` | `callee.numbers.NumericMatcher` | دالة |
| `كالي_أرقام_نوميريك_ماتشير_طابق` | `callee.numbers.NumericMatcher.match` | دالة |
| `كالي_أرقام_ينتيجرال` | `callee.numbers.Integral` | دالة |
| `كالي_أرقام_ينتيجير` | `callee.numbers.Integer` | دالة |
| `كالي_أساس_أساس_ماتشير` | `callee.base.BaseMatcher` | دالة |
| `كالي_أساس_أساس_ماتشير_طابق` | `callee.base.BaseMatcher.match` | دالة |
| `كالي_أساس_أساس_ماتشير_ميتاكلاس` | `callee.base.BaseMatcherMetaclass` | دالة |
| `كالي_أساس_اند` | `callee.base.And` | دالة |
| `كالي_أساس_اند_طابق` | `callee.base.And.match` | دالة |
| `كالي_أساس_ماتشير` | `callee.base.Matcher` | دالة |
| `كالي_أساس_نوت` | `callee.base.Not` | دالة |
| `كالي_أساس_نوت_طابق` | `callee.base.Not.match` | دالة |
| `كالي_أساس_هل` | `callee.base.Is` | دالة |
| `كالي_أساس_هل_طابق` | `callee.base.Is.match` | دالة |
| `كالي_أساس_هل_نوت` | `callee.base.IsNot` | دالة |
| `كالي_أساس_هل_نوت_طابق` | `callee.base.IsNot.match` | دالة |
| `كالي_أساس_ور` | `callee.base.Or` | دالة |
| `كالي_أساس_ور_طابق` | `callee.base.Or.match` | دالة |
| `كالي_أساس_يثير` | `callee.base.Either` | دالة |
| `كالي_أساس_يثير_طابق` | `callee.base.Either.match` | دالة |
| `كالي_أساس_يق` | `callee.base.Eq` | دالة |
| `كالي_أساس_يق_طابق` | `callee.base.Eq.match` | دالة |
| `كالي_أنواع_سوبكلاس_من` | `callee.types.SubclassOf` | دالة |
| `كالي_أنواع_سوبكلاس_من_طابق` | `callee.types.SubclassOf.match` | دالة |
| `كالي_أنواع_كلاس` | `callee.types.Class` | دالة |
| `كالي_أنواع_كلاس_طابق` | `callee.types.Class.match` | دالة |
| `كالي_أنواع_نوع` | `callee.types.Type` | دالة |
| `كالي_أنواع_نوع_طابق` | `callee.types.Type.match` | دالة |
| `كالي_أنواع_نوع_ماتشير` | `callee.types.TypeMatcher` | دالة |
| `كالي_أنواع_ينستانك_من` | `callee.types.InstanceOf` | دالة |
| `كالي_أنواع_ينستانك_من_طابق` | `callee.types.InstanceOf.match` | دالة |
| `كالي_اتريبوتيس_اتر` | `callee.attributes.Attr` | دالة |
| `كالي_اتريبوتيس_اترس` | `callee.attributes.Attrs` | دالة |
| `كالي_اتريبوتيس_اترس_طابق` | `callee.attributes.Attrs.match` | دالة |
| `كالي_اتريبوتيس_يملك_اتر` | `callee.attributes.HasAttr` | دالة |
| `كالي_اتريبوتيس_يملك_اترس` | `callee.attributes.HasAttrs` | دالة |
| `كالي_جينيرال_أي` | `callee.general.Any` | دالة |
| `كالي_جينيرال_أي_طابق` | `callee.general.Any.match` | دالة |
| `كالي_جينيرال_كابتور` | `callee.general.Captor` | دالة |
| `كالي_جينيرال_كابتور_طابق` | `callee.general.Captor.match` | دالة |
| `كالي_جينيرال_كابتور_يملك_قيمة` | `callee.general.Captor.has_value` | دالة |
| `كالي_جينيرال_ماتشينج` | `callee.general.Matching` | دالة |
| `كالي_جينيرال_ماتشينج_طابق` | `callee.general.Matching.match` | دالة |
| `كالي_سترينجس_جلوب` | `callee.strings.Glob` | دالة |
| `كالي_سترينجس_جلوب_طابق` | `callee.strings.Glob.match` | دالة |
| `كالي_سترينجس_ريجيكس` | `callee.strings.Regex` | دالة |
| `كالي_سترينجس_ريجيكس_طابق` | `callee.strings.Regex.match` | دالة |
| `كالي_سترينجس_ستارتس_ويث` | `callee.strings.StartsWith` | دالة |
| `كالي_سترينجس_ستارتس_ويث_طابق` | `callee.strings.StartsWith.match` | دالة |
| `كالي_سترينجس_نص` | `callee.strings.String` | دالة |
| `كالي_سترينجس_نص_نوع_ماتشير` | `callee.strings.StringTypeMatcher` | دالة |
| `كالي_سترينجس_نص_نوع_ماتشير_طابق` | `callee.strings.StringTypeMatcher.match` | دالة |
| `كالي_سترينجس_نهاية_ويث` | `callee.strings.EndsWith` | دالة |
| `كالي_سترينجس_نهاية_ويث_طابق` | `callee.strings.EndsWith.match` | دالة |
| `كالي_سترينجس_ونيكود` | `callee.strings.Unicode` | دالة |
| `كالي_فونكتيونس_جينيراتور_فونكتيون` | `callee.functions.GeneratorFunction` | دالة |
| `كالي_فونكتيونس_جينيراتور_فونكتيون_طابق` | `callee.functions.GeneratorFunction.match` | دالة |
| `كالي_فونكتيونس_فونكتيون` | `callee.functions.Function` | دالة |
| `كالي_فونكتيونس_فونكتيون_طابق` | `callee.functions.Function.match` | دالة |
| `كالي_فونكتيونس_فونكتيون_ماتشير` | `callee.functions.FunctionMatcher` | دالة |
| `كالي_فونكتيونس_كالابل` | `callee.functions.Callable` | دالة |
| `كالي_فونكتيونس_كالابل_طابق` | `callee.functions.Callable.match` | دالة |
| `كالي_فونكتيونس_كوراوتين_فونكتيون` | `callee.functions.CoroutineFunction` | دالة |
| `كالي_فونكتيونس_كوراوتين_فونكتيون_طابق` | `callee.functions.CoroutineFunction.match` | دالة |
| `كالي_كوليكتيونس_تسلسل` | `callee.collections.Sequence` | دالة |
| `كالي_كوليكتيونس_جينيراتور` | `callee.collections.Generator` | دالة |
| `كالي_كوليكتيونس_جينيراتور_طابق` | `callee.collections.Generator.match` | دالة |
| `كالي_كوليكتيونس_ضبط` | `callee.collections.Set` | دالة |
| `كالي_كوليكتيونس_قائمة` | `callee.collections.List` | دالة |
| `كالي_كوليكتيونس_قاموس` | `callee.collections.Dict` | دالة |
| `كالي_كوليكتيونس_كوليكتيون_ماتشير` | `callee.collections.CollectionMatcher` | دالة |
| `كالي_كوليكتيونس_كوليكتيون_ماتشير_طابق` | `callee.collections.CollectionMatcher.match` | دالة |
| `كالي_كوليكتيونس_مابينج` | `callee.collections.Mapping` | دالة |
| `كالي_كوليكتيونس_مابينج_ماتشير` | `callee.collections.MappingMatcher` | دالة |
| `كالي_كوليكتيونس_مابينج_ماتشير_طابق` | `callee.collections.MappingMatcher.match` | دالة |
| `كالي_كوليكتيونس_ورديريد_قاموس` | `callee.collections.OrderedDict` | دالة |
| `كالي_كوليكتيونس_ورديريد_قاموس_طابق` | `callee.collections.OrderedDict.match` | دالة |
| `كالي_كوليكتيونس_يتيرابل` | `callee.collections.Iterable` | دالة |
| `كالي_وبجيكتس_بايتات` | `callee.objects.Bytes` | دالة |
| `كالي_وبجيكتس_بايتات_طابق` | `callee.objects.Bytes.match` | دالة |
| `كالي_وبجيكتس_كوراوتين` | `callee.objects.Coroutine` | دالة |
| `كالي_وبجيكتس_كوراوتين_طابق` | `callee.objects.Coroutine.match` | دالة |
| `كالي_وبجيكتس_ملف_ليك` | `callee.objects.FileLike` | دالة |
| `كالي_وبجيكتس_ملف_ليك_طابق` | `callee.objects.FileLike.match` | دالة |
| `كالي_وبجيكتس_هل_ميثود` | `callee.objects.is_method` | دالة |
| `كالي_وبجيكتس_وبجيكت_ماتشير` | `callee.objects.ObjectMatcher` | دالة |
| `كالي_وبيراتورس_جريتير` | `callee.operators.Greater` | دالة |
| `كالي_وبيراتورس_جريتير_OP` | `callee.operators.Greater.OP` | دالة |
| `كالي_وبيراتورس_جريتير_ور_يكوال` | `callee.operators.GreaterOrEqual` | دالة |
| `كالي_وبيراتورس_جريتير_ور_يكوال_OP` | `callee.operators.GreaterOrEqual.OP` | دالة |
| `كالي_وبيراتورس_شورتير` | `callee.operators.Shorter` | دالة |
| `كالي_وبيراتورس_شورتير_OP` | `callee.operators.Shorter.OP` | دالة |
| `كالي_وبيراتورس_شورتير_ور_يكوال` | `callee.operators.ShorterOrEqual` | دالة |
| `كالي_وبيراتورس_شورتير_ور_يكوال_OP` | `callee.operators.ShorterOrEqual.OP` | دالة |
| `كالي_وبيراتورس_طول_ماتشير` | `callee.operators.LengthMatcher` | دالة |
| `كالي_وبيراتورس_طول_ماتشير_ترانسفورم` | `callee.operators.LengthMatcher.TRANSFORM` | دالة |
| `كالي_وبيراتورس_لونجير` | `callee.operators.Longer` | دالة |
| `كالي_وبيراتورس_لونجير_OP` | `callee.operators.Longer.OP` | دالة |
| `كالي_وبيراتورس_لونجير_ور_يكوال` | `callee.operators.LongerOrEqual` | دالة |
| `كالي_وبيراتورس_لونجير_ور_يكوال_OP` | `callee.operators.LongerOrEqual.OP` | دالة |
| `كالي_وبيراتورس_ليس` | `callee.operators.Less` | دالة |
| `كالي_وبيراتورس_ليس_OP` | `callee.operators.Less.OP` | دالة |
| `كالي_وبيراتورس_ليس_ور_يكوال` | `callee.operators.LessOrEqual` | دالة |
| `كالي_وبيراتورس_ليس_ور_يكوال_OP` | `callee.operators.LessOrEqual.OP` | دالة |
| `كالي_وبيراتورس_وبيراتور_ماتشير` | `callee.operators.OperatorMatcher` | دالة |
| `كالي_وبيراتورس_وبيراتور_ماتشير_طابق` | `callee.operators.OperatorMatcher.match` | دالة |
| `كالي_وبيراتورس_يحتوي` | `callee.operators.Contains` | دالة |
| `كالي_وبيراتورس_يحتوي_OP` | `callee.operators.Contains.OP` | دالة |
| `كالي_وبيراتورس_ين` | `callee.operators.In` | دالة |
| `كالي_وبيراتورس_ين_OP` | `callee.operators.In.OP` | دالة |
| `كالي_أرقام_IS_PY3` | `callee.numbers.IS_PY3` | ثابت |
| `كالي_أساس_IS_PY3` | `callee.base.IS_PY3` | ثابت |
| `كالي_جينيرال_IS_PY3` | `callee.general.IS_PY3` | ثابت |
| `كالي_جينيرال_ماتشينج_MAX_DESC_طول` | `callee.general.Matching.MAX_DESC_LENGTH` | ثابت |
| `كالي_سترينجس_IS_PY3` | `callee.strings.IS_PY3` | ثابت |
| `كالي_سترينجس_جلوب_افتراضي_CASE` | `callee.strings.Glob.DEFAULT_CASE` | ثابت |
