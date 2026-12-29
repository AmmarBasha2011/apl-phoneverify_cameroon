Last updated: 2026-12-08

# مكتبة phoneverify_cameroon للغة APL

مكتبة phoneverify_cameroon للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `phoneverify_cameroon`.

## التثبيت

```
عمار مكتبة تحميل phoneverify_cameroon
```

أو من داخل مشروعك:

```apl
استورد phoneverify_cameroon
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `phoneverify_cameroon`، فلازم تكون متسطبة:

```
pip install phoneverify-cameroon
```

## الكلمات اللي بتضيفها

**27 عنصراً عربياً** (الدوال: 27، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فونيفيريفي_كاميرون_بولك_فاليدات` | `phoneverify_cameroon.bulk_validate` | دالة |
| `فونيفيريفي_كاميرون_جلب_سوبورتيد_بريفيكسيس` | `phoneverify_cameroon.get_supported_prefixes` | دالة |
| `فونيفيريفي_كاميرون_جلب_سوبورتيد_وبيراتورس` | `phoneverify_cameroon.get_supported_operators` | دالة |
| `فونيفيريفي_كاميرون_ديتيكت_وبيراتور` | `phoneverify_cameroon.detect_operator` | دالة |
| `فونيفيريفي_كاميرون_ديتيكت_وبيراتورس_بولك` | `phoneverify_cameroon.detect_operators_bulk` | دالة |
| `فونيفيريفي_كاميرون_فاليدات_فون` | `phoneverify_cameroon.validate_phone` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فورمات_كونفيرتير` | `phoneverify_cameroon.validator.FormatConverter` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فورمات_كونفيرتير_كونفيرت_باتش` | `phoneverify_cameroon.validator.FormatConverter.convert_batch` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور` | `phoneverify_cameroon.validator.PhoneNumberValidator` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_ديتيكت_وبيراتور` | `phoneverify_cameroon.validator.PhoneNumberValidator.detect_operator` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_فاليدات` | `phoneverify_cameroon.validator.PhoneNumberValidator.validate` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_فورمات_رقم` | `phoneverify_cameroon.validator.PhoneNumberValidator.format_number` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_كلين_فون_رقم` | `phoneverify_cameroon.validator.PhoneNumberValidator.clean_phone_number` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_فون_رقم_فاليداتور_هل_فاليد_فورمات` | `phoneverify_cameroon.validator.PhoneNumberValidator.is_valid_format` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_وبيراتور_ديتيكتور` | `phoneverify_cameroon.validator.OperatorDetector` | دالة |
| `فونيفيريفي_كاميرون_فاليداتور_وبيراتور_ديتيكتور_بولك_ديتيكت` | `phoneverify_cameroon.validator.OperatorDetector.bulk_detect` | دالة |
| `فونيفيريفي_كاميرون_فورمات_فون` | `phoneverify_cameroon.format_phone` | دالة |
| `فونيفيريفي_كاميرون_كونفيرت_فورمات_بولك` | `phoneverify_cameroon.convert_format_bulk` | دالة |
| `فونيفيريفي_كاميرون_موديلس_وبيراتور` | `phoneverify_cameroon.models.Operator` | دالة |
| `فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري` | `phoneverify_cameroon.models.OperatorRegistry` | دالة |
| `فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري_جلب_كل_بريفيكسيس` | `phoneverify_cameroon.models.OperatorRegistry.get_all_prefixes` | دالة |
| `فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري_جلب_كل_وبيراتورس` | `phoneverify_cameroon.models.OperatorRegistry.get_all_operators` | دالة |
| `فونيفيريفي_كاميرون_موديلس_وبيراتور_ريجيستري_جلب_وبيراتور_حسب_بريفيكس` | `phoneverify_cameroon.models.OperatorRegistry.get_operator_by_prefix` | دالة |
| `فونيفيريفي_كاميرون_يكسيبتيونس_فون_فاليداتيون_خطأ` | `phoneverify_cameroon.exceptions.PhoneValidationError` | دالة |
| `فونيفيريفي_كاميرون_يكسيبتيونس_ونكنون_وبيراتور_خطأ` | `phoneverify_cameroon.exceptions.UnknownOperatorError` | دالة |
| `فونيفيريفي_كاميرون_يكسيبتيونس_يمبتي_فون_رقم_خطأ` | `phoneverify_cameroon.exceptions.EmptyPhoneNumberError` | دالة |
| `فونيفيريفي_كاميرون_يكسيبتيونس_ينفاليد_فون_فورمات_خطأ` | `phoneverify_cameroon.exceptions.InvalidPhoneFormatError` | دالة |
