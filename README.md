# مكتبة flipt للغة APL

مكتبة flipt للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `flipt`.

## التثبيت

```
عمار مكتبة تحميل flipt
```

أو من داخل مشروعك:

```apl
استورد flipt
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `flipt`، فلازم تكون متسطبة:

```
pip install flipt
```

## الكلمات اللي بتضيفها

**57 عنصراً عربياً** (الدوال: 48، الثوابت: 9).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم` | `flipt.flags.async_flag_client.AsyncFlag` | دالة |
| `فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم_أغلق` | `flipt.flags.async_flag_client.AsyncFlag.close` | دالة |
| `فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم_جلب_علم` | `flipt.flags.async_flag_client.AsyncFlag.get_flag` | دالة |
| `فليبت_أعلام_اسينك_علم_كلينت_اسينك_علم_قائمة_أعلام` | `flipt.flags.async_flag_client.AsyncFlag.list_flags` | دالة |
| `فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم` | `flipt.flags.sync_flag_client.SyncFlag` | دالة |
| `فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم_أغلق` | `flipt.flags.sync_flag_client.SyncFlag.close` | دالة |
| `فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم_جلب_علم` | `flipt.flags.sync_flag_client.SyncFlag.get_flag` | دالة |
| `فليبت_أعلام_تزامن_علم_كلينت_تزامن_علم_قائمة_أعلام` | `flipt.flags.sync_flag_client.SyncFlag.list_flags` | دالة |
| `فليبت_أعلام_موديلس_علم` | `flipt.flags.models.Flag` | دالة |
| `فليبت_أعلام_موديلس_علم_نوع` | `flipt.flags.models.FlagType` | دالة |
| `فليبت_أعلام_موديلس_فاريانت` | `flipt.flags.models.Variant` | دالة |
| `فليبت_أعلام_موديلس_قائمة_أعلام_ريسبونس` | `flipt.flags.models.ListFlagsResponse` | دالة |
| `فليبت_اسينك_كلينت_اسينك_فليبت_كلينت` | `flipt.async_client.AsyncFliptClient` | دالة |
| `فليبت_اسينك_كلينت_اسينك_فليبت_كلينت_أغلق` | `flipt.async_client.AsyncFliptClient.close` | دالة |
| `فليبت_اوثينتيكاتيون_JWT_اوثينتيكاتيون` | `flipt.authentication.JWTAuthentication` | دالة |
| `فليبت_اوثينتيكاتيون_JWT_اوثينتيكاتيون_اوثينتيكات` | `flipt.authentication.JWTAuthentication.authenticate` | دالة |
| `فليبت_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي` | `flipt.authentication.AuthenticationStrategy` | دالة |
| `فليبت_اوثينتيكاتيون_اوثينتيكاتيون_ستراتيجي_اوثينتيكات` | `flipt.authentication.AuthenticationStrategy.authenticate` | دالة |
| `فليبت_اوثينتيكاتيون_كلينت_توكين_اوثينتيكاتيون` | `flipt.authentication.ClientTokenAuthentication` | دالة |
| `فليبت_اوثينتيكاتيون_كلينت_توكين_اوثينتيكاتيون_اوثينتيكات` | `flipt.authentication.ClientTokenAuthentication.authenticate` | دالة |
| `فليبت_تزامن_كلينت_فليبت_كلينت` | `flipt.sync_client.FliptClient` | دالة |
| `فليبت_تزامن_كلينت_فليبت_كلينت_أغلق` | `flipt.sync_client.FliptClient.close` | دالة |
| `فليبت_موديلس_باجيناتيد_ريسبونس` | `flipt.models.PaginatedResponse` | دالة |
| `فليبت_موديلس_قائمة_باراميتيرس` | `flipt.models.ListParameters` | دالة |
| `فليبت_موديلس_كاميل_الياس_موديل` | `flipt.models.CamelAliasModel` | دالة |
| `فليبت_موديلس_كومون_باراميتيرس` | `flipt.models.CommonParameters` | دالة |
| `فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون` | `flipt.evaluation.async_evaluation_client.AsyncEvaluation` | دالة |
| `فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_أغلق` | `flipt.evaluation.async_evaluation_client.AsyncEvaluation.close` | دالة |
| `فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_باتش` | `flipt.evaluation.async_evaluation_client.AsyncEvaluation.batch` | دالة |
| `فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_بولين` | `flipt.evaluation.async_evaluation_client.AsyncEvaluation.boolean` | دالة |
| `فليبت_يفالواتيون_اسينك_يفالواتيون_كلينت_اسينك_يفالواتيون_فاريانت` | `flipt.evaluation.async_evaluation_client.AsyncEvaluation.variant` | دالة |
| `فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون` | `flipt.evaluation.sync_evaluation_client.Evaluation` | دالة |
| `فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_أغلق` | `flipt.evaluation.sync_evaluation_client.Evaluation.close` | دالة |
| `فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_باتش` | `flipt.evaluation.sync_evaluation_client.Evaluation.batch` | دالة |
| `فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_بولين` | `flipt.evaluation.sync_evaluation_client.Evaluation.boolean` | دالة |
| `فليبت_يفالواتيون_تزامن_يفالواتيون_كلينت_يفالواتيون_فاريانت` | `flipt.evaluation.sync_evaluation_client.Evaluation.variant` | دالة |
| `فليبت_يفالواتيون_موديلس_باتش_يفالواتيون_ريسبونس` | `flipt.evaluation.models.BatchEvaluationResponse` | دالة |
| `فليبت_يفالواتيون_موديلس_باتش_يفالواتيون_ريكويست` | `flipt.evaluation.models.BatchEvaluationRequest` | دالة |
| `فليبت_يفالواتيون_موديلس_بولين_يفالواتيون_ريسبونس` | `flipt.evaluation.models.BooleanEvaluationResponse` | دالة |
| `فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسبونس` | `flipt.evaluation.models.ErrorEvaluationResponse` | دالة |
| `فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسون` | `flipt.evaluation.models.ErrorEvaluationReason` | دالة |
| `فليبت_يفالواتيون_موديلس_فاريانت_يفالواتيون_ريسبونس` | `flipt.evaluation.models.VariantEvaluationResponse` | دالة |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس` | `flipt.evaluation.models.EvaluationResponse` | دالة |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع` | `flipt.evaluation.models.EvaluationResponseType` | دالة |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون` | `flipt.evaluation.models.EvaluationReason` | دالة |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريكويست` | `flipt.evaluation.models.EvaluationRequest` | دالة |
| `فليبت_يكسيبتيونس_أساس_فليبت_خطأ` | `flipt.exceptions.BaseFliptError` | دالة |
| `فليبت_يكسيبتيونس_فليبت_ابي_خطأ` | `flipt.exceptions.FliptApiError` | دالة |
| `فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسون_NOT_FOUND_ERROR_يفالواتيون_ريسون` | `flipt.evaluation.models.ErrorEvaluationReason.NOT_FOUND_ERROR_EVALUATION_REASON` | ثابت |
| `فليبت_يفالواتيون_موديلس_خطأ_يفالواتيون_ريسون_ونكنون_ERROR_يفالواتيون_ريسون` | `flipt.evaluation.models.ErrorEvaluationReason.UNKNOWN_ERROR_EVALUATION_REASON` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع_ERROR_يفالواتيون_ريسبونس_TYPE` | `flipt.evaluation.models.EvaluationResponseType.ERROR_EVALUATION_RESPONSE_TYPE` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع_بولين_يفالواتيون_ريسبونس_TYPE` | `flipt.evaluation.models.EvaluationResponseType.BOOLEAN_EVALUATION_RESPONSE_TYPE` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسبونس_نوع_فاريانت_يفالواتيون_ريسبونس_TYPE` | `flipt.evaluation.models.EvaluationResponseType.VARIANT_EVALUATION_RESPONSE_TYPE` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_FLAG_ديسابليد_يفالواتيون_ريسون` | `flipt.evaluation.models.EvaluationReason.FLAG_DISABLED_EVALUATION_REASON` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_MATCH_يفالواتيون_ريسون` | `flipt.evaluation.models.EvaluationReason.MATCH_EVALUATION_REASON` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_افتراضي_يفالواتيون_ريسون` | `flipt.evaluation.models.EvaluationReason.DEFAULT_EVALUATION_REASON` | ثابت |
| `فليبت_يفالواتيون_موديلس_يفالواتيون_ريسون_ونكنون_يفالواتيون_ريسون` | `flipt.evaluation.models.EvaluationReason.UNKNOWN_EVALUATION_REASON` | ثابت |
