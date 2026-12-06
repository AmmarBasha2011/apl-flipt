"""مولّد تلقائياً — مكتبة flipt لـ APL.

مكتبة flipt للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flipt، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLIPT_FUNCS = {
    "فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم": "flipt.flags.async_flag_client.AsyncFlag",
    "فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم_أغلق": "flipt.flags.async_flag_client.AsyncFlag.close",
    "فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم_جلب_علم": "flipt.flags.async_flag_client.AsyncFlag.get_flag",
    "فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم_قائمة_أعلام": "flipt.flags.async_flag_client.AsyncFlag.list_flags",
    "فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم": "flipt.flags.sync_flag_client.SyncFlag",
    "فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم_أغلق": "flipt.flags.sync_flag_client.SyncFlag.close",
    "فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم_جلب_علم": "flipt.flags.sync_flag_client.SyncFlag.get_flag",
    "فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم_قائمة_أعلام": "flipt.flags.sync_flag_client.SyncFlag.list_flags",
    "فليبت_أعلام_موديلس_علم": "flipt.flags.models.Flag",
    "فليبت_أعلام_موديلس_علم_نوع": "flipt.flags.models.FlagType",
    "فليبت_أعلام_موديلس_فاريانت": "flipt.flags.models.Variant",
    "فليبت_أعلام_موديلس_قائمة_أعلام_ريسبونس": "flipt.flags.models.ListFlagsResponse",
    "فليبت_اسينك_كلينت_اسينك_فليبت_كلينت": "flipt.async_client.AsyncFliptClient",
    "فليبت_اسينك_كلينت_اسينك_فليبت_كلينت_أغلق": "flipt.async_client.AsyncFliptClient.close",
    "فليبت_اوثينتيكاتيون_JWT_اوثينتيكاتيون": "flipt.authentication.JWTAuthentication",
    "فليبت_اوثينتيكاتيون_JWT_اوثينتيكاتيون_اوثينتيكات": "flipt.authentication.JWTAuthentication.authenticate",
    "فليبت_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي": "flipt.authentication.AuthenticationStrategy",
    "فليبت_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي_اوثينتيكات": "flipt.authentication.AuthenticationStrategy.authenticate",
    "فليبت_اوثينتيكاتيون_كلينت_توكين_اوثينتيكاتيون": "flipt.authentication.ClientTokenAuthentication",
    "فليبت_اوثينتيكاتيون_كلينت_توكين_اوثينتيكاتيون_اوثينتيكات": "flipt.authentication.ClientTokenAuthentication.authenticate",
    "فليبت_تزامن_كلينت_فليبت_كلينت": "flipt.sync_client.FliptClient",
    "فليبت_تزامن_كلينت_فليبت_كلينت_أغلق": "flipt.sync_client.FliptClient.close",
    "فليبت_موديلس_باجيناتيد_ريسبونس": "flipt.models.PaginatedResponse",
    "فليبت_موديلس_قائمة_باراميتيرس": "flipt.models.ListParameters",
    "فليبت_موديلس_كاميل_الياس_موديل": "flipt.models.CamelAliasModel",
    "فليبت_موديلس_كومون_باراميتيرس": "flipt.models.CommonParameters",
    "فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون": "flipt.evaluation.async_evaluation_client.AsyncEvaluation",
    "فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_أغلق": "flipt.evaluation.async_evaluation_client.AsyncEvaluation.close",
    "فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_باتش": "flipt.evaluation.async_evaluation_client.AsyncEvaluation.batch",
    "فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_بولين": "flipt.evaluation.async_evaluation_client.AsyncEvaluation.boolean",
    "فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_فاريانت": "flipt.evaluation.async_evaluation_client.AsyncEvaluation.variant",
    "فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون": "flipt.evaluation.sync_evaluation_client.Evaluation",
    "فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_أغلق": "flipt.evaluation.sync_evaluation_client.Evaluation.close",
    "فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_باتش": "flipt.evaluation.sync_evaluation_client.Evaluation.batch",
    "فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_بولين": "flipt.evaluation.sync_evaluation_client.Evaluation.boolean",
    "فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_فاريانت": "flipt.evaluation.sync_evaluation_client.Evaluation.variant",
    "فليبت_يفالواتيون_موديلس_باتش_يفالواتيون_ريسبونس": "flipt.evaluation.models.BatchEvaluationResponse",
    "فليبت_يفالواتيون_موديلس_باتش_يفالواتيون_ريكويست": "flipt.evaluation.models.BatchEvaluationRequest",
    "فليبت_يفالواتيون_موديلس_بولين_يفالواتيون_ريسبونس": "flipt.evaluation.models.BooleanEvaluationResponse",
    "فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسبونس": "flipt.evaluation.models.ErrorEvaluationResponse",
    "فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسون": "flipt.evaluation.models.ErrorEvaluationReason",
    "فليبت_يفالواتيون_موديلس_فاريانت_يفالواتيون_ريسبونس": "flipt.evaluation.models.VariantEvaluationResponse",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس": "flipt.evaluation.models.EvaluationResponse",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع": "flipt.evaluation.models.EvaluationResponseType",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون": "flipt.evaluation.models.EvaluationReason",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريكويست": "flipt.evaluation.models.EvaluationRequest",
    "فليبت_يكسيبتيونس_أساس_فليبت_خطأ": "flipt.exceptions.BaseFliptError",
    "فليبت_يكسيبتيونس_فليبت_ابي_خطأ": "flipt.exceptions.FliptApiError",
}

FLIPT_CONSTS = {
    "فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسون_NOT_FOUND_ERROR_يفالواتيون_ريسون": "flipt.evaluation.models.ErrorEvaluationReason.NOT_FOUND_ERROR_EVALUATION_REASON",
    "فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسون_ونكنون_ERROR_يفالواتيون_ريسون": "flipt.evaluation.models.ErrorEvaluationReason.UNKNOWN_ERROR_EVALUATION_REASON",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع_ERROR_يفالواتيون_ريسبونس_TYPE": "flipt.evaluation.models.EvaluationResponseType.ERROR_EVALUATION_RESPONSE_TYPE",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع_بولين_يفالواتيون_ريسبونس_TYPE": "flipt.evaluation.models.EvaluationResponseType.BOOLEAN_EVALUATION_RESPONSE_TYPE",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع_فاريانت_يفالواتيون_ريسبونس_TYPE": "flipt.evaluation.models.EvaluationResponseType.VARIANT_EVALUATION_RESPONSE_TYPE",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_FLAG_ديسابليد_يفالواتيون_ريسون": "flipt.evaluation.models.EvaluationReason.FLAG_DISABLED_EVALUATION_REASON",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_MATCH_يفالواتيون_ريسون": "flipt.evaluation.models.EvaluationReason.MATCH_EVALUATION_REASON",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_افتراضي_يفالواتيون_ريسون": "flipt.evaluation.models.EvaluationReason.DEFAULT_EVALUATION_REASON",
    "فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_ونكنون_يفالواتيون_ريسون": "flipt.evaluation.models.EvaluationReason.UNKNOWN_EVALUATION_REASON",
}

IMPORT_MODULES = ['flipt', 'flipt.async_client', 'flipt.authentication', 'flipt.evaluation.async_evaluation_client', 'flipt.evaluation.models', 'flipt.evaluation.sync_evaluation_client', 'flipt.exceptions', 'flipt.flags.async_flag_client', 'flipt.flags.models', 'flipt.flags.sync_flag_client', 'flipt.models', 'flipt.sync_client']
IMPORT_CHECK = r"(?<![\w.])(?:flipt)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLIPT_HELP = [
    "# flipt - مكتبة flipt للغة APL",
]

_FLIPT_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flipt_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLIPT_CONSTS:
        return FLIPT_CONSTS[word]
    if word in FLIPT_FUNCS:
        return FLIPT_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLIPT_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLIPT_TOKEN.sub(_flipt_replace, text)
