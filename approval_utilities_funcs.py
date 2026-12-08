"""مولّد تلقائياً — مكتبة approval_utilities لـ APL.

مكتبة approval_utilities للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية approval_utilities، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

APPROVAL_UTILITIES_FUNCS = {
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_فيريفي_باراميتيرس_فيريفي_باراميتيرس": "approval_utilities.approvaltests.core.verify_parameters.VerifyParameters",
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_يكسيكوتابل_كوماند_كوماند_جيتير": "approval_utilities.approvaltests.core.executable_command.CommandGetter",
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_يكسيكوتابل_كوماند_كوماند_جيتير_جلب_كوماند": "approval_utilities.approvaltests.core.executable_command.CommandGetter.get_command",
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_يكسيكوتابل_كوماند_كوماند_يكسيكوتور": "approval_utilities.approvaltests.core.executable_command.CommandExecutor",
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_يكسيكوتابل_كوماند_كوماند_يكسيكوتور_يكسيكوت_كوماند": "approval_utilities.approvaltests.core.executable_command.CommandExecutor.execute_command",
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_يكسيكوتابل_كوماند_يكسيكوتابل_كوماند": "approval_utilities.approvaltests.core.executable_command.ExecutableCommand",
    "ابروفال_وتيليتيس_قائمة_وتيلس_فورمات_سطر_عنصر": "approval_utilities.list_utils.FormatLineItem",
    "ابروفال_وتيليتيس_قائمة_وتيلس_فورمات_سطر_عنصر_برينت_عنصر": "approval_utilities.list_utils.FormatLineItem.print_item",
    "ابروفال_وتيليتيس_قائمة_وتيلس_فورمات_قائمة": "approval_utilities.list_utils.format_list",
    "ابروفال_وتيليتيس_وتيلس_ألحق_إلى_ملف": "approval_utilities.utils.append_to_file",
    "ابروفال_وتيليتيس_وتيلس_إلى_جسون": "approval_utilities.utils.to_json",
    "ابروفال_وتيليتيس_وتيلس_إنشاء_ديريكتوري_يف_نيديد": "approval_utilities.utils.create_directory_if_needed",
    "ابروفال_وتيليتيس_وتيلس_إنشاء_يمبتي_ملف": "approval_utilities.utils.create_empty_file",
    "ابروفال_وتيليتيس_وتيلس_اكتب_إلى_تيمبوراري_ملف": "approval_utilities.utils.write_to_temporary_file",
    "ابروفال_وتيليتيس_وتيلس_برينت_جريد": "approval_utilities.utils.print_grid",
    "ابروفال_وتيليتيس_وتيلس_جلب_ادجاسينت_ملف": "approval_utilities.utils.get_adjacent_file",
    "ابروفال_وتيليتيس_وتيلس_ديسيرياليز_جسون_فيلدس": "approval_utilities.utils.deserialize_json_fields",
    "ابروفال_وتيليتيس_وتيلس_صفّي_قيم": "approval_utilities.utils.filter_values",
    "ابروفال_وتيليتيس_وتيلس_هل_نوافذ_وس": "approval_utilities.utils.is_windows_os",
    "ابروفال_وتيليتيس_وتيلس_ينسور_ملف_يكسيستس": "approval_utilities.utils.ensure_file_exists",
    "ابروفال_وتيليتيس_وتيليتيس_بيرسيستينك_سافير_سافير": "approval_utilities.utilities.persistence.saver.Saver",
    "ابروفال_وتيليتيس_وتيليتيس_بيرسيستينك_سافير_سافير_ساف": "approval_utilities.utilities.persistence.saver.Saver.save",
    "ابروفال_وتيليتيس_وتيليتيس_بيرسيستينك_لودير_لودير": "approval_utilities.utilities.persistence.loader.Loader",
    "ابروفال_وتيليتيس_وتيليتيس_بيرسيستينك_لودير_لودير_حمّل": "approval_utilities.utilities.persistence.loader.Loader.load",
    "ابروفال_وتيليتيس_وتيليتيس_ديبريكاتيد_ديبريكاتيد": "approval_utilities.utilities.deprecated.deprecated",
    "ابروفال_وتيليتيس_وتيليتيس_ستاك_فرام_وتيليتيس_جلب_كلاس_اسم_فور_فرام": "approval_utilities.utilities.stack_frame_utilities.get_class_name_for_frame",
    "ابروفال_وتيليتيس_وتيليتيس_طبّق_ريدوك_أول": "approval_utilities.utilities.map_reduce.first",
    "ابروفال_وتيليتيس_وتيليتيس_طبّق_ريدوك_ضرب_قاموس": "approval_utilities.utilities.map_reduce.product_dict",
    "ابروفال_وتيليتيس_وتيليتيس_غلاف_ثريديد_غلاف": "approval_utilities.utilities.wrapper.ThreadedWrapper",
    "ابروفال_وتيليتيس_وتيليتيس_غلاف_ثريديد_غلاف_جلب": "approval_utilities.utilities.wrapper.ThreadedWrapper.get",
    "ابروفال_وتيليتيس_وتيليتيس_غلاف_سينجل_غلاف": "approval_utilities.utilities.wrapper.SingleWrapper",
    "ابروفال_وتيليتيس_وتيليتيس_غلاف_سينجل_غلاف_جلب": "approval_utilities.utilities.wrapper.SingleWrapper.get",
    "ابروفال_وتيليتيس_وتيليتيس_غلاف_غلاف": "approval_utilities.utilities.wrapper.Wrapper",
    "ابروفال_وتيليتيس_وتيليتيس_غلاف_غلاف_جلب": "approval_utilities.utilities.wrapper.Wrapper.get",
    "ابروفال_وتيليتيس_وتيليتيس_كليبورد_وتيليتيس_انسخ_إلى_كليبورد": "approval_utilities.utilities.clipboard_utilities.copy_to_clipboard",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_برينت_نوع": "approval_utilities.utilities.logger.logging_instance.print_type",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك": "approval_utilities.utilities.logger.logging_instance.LoggingInstance",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_جلب_تابس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.get_tabs",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_جلب_تيميستامب": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.get_timestamp",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_ساعة_جلاس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.hour_glass",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_سجل_إلى_نص": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.log_to_string",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_سجل_سطر": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.log_line",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_ساعة_جلاس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_hour_glass",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_فاريابليس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_variables",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_كل": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_all",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_كويريس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_queries",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_ماركيرس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_markers",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_ميساجيس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_messages",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_شو_يفينتس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.show_events",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_فاريابل": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.variable",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_كويري": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.query",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_ميساج": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.message",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_وارنينج": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.warning",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_وس_ماركيرس": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.use_markers",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_يفينت": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.event",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_يندينت": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.indent",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_تسجيل_ينستانك_ينكريمينت_ساعة_جلاس_كاونتير": "approval_utilities.utilities.logger.logging_instance.LoggingInstance.increment_hour_glass_counter",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_تسجيل_ينستانك_توجليس": "approval_utilities.utilities.logger.logging_instance.Toggles",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير": "approval_utilities.utilities.logger.simple_logger.SimpleLogger",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_ريجيستير_لوجير": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.register_logger",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_ساعة_جلاس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.hour_glass",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_سجل_إلى_نص": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.log_to_string",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_تيميستامبس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_timestamps",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_ساعة_جلاس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_hour_glass",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_فاريابليس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_variables",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_كل": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_all",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_كويريس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_queries",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_ماركيرس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_markers",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_ميساجيس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_messages",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_شو_يفينتس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.show_events",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_فاريابل": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.variable",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_كويري": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.query",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_ميساج": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.message",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_وارنينج": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.warning",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_وس_ماركيرس": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.use_markers",
    "ابروفال_وتيليتيس_وتيليتيس_لوجير_سيمبل_لوجير_سيمبل_لوجير_يفينت": "approval_utilities.utilities.logger.simple_logger.SimpleLogger.event",
    "ابروفال_وتيليتيس_وتيليتيس_مولتيلين_نص_وتيلس_احذف_يندينتاتيون_فروم": "approval_utilities.utilities.multiline_string_utils.remove_indentation_from",
    "ابروفال_وتيليتيس_وتيليتيس_نص_غلاف_نص_غلاف": "approval_utilities.utilities.string_wrapper.StringWrapper",
    "ابروفال_وتيليتيس_وتيليتيس_نص_غلاف_نص_غلاف_ألحق": "approval_utilities.utilities.string_wrapper.StringWrapper.append",
    "ابروفال_وتيليتيس_وتيليتيس_وس_وتيليتيس_شغّل_كوماند": "approval_utilities.utilities.os_utilities.run_command",
    "ابروفال_وتيليتيس_وتيليتيس_وقت_وتيليتيس_وس_وتك_تيميزون": "approval_utilities.utilities.time_utilities.use_utc_timezone",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_استثناء_كوليكتور_استثناء_كوليكتور": "approval_utilities.utilities.exceptions.exception_collector.ExceptionCollector",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_استثناء_كوليكتور_استثناء_كوليكتور_جاثير": "approval_utilities.utilities.exceptions.exception_collector.ExceptionCollector.gather",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_استثناء_كوليكتور_استثناء_كوليكتور_ريليس": "approval_utilities.utilities.exceptions.exception_collector.ExceptionCollector.release",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_استثناء_كوليكتور_جاثير_كل_يكسيبتيونس": "approval_utilities.utilities.exceptions.exception_collector.gather_all_exceptions",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_استثناء_كوليكتور_جاثير_كل_يكسيبتيونس_اند_ثرو": "approval_utilities.utilities.exceptions.exception_collector.gather_all_exceptions_and_throw",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_استثناء_وتيلس_إلى_نص": "approval_utilities.utilities.exceptions.exception_utils.to_string",
    "ابروفال_وتيليتيس_وتيليتيس_يكسيبتيونس_مولتيبل_يكسيبتيونس_مولتيبل_يكسيبتيونس": "approval_utilities.utilities.exceptions.multiple_exceptions.MultipleExceptions",
}

APPROVAL_UTILITIES_CONSTS = {
    "ابروفال_وتيليتيس_ابروفالتيستس_كور_فيريفي_باراميتيرس_TYPE_تشيكينج": "approval_utilities.approvaltests.core.verify_parameters.TYPE_CHECKING",
}

IMPORT_MODULES = ['approval_utilities', 'approval_utilities.approvaltests.core.executable_command', 'approval_utilities.approvaltests.core.verify_parameters', 'approval_utilities.list_utils', 'approval_utilities.utilities.clipboard_utilities', 'approval_utilities.utilities.deprecated', 'approval_utilities.utilities.exceptions.exception_collector', 'approval_utilities.utilities.exceptions.exception_utils', 'approval_utilities.utilities.exceptions.multiple_exceptions', 'approval_utilities.utilities.logger.logging_instance', 'approval_utilities.utilities.logger.simple_logger', 'approval_utilities.utilities.map_reduce', 'approval_utilities.utilities.multiline_string_utils', 'approval_utilities.utilities.os_utilities', 'approval_utilities.utilities.persistence.loader', 'approval_utilities.utilities.persistence.saver', 'approval_utilities.utilities.stack_frame_utilities', 'approval_utilities.utilities.string_wrapper', 'approval_utilities.utilities.time_utilities', 'approval_utilities.utilities.wrapper', 'approval_utilities.utils']
IMPORT_CHECK = r"(?<![\w.])(?:approval_utilities)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

APPROVAL_UTILITIES_HELP = [
    "# approval_utilities - مكتبة approval_utilities للغة APL",
]

_APPROVAL_UTILITIES_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _approval_utilities_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in APPROVAL_UTILITIES_CONSTS:
        return APPROVAL_UTILITIES_CONSTS[word]
    if word in APPROVAL_UTILITIES_FUNCS:
        return APPROVAL_UTILITIES_FUNCS[word] + (open_paren or "")
    return match.group(0)


def APPROVAL_UTILITIES_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _APPROVAL_UTILITIES_TOKEN.sub(_approval_utilities_replace, text)
