"""مولّد تلقائياً — مكتبة langchain_azure_ai لـ APL.

مكتبة langchain_azure_ai للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية langchain_azure_ai، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

LANGCHAIN_AZURE_AI_FUNCS = {
    "لانجتشين_ازور_ي_اجينتس_هوستينج_جلب_هوستينج_فيتوريس": "langchain_azure_ai.agents.hosting.get_hosting_features",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_جلب_هوستينج_وسير_اجينت": "langchain_azure_ai.agents.hosting.get_hosting_user_agent",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور": "langchain_azure_ai.agents.hosting.HostingFeature",
    "لانجتشين_ازور_ي_تشات_موديلس_انثروبيك_ازور_AI_انثروبيك_تشات_موديل": "langchain_azure_ai.chat_models.anthropic.AzureAIAnthropicChatModel",
    "لانجتشين_ازور_ي_تشات_موديلس_انثروبيك_ازور_AI_انثروبيك_تشات_موديل_موديل_بوست_ينيت": "langchain_azure_ai.chat_models.anthropic.AzureAIAnthropicChatModel.model_post_init",
    "لانجتشين_ازور_ي_تشات_موديلس_وبيني_ازور_AI_افتح_AI_ابي_تشات_موديل": "langchain_azure_ai.chat_models.openai.AzureAIOpenAIApiChatModel",
    "لانجتشين_ازور_ي_تشات_موديلس_وبيني_ازور_AI_افتح_AI_ابي_تشات_موديل_بيند_تولس": "langchain_azure_ai.chat_models.openai.AzureAIOpenAIApiChatModel.bind_tools",
    "لانجتشين_ازور_ي_تشات_موديلس_وبيني_ازور_AI_افتح_AI_ابي_تشات_موديل_موديل_بوست_ينيت": "langchain_azure_ai.chat_models.openai.AzureAIOpenAIApiChatModel.model_post_init",
    "لانجتشين_ازور_ي_تشات_هيستوري_ازور_ي_ميموري_ازور_AI_ميموري_تشات_ميساج_هيستوري": "langchain_azure_ai.chat_history.azure_ai_memory.AzureAIMemoryChatMessageHistory",
    "لانجتشين_ازور_ي_تشات_هيستوري_ازور_ي_ميموري_ازور_AI_ميموري_تشات_ميساج_هيستوري_أضف_ميساج": "langchain_azure_ai.chat_history.azure_ai_memory.AzureAIMemoryChatMessageHistory.add_message",
    "لانجتشين_ازور_ي_تشات_هيستوري_ازور_ي_ميموري_ازور_AI_ميموري_تشات_ميساج_هيستوري_أضف_ميساجيس": "langchain_azure_ai.chat_history.azure_ai_memory.AzureAIMemoryChatMessageHistory.add_messages",
    "لانجتشين_ازور_ي_تشات_هيستوري_ازور_ي_ميموري_ازور_AI_ميموري_تشات_ميساج_هيستوري_امسح": "langchain_azure_ai.chat_history.azure_ai_memory.AzureAIMemoryChatMessageHistory.clear",
    "لانجتشين_ازور_ي_تشات_هيستوري_ازور_ي_ميموري_ازور_AI_ميموري_تشات_ميساج_هيستوري_جلب_ريتريفير": "langchain_azure_ai.chat_history.azure_ai_memory.AzureAIMemoryChatMessageHistory.get_retriever",
    "لانجتشين_ازور_ي_تولس_ازور_AI_سيرفيسيس_تولكيت": "langchain_azure_ai.tools.AzureAIServicesToolkit",
    "لانجتشين_ازور_ي_تولس_ازور_AI_سيرفيسيس_تولكيت_جلب_تولس": "langchain_azure_ai.tools.AzureAIServicesToolkit.get_tools",
    "لانجتشين_ازور_ي_دوكومينت_لوديرس_كونتينت_ونديرستاندينج_ازور_AI_كونتينت_ونديرستاندينج_لودير": "langchain_azure_ai.document_loaders.content_understanding.AzureAIContentUnderstandingLoader",
    "لانجتشين_ازور_ي_دوكومينت_لوديرس_كونتينت_ونديرستاندينج_ازور_AI_كونتينت_ونديرستاندينج_لودير_الازي_حمّل": "langchain_azure_ai.document_loaders.content_understanding.AzureAIContentUnderstandingLoader.alazy_load",
    "لانجتشين_ازور_ي_دوكومينت_لوديرس_كونتينت_ونديرستاندينج_ازور_AI_كونتينت_ونديرستاندينج_لودير_كسول_حمّل": "langchain_azure_ai.document_loaders.content_understanding.AzureAIContentUnderstandingLoader.lazy_load",
    "لانجتشين_ازور_ي_ديسيسيونس_ميكروسوفت_ازور_AI_ميكروسوفت_ديسيسيونس_كلاسيفير": "langchain_azure_ai.decisions.microsoft.AzureAIMicrosoftDecisionsClassifier",
    "لانجتشين_ازور_ي_ديسيسيونس_ميكروسوفت_ازور_AI_ميكروسوفت_ديسيسيونس_كلاسيفير_موديل_بوست_ينيت": "langchain_azure_ai.decisions.microsoft.AzureAIMicrosoftDecisionsClassifier.model_post_init",
    "لانجتشين_ازور_ي_ديسيسيونس_وبيني_ازور_AI_افتح_AI_ابي_ديسيسيونس_كلاسيفير": "langchain_azure_ai.decisions.openai.AzureAIOpenAIApiDecisionsClassifier",
    "لانجتشين_ازور_ي_ديسيسيونس_وبيني_ازور_AI_افتح_AI_ابي_ديسيسيونس_كلاسيفير_جلب_لك_ناميسباك": "langchain_azure_ai.decisions.openai.AzureAIOpenAIApiDecisionsClassifier.get_lc_namespace",
    "لانجتشين_ازور_ي_ديسيسيونس_وبيني_ازور_AI_افتح_AI_ابي_ديسيسيونس_كلاسيفير_لك_يد": "langchain_azure_ai.decisions.openai.AzureAIOpenAIApiDecisionsClassifier.lc_id",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_سيرتش_ازور_AI_سيرتش_ريتريفير": "langchain_azure_ai.retrievers.azure_ai_search.AzureAISearchRetriever",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_سيرتش_ازور_AI_سيرتش_ريتريفير_فاليدات_ينفيرونمينت": "langchain_azure_ai.retrievers.azure_ai_search.AzureAISearchRetriever.validate_environment",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_سيرتش_ازور_AI_سيرتش_ريتريفير_موديل_بوست_ينيت": "langchain_azure_ai.retrievers.azure_ai_search.AzureAISearchRetriever.model_post_init",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_سيرتش_ازور_كوجنيتيف_سيرتش_ريتريفير": "langchain_azure_ai.retrievers.azure_ai_search.AzureCognitiveSearchRetriever",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_سيرتش_ازور_كوجنيتيف_سيرتش_ريتريفير_موديل_بوست_ينيت": "langchain_azure_ai.retrievers.azure_ai_search.AzureCognitiveSearchRetriever.model_post_init",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_ميموري_ريتريفير_ازور_AI_ميموري_ريتريفير": "langchain_azure_ai.retrievers.azure_ai_memory_retriever.AzureAIMemoryRetriever",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_ميموري_ريتريفير_ازور_AI_ميموري_ريتريفير_موديل_بوست_ينيت": "langchain_azure_ai.retrievers.azure_ai_memory_retriever.AzureAIMemoryRetriever.model_post_init",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_أضف_تيكستس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.add_texts",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_أضف_يمبيدينجس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.add_embeddings",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_أقصى_مارجينال_ريليفانك_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.max_marginal_relevance_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_احذف": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.delete",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اد_تيكستس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.aadd_texts",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اد_يمبيدينجس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.aadd_embeddings",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اديليت": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.adelete",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اس_ريتريفير": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.as_retriever",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اسيمانتيك_هيبريد_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.asemantic_hybrid_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اسيمانتيك_هيبريد_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.asemantic_hybrid_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اسيمانتيك_هيبريد_سيرتش_ويث_سكور_اند_ريرانك": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.asemantic_hybrid_search_with_score_and_rerank",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اسيميلاريتي_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.asimilarity_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اسيميلاريتي_سيرتش_ويث_ريليفانك_سكوريس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.asimilarity_search_with_relevance_scores",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اسيميلاريتي_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.asimilarity_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_افروم_تيكستس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.afrom_texts",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_افروم_يمبيدينجس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.afrom_embeddings",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_افيكتور_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.avector_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_افيكتور_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.avector_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اماكس_مارجينال_ريليفانك_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.amax_marginal_relevance_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اهيبريد_أقصى_مارجينال_ريليفانك_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.ahybrid_max_marginal_relevance_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اهيبريد_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.ahybrid_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اهيبريد_سيرتش_ويث_ريليفانك_سكوريس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.ahybrid_search_with_relevance_scores",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_اهيبريد_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.ahybrid_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_سيمانتيك_هيبريد_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.semantic_hybrid_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_سيمانتيك_هيبريد_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.semantic_hybrid_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_سيمانتيك_هيبريد_سيرتش_ويث_سكور_اند_ريرانك": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.semantic_hybrid_search_with_score_and_rerank",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_سيميلاريتي_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.similarity_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_سيميلاريتي_سيرتش_ويث_ريليفانك_سكوريس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.similarity_search_with_relevance_scores",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_سيميلاريتي_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.similarity_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فروم_تيكستس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.from_texts",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فروم_يمبيدينجس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.from_embeddings",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فيكتور_ستور_ريتريفير": "langchain_azure_ai.vectorstores.azuresearch.AzureSearchVectorStoreRetriever",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فيكتور_ستور_ريتريفير_فاليدات_سيرتش_نوع": "langchain_azure_ai.vectorstores.azuresearch.AzureSearchVectorStoreRetriever.validate_search_type",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فيكتور_ستور_ريتريفير_موديل_بوست_ينيت": "langchain_azure_ai.vectorstores.azuresearch.AzureSearchVectorStoreRetriever.model_post_init",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فيكتور_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.vector_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_فيكتور_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.vector_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_هيبريد_أقصى_مارجينال_ريليفانك_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.hybrid_max_marginal_relevance_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_هيبريد_سيرتش": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.hybrid_search",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_هيبريد_سيرتش_ويث_ريليفانك_سكوريس": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.hybrid_search_with_relevance_scores",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_ازور_سيرتش_هيبريد_سيرتش_ويث_سكور": "langchain_azure_ai.vectorstores.azuresearch.AzureSearch.hybrid_search_with_score",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي": "langchain_azure_ai.vectorstores.utils.DistanceStrategy",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_صفّي_كومبليكس_ميتاداتا": "langchain_azure_ai.vectorstores.utils.filter_complex_metadata",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ماكسيمال_مارجينال_ريليفانك": "langchain_azure_ai.vectorstores.utils.maximal_marginal_relevance",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_اوتو_ينسترومينت_ازور_AI_افتح_تيليميتري_ينسترومينتور": "langchain_azure_ai.callbacks.tracers.auto_instrument.AzureAIOpenTelemetryInstrumentor",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_اوتو_ينسترومينت_ازور_AI_افتح_تيليميتري_ينسترومينتور_ينسترومينتاتيون_ديبيندينسيس": "langchain_azure_ai.callbacks.tracers.auto_instrument.AzureAIOpenTelemetryInstrumentor.instrumentation_dependencies",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_اوتو_ينسترومينت_ديسابل_اوتو_تراسينج": "langchain_azure_ai.callbacks.tracers.auto_instrument.disable_auto_tracing",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_اوتو_ينسترومينت_هل_اوتو_تراسينج_ينابليد": "langchain_azure_ai.callbacks.tracers.auto_instrument.is_auto_tracing_enabled",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_اوتو_ينسترومينت_ينابل_اوتو_تراسينج": "langchain_azure_ai.callbacks.tracers.auto_instrument.enable_auto_tracing",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفال_نتيجة": "langchain_azure_ai.evaluation.foundry.FoundryEvalResult",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور": "langchain_azure_ai.evaluation.foundry.FoundryEvaluator",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور_أغلق": "langchain_azure_ai.evaluation.foundry.FoundryEvaluator.close",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور_سويت": "langchain_azure_ai.evaluation.foundry.FoundryEvaluatorSuite",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور_سويت_أغلق": "langchain_azure_ai.evaluation.foundry.FoundryEvaluatorSuite.close",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور_سويت_فروم_إعداد": "langchain_azure_ai.evaluation.foundry.FoundryEvaluatorSuite.from_config",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور_سويت_يفالوات_كل": "langchain_azure_ai.evaluation.foundry.FoundryEvaluatorSuite.evaluate_all",
    "لانجتشين_ازور_ي_يفالواتيون_فاوندري_فاوندري_يفالواتور_يفالوات": "langchain_azure_ai.evaluation.foundry.FoundryEvaluator.evaluate",
    "لانجتشين_ازور_ي_يفالواتيون_كونفيرتير_تول_ستشيماس_إلى_فاوندري_فورمات": "langchain_azure_ai.evaluation.converter.tool_schemas_to_foundry_format",
    "لانجتشين_ازور_ي_يفالواتيون_كونفيرتير_ميساجيس_إلى_فاوندري_فورمات": "langchain_azure_ai.evaluation.converter.messages_to_foundry_format",
    "لانجتشين_ازور_ي_يفالواتيون_هيلبيرس_إنشاء_اناليست_سوبجراف": "langchain_azure_ai.evaluation.helpers.create_analyst_subgraph",
    "لانجتشين_ازور_ي_يفالواتيون_هيلبيرس_إنشاء_يفال_وبتيميز_سوبجراف": "langchain_azure_ai.evaluation.helpers.create_eval_optimize_subgraph",
    "لانجتشين_ازور_ي_يمبيدينجس_وبيني_ازور_AI_افتح_AI_ابي_يمبيدينجس_موديل": "langchain_azure_ai.embeddings.openai.AzureAIOpenAIApiEmbeddingsModel",
}

LANGCHAIN_AZURE_AI_CONSTS = {
    "لانجتشين_ازور_ي_اجينتس_TYPE_تشيكينج": "langchain_azure_ai.agents.TYPE_CHECKING",
    "لانجتشين_ازور_ي_اجينتس_بريبويلت_TYPE_تشيكينج": "langchain_azure_ai.agents.prebuilt.TYPE_CHECKING",
    "لانجتشين_ازور_ي_اجينتس_بريبويلت_تولس_TYPE_تشيكينج": "langchain_azure_ai.agents.prebuilt.tools.TYPE_CHECKING",
    "لانجتشين_ازور_ي_اجينتس_ميدليوار_TYPE_تشيكينج": "langchain_azure_ai.agents.middleware.TYPE_CHECKING",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_TYPE_تشيكينج": "langchain_azure_ai.agents.hosting.TYPE_CHECKING",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_USER_AGENT": "langchain_azure_ai.agents.hosting.HOSTING_USER_AGENT",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_HITL": "langchain_azure_ai.agents.hosting.HostingFeature.HITL",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_NONE": "langchain_azure_ai.agents.hosting.HostingFeature.NONE",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_ريسبونس_برانتشينج": "langchain_azure_ai.agents.hosting.HostingFeature.RESPONSE_BRANCHING",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_ريسبونسيس": "langchain_azure_ai.agents.hosting.HostingFeature.RESPONSES",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_ريسيلينت_باكجراوند": "langchain_azure_ai.agents.hosting.HostingFeature.RESILIENT_BACKGROUND",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_ستيرابل_كونفيرساتيونس": "langchain_azure_ai.agents.hosting.HostingFeature.STEERABLE_CONVERSATIONS",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_فاوندري_تشيكبوينت": "langchain_azure_ai.agents.hosting.HostingFeature.FOUNDRY_CHECKPOINT",
    "لانجتشين_ازور_ي_اجينتس_هوستينج_هوستينج_فيتور_ينفوكاتيونس": "langchain_azure_ai.agents.hosting.HostingFeature.INVOCATIONS",
    "لانجتشين_ازور_ي_تشات_موديلس_TYPE_تشيكينج": "langchain_azure_ai.chat_models.TYPE_CHECKING",
    "لانجتشين_ازور_ي_تشات_هيستوري_TYPE_تشيكينج": "langchain_azure_ai.chat_history.TYPE_CHECKING",
    "لانجتشين_ازور_ي_تشات_هيستوري_ازور_ي_ميموري_TYPE_تشيكينج": "langchain_azure_ai.chat_history.azure_ai_memory.TYPE_CHECKING",
    "لانجتشين_ازور_ي_تولس_TYPE_تشيكينج": "langchain_azure_ai.tools.TYPE_CHECKING",
    "لانجتشين_ازور_ي_تولس_بويلتين_TYPE_تشيكينج": "langchain_azure_ai.tools.builtin.TYPE_CHECKING",
    "لانجتشين_ازور_ي_دوكومينت_لوديرس_TYPE_تشيكينج": "langchain_azure_ai.document_loaders.TYPE_CHECKING",
    "لانجتشين_ازور_ي_دوكومينت_لوديرس_كونتينت_ونديرستاندينج_افتراضي_اناليزير": "langchain_azure_ai.document_loaders.content_understanding.DEFAULT_ANALYZER",
    "لانجتشين_ازور_ي_ريتريفيرس_ازور_ي_سيرتش_افتراضي_URL_سوفيكس": "langchain_azure_ai.retrievers.azure_ai_search.DEFAULT_URL_SUFFIX",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_MAX_وبلود_BATCH_SIZE": "langchain_azure_ai.vectorstores.azuresearch.MAX_UPLOAD_BATCH_SIZE",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_فيلدس_ID": "langchain_azure_ai.vectorstores.azuresearch.FIELDS_ID",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_فيلدس_كونتينت": "langchain_azure_ai.vectorstores.azuresearch.FIELDS_CONTENT",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_فيلدس_كونتينت_فيكتور": "langchain_azure_ai.vectorstores.azuresearch.FIELDS_CONTENT_VECTOR",
    "لانجتشين_ازور_ي_فيكتورستوريس_ازوريسيرتش_فيلدس_ميتاداتا": "langchain_azure_ai.vectorstores.azuresearch.FIELDS_METADATA",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_DOT_ضرب": "langchain_azure_ai.vectorstores.utils.DistanceStrategy.DOT_PRODUCT",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_MAX_INNER_ضرب": "langchain_azure_ai.vectorstores.utils.DistanceStrategy.MAX_INNER_PRODUCT",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_جاكارد": "langchain_azure_ai.vectorstores.utils.DistanceStrategy.JACCARD",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_كوسين": "langchain_azure_ai.vectorstores.utils.DistanceStrategy.COSINE",
    "لانجتشين_ازور_ي_فيكتورستوريس_وتيلس_ديستانك_ستراتيجي_يوكليدين_ديستانك": "langchain_azure_ai.vectorstores.utils.DistanceStrategy.EUCLIDEAN_DISTANCE",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_TYPE_تشيكينج": "langchain_azure_ai.callbacks.tracers.TYPE_CHECKING",
    "لانجتشين_ازور_ي_كالباكس_تراسيرس_اوتو_ينسترومينت_TYPE_تشيكينج": "langchain_azure_ai.callbacks.tracers.auto_instrument.TYPE_CHECKING",
    "لانجتشين_ازور_ي_يفالواتيون_TYPE_تشيكينج": "langchain_azure_ai.evaluation.TYPE_CHECKING",
    "لانجتشين_ازور_ي_يمبيدينجس_TYPE_تشيكينج": "langchain_azure_ai.embeddings.TYPE_CHECKING",
}

IMPORT_MODULES = ['langchain_azure_ai', 'langchain_azure_ai.agents', 'langchain_azure_ai.agents.hosting', 'langchain_azure_ai.agents.middleware', 'langchain_azure_ai.agents.prebuilt', 'langchain_azure_ai.agents.prebuilt.tools', 'langchain_azure_ai.callbacks.tracers', 'langchain_azure_ai.callbacks.tracers.auto_instrument', 'langchain_azure_ai.chat_history', 'langchain_azure_ai.chat_history.azure_ai_memory', 'langchain_azure_ai.chat_models', 'langchain_azure_ai.chat_models.anthropic', 'langchain_azure_ai.chat_models.openai', 'langchain_azure_ai.decisions.microsoft', 'langchain_azure_ai.decisions.openai', 'langchain_azure_ai.document_loaders', 'langchain_azure_ai.document_loaders.content_understanding', 'langchain_azure_ai.embeddings', 'langchain_azure_ai.embeddings.openai', 'langchain_azure_ai.evaluation', 'langchain_azure_ai.evaluation.converter', 'langchain_azure_ai.evaluation.foundry', 'langchain_azure_ai.evaluation.helpers', 'langchain_azure_ai.retrievers.azure_ai_memory_retriever', 'langchain_azure_ai.retrievers.azure_ai_search', 'langchain_azure_ai.tools', 'langchain_azure_ai.tools.builtin', 'langchain_azure_ai.vectorstores.azuresearch', 'langchain_azure_ai.vectorstores.utils']
IMPORT_CHECK = r"(?<![\w.])(?:langchain_azure_ai)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

LANGCHAIN_AZURE_AI_HELP = [
    "# langchain_azure_ai - مكتبة langchain_azure_ai للغة APL",
]

_LANGCHAIN_AZURE_AI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _langchain_azure_ai_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in LANGCHAIN_AZURE_AI_CONSTS:
        return LANGCHAIN_AZURE_AI_CONSTS[word]
    if word in LANGCHAIN_AZURE_AI_FUNCS:
        return LANGCHAIN_AZURE_AI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def LANGCHAIN_AZURE_AI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _LANGCHAIN_AZURE_AI_TOKEN.sub(_langchain_azure_ai_replace, text)
