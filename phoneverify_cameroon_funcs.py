"""مولّد تلقائياً — مكتبة phoneverify_cameroon لـ APL.

مكتبة phoneverify_cameroon للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية phoneverify_cameroon، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PHONEVERIFY_CAMEROON_FUNCS = {
    "فونيفيريفي_كاميرون_بولك_فاليدات": "phoneverify_cameroon.bulk_validate",
    "فونيفيريفي_كاميرون_جلب_سوبورتيد_بريفيكسيس": "phoneverify_cameroon.get_supported_prefixes",
    "فونيفيريفي_كاميرون_جلب_سوبورتيد_وبيراتورس": "phoneverify_cameroon.get_supported_operators",
    "فونيفيريفي_كاميرون_ديتيكت_وبيراتور": "phoneverify_cameroon.detect_operator",
    "فونيفيريفي_كاميرون_ديتيكت_وبيراتورس_بولك": "phoneverify_cameroon.detect_operators_bulk",
    "فونيفيريفي_كاميرون_فاليدات_فون": "phoneverify_cameroon.validate_phone",
    "فونيفيريفي_كاميرون_فاليداتور_فورمات_كونفيرتير": "phoneverify_cameroon.validator.FormatConverter",
    "فونيفيريفي_كاميرون_فاليداتور_فورمات_كونفيرتير_كونفيرت_باتش": "phoneverify_cameroon.validator.FormatConverter.convert_batch",
    "فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور": "phoneverify_cameroon.validator.PhoneNumberValidator",
    "فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_ديتيكت_وبيراتور": "phoneverify_cameroon.validator.PhoneNumberValidator.detect_operator",
    "فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_فاليدات": "phoneverify_cameroon.validator.PhoneNumberValidator.validate",
    "فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_فورمات_رقم": "phoneverify_cameroon.validator.PhoneNumberValidator.format_number",
    "فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_كلين_فون_رقم": "phoneverify_cameroon.validator.PhoneNumberValidator.clean_phone_number",
    "فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_هل_فاليد_فورمات": "phoneverify_cameroon.validator.PhoneNumberValidator.is_valid_format",
    "فونيفيريفي_كاميرون_فاليداتور_وبيراتور_ديتيكتور": "phoneverify_cameroon.validator.OperatorDetector",
    "فونيفيريفي_كاميرون_فاليداتور_وبيراتور_ديتيكتور_بولك_ديتيكت": "phoneverify_cameroon.validator.OperatorDetector.bulk_detect",
    "فونيفيريفي_كاميرون_فورمات_فون": "phoneverify_cameroon.format_phone",
    "فونيفيريفي_كاميرون_كونفيرت_فورمات_بولك": "phoneverify_cameroon.convert_format_bulk",
    "فونيفيريفي_كاميرون_موديلس_وبيراتور": "phoneverify_cameroon.models.Operator",
    "فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري": "phoneverify_cameroon.models.OperatorRegistry",
    "فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري_جلب_كل_بريفيكسيس": "phoneverify_cameroon.models.OperatorRegistry.get_all_prefixes",
    "فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري_جلب_كل_وبيراتورس": "phoneverify_cameroon.models.OperatorRegistry.get_all_operators",
    "فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري_جلب_وبيراتور_حسب_بريفيكس": "phoneverify_cameroon.models.OperatorRegistry.get_operator_by_prefix",
    "فونيفيريفي_كاميرون_يكسيبتيونس_فون_فاليداتيون_خطأ": "phoneverify_cameroon.exceptions.PhoneValidationError",
    "فونيفيريفي_كاميرون_يكسيبتيونس_ونكنون_وبيراتور_خطأ": "phoneverify_cameroon.exceptions.UnknownOperatorError",
    "فونيفيريفي_كاميرون_يكسيبتيونس_يمبتي_فون_رقم_خطأ": "phoneverify_cameroon.exceptions.EmptyPhoneNumberError",
    "فونيفيريفي_كاميرون_يكسيبتيونس_ينفاليد_فون_فورمات_خطأ": "phoneverify_cameroon.exceptions.InvalidPhoneFormatError",
}

PHONEVERIFY_CAMEROON_CONSTS = {
}

IMPORT_MODULES = ['phoneverify_cameroon', 'phoneverify_cameroon.exceptions', 'phoneverify_cameroon.models', 'phoneverify_cameroon.validator']
IMPORT_CHECK = r"(?<![\w.])(?:phoneverify_cameroon)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PHONEVERIFY_CAMEROON_HELP = [
    "# phoneverify_cameroon - مكتبة phoneverify_cameroon للغة APL",
]

_PHONEVERIFY_CAMEROON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _phoneverify_cameroon_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PHONEVERIFY_CAMEROON_CONSTS:
        return PHONEVERIFY_CAMEROON_CONSTS[word]
    if word in PHONEVERIFY_CAMEROON_FUNCS:
        return PHONEVERIFY_CAMEROON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PHONEVERIFY_CAMEROON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PHONEVERIFY_CAMEROON_TOKEN.sub(_phoneverify_cameroon_replace, text)
