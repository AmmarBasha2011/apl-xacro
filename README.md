Last updated: 2026-12-05

# مكتبة xacro للغة APL

مكتبة xacro للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `xacro`.

## التثبيت

```
عمار مكتبة تحميل xacro
```

أو من داخل مشروعك:

```apl
استورد xacro
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `xacro`، فلازم تكون متسطبة:

```
pip install xacro
```

## الكلمات اللي بتضيفها

**68 عنصراً عربياً** (الدوال: 67، الثوابت: 1).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كساكرو_إنشاء_جلوبال_سيمبولس` | `xacro.create_global_symbols` | دالة |
| `كساكرو_ابس_فيلينام_سبيك` | `xacro.abs_filename_spec` | دالة |
| `كساكرو_احذف_بريفياوس_كومينتس` | `xacro.remove_previous_comments` | دالة |
| `كساكرو_اسم_سباك` | `xacro.NameSpace` | دالة |
| `كساكرو_افتح_اوتبوت` | `xacro.open_output` | دالة |
| `كساكرو_بارس` | `xacro.parse` | دالة |
| `كساكرو_بارس_ماكرو_ارج` | `xacro.parse_macro_arg` | دالة |
| `كساكرو_بروسيس` | `xacro.process` | دالة |
| `كساكرو_بروسيس_تضمين` | `xacro.process_include` | دالة |
| `كساكرو_بروسيس_دوك` | `xacro.process_doc` | دالة |
| `كساكرو_بروسيس_ملف` | `xacro.process_file` | دالة |
| `كساكرو_برينت_لوكاتيون` | `xacro.print_location` | دالة |
| `كساكرو_تابل` | `xacro.Table` | دالة |
| `كساكرو_تابل_توب` | `xacro.Table.top` | دالة |
| `كساكرو_تشيك_اترس` | `xacro.check_attrs` | دالة |
| `كساكرو_توكينيز` | `xacro.tokenize` | دالة |
| `كساكرو_جراب_بروبيرتي` | `xacro.grab_property` | دالة |
| `كساكرو_جراب_ماكرو` | `xacro.grab_macro` | دالة |
| `كساكرو_جلب_بولين_قيمة` | `xacro.get_boolean_value` | دالة |
| `كساكرو_جلب_تضمين_فيليس` | `xacro.get_include_files` | دالة |
| `كساكرو_حمّل_يامل` | `xacro.load_yaml` | دالة |
| `كساكرو_ريسولف_ماكرو` | `xacro.resolve_macro` | دالة |
| `كساكرو_ساف_يفال` | `xacro.safe_eval` | دالة |
| `كساكرو_سوبستيتوتيون_ارجس_ارج_استثناء` | `xacro.substitution_args.ArgException` | دالة |
| `كساكرو_سوبستيتوتيون_ارجس_ريسولف_ارجس` | `xacro.substitution_args.resolve_args` | دالة |
| `كساكرو_سوبستيتوتيون_ارجس_سوبستيتوتيون_استثناء` | `xacro.substitution_args.SubstitutionException` | دالة |
| `كساكرو_سوبستيتوتيون_ارجس_كونفيرت_قيمة` | `xacro.substitution_args.convert_value` | دالة |
| `كساكرو_كساكرو_استثناء` | `xacro.XacroException` | دالة |
| `كساكرو_كسملوتيلس_أول_تشيلد_يليمينت` | `xacro.xmlutils.first_child_element` | دالة |
| `كساكرو_كسملوتيلس_اتريبوت` | `xacro.xmlutils.attribute` | دالة |
| `كساكرو_كسملوتيلس_التالي_سيبلينج_يليمينت` | `xacro.xmlutils.next_sibling_element` | دالة |
| `كساكرو_كسملوتيلس_ثابت_وريتيكسمل` | `xacro.xmlutils.fixed_writexml` | دالة |
| `كساكرو_كسملوتيلس_ريبلاك_نود` | `xacro.xmlutils.replace_node` | دالة |
| `كساكرو_كسملوتيلس_ريقد_اترس` | `xacro.xmlutils.reqd_attrs` | دالة |
| `كساكرو_كسملوتيلس_وبت_اترس` | `xacro.xmlutils.opt_attrs` | دالة |
| `كساكرو_كلي_بروسيس_ارجس` | `xacro.cli.process_args` | دالة |
| `كساكرو_كلي_حمّل_مابينجس` | `xacro.cli.load_mappings` | دالة |
| `كساكرو_كلي_كولوريد_خيار_بارسير` | `xacro.cli.ColoredOptionParser` | دالة |
| `كساكرو_كلي_كولوريد_خيار_بارسير_خطأ` | `xacro.cli.ColoredOptionParser.error` | دالة |
| `كساكرو_كلي_وراب_ويث_نيولينيس` | `xacro.cli.wrap_with_newlines` | دالة |
| `كساكرو_كلي_يندينتيد_هيلب_فورماتير_ويث_NL` | `xacro.cli.IndentedHelpFormatterWithNL` | دالة |
| `كساكرو_كلي_يندينتيد_هيلب_فورماتير_ويث_NL_فورمات_خيار` | `xacro.cli.IndentedHelpFormatterWithNL.format_option` | دالة |
| `كساكرو_كولور_خطأ` | `xacro.color.error` | دالة |
| `كساكرو_كولور_كولوريز` | `xacro.color.colorize` | دالة |
| `كساكرو_كولور_ميساج` | `xacro.color.message` | دالة |
| `كساكرو_كولور_هل_تي` | `xacro.color.is_tty` | دالة |
| `كساكرو_كولور_وارنينج` | `xacro.color.warning` | دالة |
| `كساكرو_كونستروكت_ونيتس` | `xacro.ConstructUnits` | دالة |
| `كساكرو_كونستروكت_ونيتس_كونستروكتور` | `xacro.ConstructUnits.constructor` | دالة |
| `كساكرو_كويك_ليكسير` | `xacro.QuickLexer` | دالة |
| `كساكرو_كويك_ليكسير_اطّلع` | `xacro.QuickLexer.peek` | دالة |
| `كساكرو_كويك_ليكسير_التالي` | `xacro.QuickLexer.next` | دالة |
| `كساكرو_كويك_ليكسير_ليكس` | `xacro.QuickLexer.lex` | دالة |
| `كساكرو_ماكرو` | `xacro.Macro` | دالة |
| `كساكرو_مين` | `xacro.main` | دالة |
| `كساكرو_هاندل_ديناميك_ماكرو_استدعاء` | `xacro.handle_dynamic_macro_call` | دالة |
| `كساكرو_هاندل_ماكرو_استدعاء` | `xacro.handle_macro_call` | دالة |
| `كساكرو_هل_فاليد_اسم` | `xacro.is_valid_name` | دالة |
| `كساكرو_يامل_قائمة_غلاف` | `xacro.YamlListWrapper` | دالة |
| `كساكرو_يامل_قائمة_غلاف_وراب` | `xacro.YamlListWrapper.wrap` | دالة |
| `كساكرو_يامل_قاموس_غلاف` | `xacro.YamlDictWrapper` | دالة |
| `كساكرو_يفال_افتراضي_ارج` | `xacro.eval_default_arg` | دالة |
| `كساكرو_يفال_كل` | `xacro.eval_all` | دالة |
| `كساكرو_يفال_نص` | `xacro.eval_text` | دالة |
| `كساكرو_يفال_يكستينسيون` | `xacro.eval_extension` | دالة |
| `كساكرو_يمبورت_كسمل_ناميسباسيس` | `xacro.import_xml_namespaces` | دالة |
| `كساكرو_ينيت_ستاكس` | `xacro.init_stacks` | دالة |
| `كساكرو_كلي_REMAP` | `xacro.cli.REMAP` | ثابت |
