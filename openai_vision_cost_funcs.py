"""مولّد تلقائياً — مكتبة openai_vision_cost لـ APL.

مكتبة openai_vision_cost للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية openai_vision_cost، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

OPENAI_VISION_COST_FUNCS = {
    "وبيني_فيسيون_كوست_كالكولاتور_كالكولات_توكينس_فقط": "openai_vision_cost.calculator.calculate_tokens_only",
    "وبيني_فيسيون_كوست_كالكولاتور_كالكولات_يماج_كوست": "openai_vision_cost.calculator.calculate_image_cost",
    "وبيني_فيسيون_كوست_كالكولاتور_يستيمات_كوست_مدى": "openai_vision_cost.calculator.estimate_cost_range",
    "وبيني_فيسيون_كوست_موديلس_جلب_سوبورتيد_موديلس": "openai_vision_cost.models.get_supported_models",
    "وبيني_فيسيون_كوست_موديلس_جلب_موديل_إعداد": "openai_vision_cost.models.get_model_config",
    "وبيني_فيسيون_كوست_موديلس_موديل_إعداد": "openai_vision_cost.models.ModelConfig",
    "وبيني_فيسيون_كوست_موديلس_موديل_فاميلي": "openai_vision_cost.models.ModelFamily",
    "وبيني_فيسيون_كوست_موديلس_هل_موديل_سوبورتيد": "openai_vision_cost.models.is_model_supported",
    "وبيني_فيسيون_كوست_يكسيبتيونس_افتح_AI_فيسيون_كوست_خطأ": "openai_vision_cost.exceptions.OpenAIVisionCostError",
    "وبيني_فيسيون_كوست_يكسيبتيونس_ونسوبورتيد_موديل_خطأ": "openai_vision_cost.exceptions.UnsupportedModelError",
    "وبيني_فيسيون_كوست_يكسيبتيونس_ينفاليد_بريسينج_خطأ": "openai_vision_cost.exceptions.InvalidPricingError",
    "وبيني_فيسيون_كوست_يكسيبتيونس_ينفاليد_ديتيل_ليفيل_خطأ": "openai_vision_cost.exceptions.InvalidDetailLevelError",
    "وبيني_فيسيون_كوست_يكسيبتيونس_ينفاليد_يماج_ديمينسيونس_خطأ": "openai_vision_cost.exceptions.InvalidImageDimensionsError",
}

OPENAI_VISION_COST_CONSTS = {
}

IMPORT_MODULES = ['openai_vision_cost', 'openai_vision_cost.calculator', 'openai_vision_cost.exceptions', 'openai_vision_cost.models']
IMPORT_CHECK = r"(?<![\w.])(?:openai_vision_cost)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

OPENAI_VISION_COST_HELP = [
    "# openai_vision_cost - مكتبة openai_vision_cost للغة APL",
]

_OPENAI_VISION_COST_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _openai_vision_cost_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in OPENAI_VISION_COST_CONSTS:
        return OPENAI_VISION_COST_CONSTS[word]
    if word in OPENAI_VISION_COST_FUNCS:
        return OPENAI_VISION_COST_FUNCS[word] + (open_paren or "")
    return match.group(0)


def OPENAI_VISION_COST_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _OPENAI_VISION_COST_TOKEN.sub(_openai_vision_cost_replace, text)
