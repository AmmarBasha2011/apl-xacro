"""مولّد تلقائياً — مكتبة xacro لـ APL.

مكتبة xacro للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية xacro، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

XACRO_FUNCS = {
    "كساكرو_إنشاء_جلوبال_سيمبولس": "xacro.create_global_symbols",
    "كساكرو_ابس_فيلينام_سبيك": "xacro.abs_filename_spec",
    "كساكرو_احذف_بريفياوس_كومينتس": "xacro.remove_previous_comments",
    "كساكرو_اسم_سباك": "xacro.NameSpace",
    "كساكرو_افتح_اوتبوت": "xacro.open_output",
    "كساكرو_بارس": "xacro.parse",
    "كساكرو_بارس_ماكرو_ارج": "xacro.parse_macro_arg",
    "كساكرو_بروسيس": "xacro.process",
    "كساكرو_بروسيس_تضمين": "xacro.process_include",
    "كساكرو_بروسيس_دوك": "xacro.process_doc",
    "كساكرو_بروسيس_ملف": "xacro.process_file",
    "كساكرو_برينت_لوكاتيون": "xacro.print_location",
    "كساكرو_تابل": "xacro.Table",
    "كساكرو_تابل_توب": "xacro.Table.top",
    "كساكرو_تشيك_اترس": "xacro.check_attrs",
    "كساكرو_توكينيز": "xacro.tokenize",
    "كساكرو_جراب_بروبيرتي": "xacro.grab_property",
    "كساكرو_جراب_ماكرو": "xacro.grab_macro",
    "كساكرو_جلب_بولين_قيمة": "xacro.get_boolean_value",
    "كساكرو_جلب_تضمين_فيليس": "xacro.get_include_files",
    "كساكرو_حمّل_يامل": "xacro.load_yaml",
    "كساكرو_ريسولف_ماكرو": "xacro.resolve_macro",
    "كساكرو_ساف_يفال": "xacro.safe_eval",
    "كساكرو_سوبستيتوتيون_ارجس_ارج_استثناء": "xacro.substitution_args.ArgException",
    "كساكرو_سوبستيتوتيون_ارجس_ريسولف_ارجس": "xacro.substitution_args.resolve_args",
    "كساكرو_سوبستيتوتيون_ارجس_سوبستيتوتيون_استثناء": "xacro.substitution_args.SubstitutionException",
    "كساكرو_سوبستيتوتيون_ارجس_كونفيرت_قيمة": "xacro.substitution_args.convert_value",
    "كساكرو_كساكرو_استثناء": "xacro.XacroException",
    "كساكرو_كسملوتيلس_أول_تشيلد_يليمينت": "xacro.xmlutils.first_child_element",
    "كساكرو_كسملوتيلس_اتريبوت": "xacro.xmlutils.attribute",
    "كساكرو_كسملوتيلس_التالي_سيبلينج_يليمينت": "xacro.xmlutils.next_sibling_element",
    "كساكرو_كسملوتيلس_ثابت_وريتيكسمل": "xacro.xmlutils.fixed_writexml",
    "كساكرو_كسملوتيلس_ريبلاك_نود": "xacro.xmlutils.replace_node",
    "كساكرو_كسملوتيلس_ريقد_اترس": "xacro.xmlutils.reqd_attrs",
    "كساكرو_كسملوتيلس_وبت_اترس": "xacro.xmlutils.opt_attrs",
    "كساكرو_كلي_بروسيس_ارجس": "xacro.cli.process_args",
    "كساكرو_كلي_حمّل_مابينجس": "xacro.cli.load_mappings",
    "كساكرو_كلي_كولوريد_خيار_بارسير": "xacro.cli.ColoredOptionParser",
    "كساكرو_كلي_كولوريد_خيار_بارسير_خطأ": "xacro.cli.ColoredOptionParser.error",
    "كساكرو_كلي_وراب_ويث_نيولينيس": "xacro.cli.wrap_with_newlines",
    "كساكرو_كلي_يندينتيد_هيلب_فورماتير_ويث_NL": "xacro.cli.IndentedHelpFormatterWithNL",
    "كساكرو_كلي_يندينتيد_هيلب_فورماتير_ويث_NL_فورمات_خيار": "xacro.cli.IndentedHelpFormatterWithNL.format_option",
    "كساكرو_كولور_خطأ": "xacro.color.error",
    "كساكرو_كولور_كولوريز": "xacro.color.colorize",
    "كساكرو_كولور_ميساج": "xacro.color.message",
    "كساكرو_كولور_هل_تي": "xacro.color.is_tty",
    "كساكرو_كولور_وارنينج": "xacro.color.warning",
    "كساكرو_كونستروكت_ونيتس": "xacro.ConstructUnits",
    "كساكرو_كونستروكت_ونيتس_كونستروكتور": "xacro.ConstructUnits.constructor",
    "كساكرو_كويك_ليكسير": "xacro.QuickLexer",
    "كساكرو_كويك_ليكسير_اطّلع": "xacro.QuickLexer.peek",
    "كساكرو_كويك_ليكسير_التالي": "xacro.QuickLexer.next",
    "كساكرو_كويك_ليكسير_ليكس": "xacro.QuickLexer.lex",
    "كساكرو_ماكرو": "xacro.Macro",
    "كساكرو_مين": "xacro.main",
    "كساكرو_هاندل_ديناميك_ماكرو_استدعاء": "xacro.handle_dynamic_macro_call",
    "كساكرو_هاندل_ماكرو_استدعاء": "xacro.handle_macro_call",
    "كساكرو_هل_فاليد_اسم": "xacro.is_valid_name",
    "كساكرو_يامل_قائمة_غلاف": "xacro.YamlListWrapper",
    "كساكرو_يامل_قائمة_غلاف_وراب": "xacro.YamlListWrapper.wrap",
    "كساكرو_يامل_قاموس_غلاف": "xacro.YamlDictWrapper",
    "كساكرو_يفال_افتراضي_ارج": "xacro.eval_default_arg",
    "كساكرو_يفال_كل": "xacro.eval_all",
    "كساكرو_يفال_نص": "xacro.eval_text",
    "كساكرو_يفال_يكستينسيون": "xacro.eval_extension",
    "كساكرو_يمبورت_كسمل_ناميسباسيس": "xacro.import_xml_namespaces",
    "كساكرو_ينيت_ستاكس": "xacro.init_stacks",
}

XACRO_CONSTS = {
    "كساكرو_كلي_REMAP": "xacro.cli.REMAP",
}

IMPORT_MODULES = ['xacro', 'xacro.cli', 'xacro.color', 'xacro.substitution_args', 'xacro.xmlutils']
IMPORT_CHECK = r"(?<![\w.])(?:xacro)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

XACRO_HELP = [
    "# xacro - مكتبة xacro للغة APL",
]

_XACRO_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _xacro_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in XACRO_CONSTS:
        return XACRO_CONSTS[word]
    if word in XACRO_FUNCS:
        return XACRO_FUNCS[word] + (open_paren or "")
    return match.group(0)


def XACRO_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _XACRO_TOKEN.sub(_xacro_replace, text)
