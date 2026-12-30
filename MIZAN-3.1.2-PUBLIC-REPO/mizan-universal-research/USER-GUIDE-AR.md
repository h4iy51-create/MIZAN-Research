# دليل استخدام MIZAN 3.1.2

## ما هي MIZAN؟

مهارة لتنظيم البحث والتحقق والاستدلال المنطقي واتخاذ القرار. لا تمنح النموذج إنترنتًا أو قواعد بيانات أو أدوات غير متاحة في المنصة.

## طريقة التثبيت

- **Gemini Apps:** افتح صفحة Skills في واجهة Gemini التي تدعمها، وارفع مجلد `mizan-universal-research` أو ZIP يحتوي `SKILL.md` في جذر مجلد المهارة. ارفع المراجع معه. تحقق من إتاحة الميزة في حسابك. لا تعتمد على تشغيل سكربت يتطلب الإنترنت داخل Gemini Apps.
- **Claude:** ارفع ZIP الخاص بالمهارة من واجهة Skills إذا كانت الميزة وتنفيذ الكود/الملفات متاحين. يجب أن يحتوي ZIP على مجلد المهارة كجذر. في Claude Code استخدم مسار `~/.claude/skills/mizan-universal-research/` أو مسار المشروع `.claude/skills/mizan-universal-research/`.
- **Codex:** ضع المجلد في `$HOME/.agents/skills/mizan-universal-research/` للمستخدم أو `.agents/skills/mizan-universal-research/` داخل المستودع.
- **ChatGPT:** دعم المهارات المنفصلة يختلف حسب سطح المنتج والحساب. عند عدم وجود مدير Skills، استخدم SKILL.md والمراجع المناسبة كتعليمات مشروع أو سياق يدوي؛ هذا ليس تثبيتًا أصليًا.

## الاستخدام

اطلب البحث أو التحقق مباشرة. تختار MIZAN عمق العمل D1–D4 بحسب التعقيد والمخاطر. في البحث العميق، حمّل البروتوكول التخصصي المناسب فقط بدل تحميل جميع الملفات.

## الملفات المهمة

- `SKILL.md`: التعليمات الأساسية.
- `adapters/`: تعليمات اختلاف المنصات.
- `protocols/`: منهجيات التخصص والعمليات.
- `templates/`: قوالب سجل الأدلة والتقرير والمصادر والتوقعات.
- `tests/fixtures/`: حالات اختبار صناعية، وليست أدلة واقعية.
- `scripts/validate_package.py`: فحص محلي لا يتصل بالإنترنت.
- `scripts/check_compatibility.py`: يفحص صفحات التوثيق الرسمية عند تشغيله صراحةً بخيار `--check`.

## التحقق والصيانة

من داخل مجلد المهارة:

```bash
python scripts/validate_package.py --archive /path/to/MIZAN-SKILL.zip
```

لفحص وثائق التوافق الرسمية يدويًا عبر الإنترنت:

```bash
python scripts/check_compatibility.py --check --report compatibility-report.json
```

السكربت يرصد حالة HTTP وتغير بصمة الصفحة، ولا يحدّث ادعاءات التوافق تلقائيًا. راجع كل تغيير يدويًا قبل تعديل `COMPATIBILITY.md`.

## التقييم

حمّل `MIZAN-EVALUATOR.zip` منفصلًا. لا ترفع `ANSWER-KEY.md` إلى النموذج الذي يجري اختباره. راجع `BENCHMARK-PROTOCOL.md` داخل المهارة وREADME المقيم.
