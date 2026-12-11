"""مولّد تلقائياً — مكتبة mflux لـ APL.

مكتبة mflux للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mflux، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MFLUX_FUNCS = {
    "مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير": "mflux.release.pypi_publisher.PyPIPublisher",
    "مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير_بوبليش_إلى_بيبي": "mflux.release.pypi_publisher.PyPIPublisher.publish_to_pypi",
    "مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير_بويلد_اند_فيريفي_باكاج": "mflux.release.pypi_publisher.PyPIPublisher.build_and_verify_package",
    "مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير_فيرسيون_يكسيستس_عند_بيبي": "mflux.release.pypi_publisher.PyPIPublisher.version_exists_on_pypi",
    "مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس": "mflux.release.git_operations.GitOperations",
    "مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس_إنشاء_اند_بوش_تاج": "mflux.release.git_operations.GitOperations.create_and_push_tag",
    "مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس_تشيك_تاج_يكسيستس": "mflux.release.git_operations.GitOperations.check_tag_exists",
    "مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس_شغّل_كوماند": "mflux.release.git_operations.GitOperations.run_command",
    "مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API": "mflux.release.github_api.GitHubAPI",
    "مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_إنشاء_جيثوب_ريليس": "mflux.release.github_api.GitHubAPI.create_github_release",
    "مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_إنشاء_درافت_ريليس": "mflux.release.github_api.GitHubAPI.create_draft_release",
    "مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_بوبليش_درافت_ريليس": "mflux.release.github_api.GitHubAPI.publish_draft_release",
    "مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_تشيك_جيثوب_ريليس_يكسيستس": "mflux.release.github_api.GitHubAPI.check_github_release_exists",
    "مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_جد_ريليس": "mflux.release.github_api.GitHubAPI.find_release",
    "مفلوكس_ريليس_ريليس_سكريبت_مين": "mflux.release.release_script.main",
    "مفلوكس_ريليس_ريليس_فاليداتور_ريليس_فاليداتور": "mflux.release.release_validator.ReleaseValidator",
    "مفلوكس_ريليس_ريليس_فاليداتور_ريليس_فاليداتور_فاليدات_ريليس_ريدي": "mflux.release.release_validator.ReleaseValidator.validate_release_ready",
    "مفلوكس_ريليس_ريليس_ماناجير_ريليس_ماناجير": "mflux.release.release_manager.ReleaseManager",
    "مفلوكس_ريليس_ريليس_ماناجير_ريليس_ماناجير_إنشاء_ريليس": "mflux.release.release_manager.ReleaseManager.create_release",
    "مفلوكس_ريليس_ريليس_ماناجير_ريليس_ماناجير_درافت_نوتيس": "mflux.release.release_manager.ReleaseManager.draft_notes",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس": "mflux.release.release_notes.ReleaseNotes",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_أسقط_ريفيرتيد_أزواج": "mflux.release.release_notes.ReleaseNotes.drop_reverted_pairs",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_ريندير": "mflux.release.release_notes.ReleaseNotes.render",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_فيتش_بر": "mflux.release.release_notes.ReleaseNotes.fetch_pr",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_لاتيست_ريليس_تاج": "mflux.release.release_notes.ReleaseNotes.latest_release_tag",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_ميرجيد_بر_أرقام": "mflux.release.release_notes.ReleaseNotes.merged_pr_numbers",
    "مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_يكستراكت_ريليس_نوت": "mflux.release.release_notes.ReleaseNotes.extract_release_note",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_موديل_ينفيرينك_ستيبس": "mflux.cli.defaults.defaults.model_inference_steps",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_فيل_وتيل_فلوكس_ين_كونتيكست_فيل_وتيل": "mflux.models.flux.variants.in_context.utils.in_context_fill_util.FluxInContextFillUtil",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_فيل_وتيل_فلوكس_ين_كونتيكست_فيل_وتيل_جلب_يفيكتيف_يك_يديت_برومبت": "mflux.models.flux.variants.in_context.utils.in_context_fill_util.FluxInContextFillUtil.get_effective_ic_edit_prompt",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_فيل_وتيل_فلوكس_ين_كونتيكست_فيل_وتيل_ريسيز_فور_يك_يديت_وبتيمال_ويدث": "mflux.models.flux.variants.in_context.utils.in_context_fill_util.FluxInContextFillUtil.resize_for_ic_edit_optimal_width",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_جلب_لورا_مسار": "mflux.models.flux.variants.in_context.utils.in_context_loras.get_lora_path",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_جلب_يك_يديت_لورا_مسار": "mflux.models.flux.variants.in_context.utils.in_context_loras.get_ic_edit_lora_path",
    "مفلوكس_موديلس_فيبو_فلم_توكينيزير_قوين_2_فل_بروسيسور_قوين_2_VL_بروسيسور": "mflux.models.fibo_vlm.tokenizer.qwen2vl_processor.Qwen2VLProcessor",
    "مفلوكس_موديلس_فيبو_فلم_توكينيزير_قوين_2_فل_بروسيسور_قوين_2_VL_بروسيسور_ابلي_تشات_تيمبلات": "mflux.models.fibo_vlm.tokenizer.qwen2vl_processor.Qwen2VLProcessor.apply_chat_template",
    "مفلوكس_موديلس_فيبو_فلم_توكينيزير_قوين_2_فل_يماج_بروسيسور_قوين_2_VL_يماج_بروسيسور": "mflux.models.fibo_vlm.tokenizer.qwen2vl_image_processor.Qwen2VLImageProcessor",
    "مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل": "mflux.models.fibo_vlm.model.util.FiboVLMUtil",
    "مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل_جلب_ستروكتوريد_برومبت": "mflux.models.fibo_vlm.model.util.FiboVLMUtil.get_structured_prompt",
    "مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل_حمّل_يماج": "mflux.models.fibo_vlm.model.util.FiboVLMUtil.load_image",
    "مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل_ساف_جسون_برومبت": "mflux.models.fibo_vlm.model.util.FiboVLMUtil.save_json_prompt",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_فاي_قوين_21_فاي_إعداد_قوين_21_VAE_إعداد": "mflux.models.qwen21.model.qwen21_vae.qwen21_vae_config.Qwen21VAEConfig",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_فاي_قوين_21_فاي_إعداد_قوين_21_VAE_إعداد_ريسولف": "mflux.models.qwen21.model.qwen21_vae.qwen21_vae_config.Qwen21VAEConfig.resolve",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_إلى_لاتينت_ماسك": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.to_latent_mask",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بارس_بوكس": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.parse_bbox",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بارس_ريوريت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.parse_rewrite",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بارس_فيريفيكاتيون": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.parse_verification",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بالانسيد_جسون_سبانس": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.balanced_json_spans",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_تشات": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.chat",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_راستيريز_ماسك": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.rasterize_mask",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_ريوريت_ريكويست": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.rewrite_request",
    "مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_سمارت_ريسيز": "mflux.models.qwen.tokenizer.qwen_image_processor.smart_resize",
    "مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_قوين_يماج_بروسيسور": "mflux.models.qwen.tokenizer.qwen_image_processor.QwenImageProcessor",
    "مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_قوين_يماج_بروسيسور_بريبروسيس": "mflux.models.qwen.tokenizer.qwen_image_processor.QwenImageProcessor.preprocess",
    "مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_قوين_يماج_بروسيسور_جلب_رقم_من_يماج_باتشيس": "mflux.models.qwen.tokenizer.qwen_image_processor.QwenImageProcessor.get_number_of_image_patches",
    "مفلوكس_موديلس_كومون_بيد_ديكودير_جيما_2_جيما_2_إعداد_جيما_2_إعداد": "mflux.models.common.pid_decoder.gemma2.gemma2_config.Gemma2Config",
    "مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات": "mflux.models.common.training.statistics.statistics.Statistics",
    "مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_ألحق_باتش_قيم": "mflux.models.common.training.statistics.statistics.Statistics.append_batch_values",
    "مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_ألحق_قيم": "mflux.models.common.training.statistics.statistics.Statistics.append_values",
    "مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_ساف": "mflux.models.common.training.statistics.statistics.Statistics.save",
    "مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_فروم_سبيك": "mflux.models.common.training.statistics.statistics.Statistics.from_spec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_اضمم_وتيل_اضمم_وتيل": "mflux.models.common.training.state.zip_util.ZipUtil",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_اضمم_وتيل_اضمم_وتيل_فك_الضم": "mflux.models.common.training.state.zip_util.ZipUtil.unzip",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_اضمم_وتيل_اضمم_وتيل_يكستراكت_كل": "mflux.models.common.training.state.zip_util.ZipUtil.extract_all",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_إحصاءات_سبيك": "mflux.models.common.training.state.training_spec.StatisticsSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بلوك_مدى": "mflux.models.common.training.state.training_spec.BlockRange",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بلوك_مدى_جلب_بلوكس": "mflux.models.common.training.state.training_spec.BlockRange.get_blocks",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بيانات_سبيك": "mflux.models.common.training.state.training_spec.DataSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بيانات_سبيك_إنشاء": "mflux.models.common.training.state.training_spec.DataSpec.create",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك": "mflux.models.common.training.state.training_spec.TrainingSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك_إلى_جسون": "mflux.models.common.training.state.training_spec.TrainingSpec.to_json",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك_ريسولف": "mflux.models.common.training.state.training_spec.TrainingSpec.resolve",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك_فروم_كونف": "mflux.models.common.training.state.training_spec.TrainingSpec.from_conf",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_لوب_سبيك": "mflux.models.common.training.state.training_spec.TrainingLoopSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_تشيكبوينت_سبيك": "mflux.models.common.training.state.training_spec.CheckpointSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_لورا_تارجيت_سبيك": "mflux.models.common.training.state.training_spec.LoraTargetSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_لورا_ليرس_سبيك": "mflux.models.common.training.state.training_spec.LoraLayersSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_مونيتورينج_سبيك": "mflux.models.common.training.state.training_spec.MonitoringSpec",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_مونيتورينج_سبيك_إنشاء": "mflux.models.common.training.state.training_spec.MonitoringSpec.create",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_وبتيميزير_سبيك": "mflux.models.common.training.state.training_spec.OptimizerSpec",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون": "mflux.models.common.resolution.config_resolution.ConfigResolution",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_أساس_موديل_مفاتيح": "mflux.models.common.resolution.config_resolution.ConfigResolution.base_model_keys",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_أساس_موديل_ناميس": "mflux.models.common.resolution.config_resolution.ConfigResolution.base_model_names",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ريسولف": "mflux.models.common.resolution.config_resolution.ConfigResolution.resolve",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ريسولف_ريستريكتيد": "mflux.models.common.resolution.config_resolution.ConfigResolution.resolve_restricted",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ريسولف_مفتاح": "mflux.models.common.resolution.config_resolution.ConfigResolution.resolve_key",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ينفير_فاميلي_ميمبير": "mflux.models.common.resolution.config_resolution.ConfigResolution.infer_family_member",
    "مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_إعداد_اكتيون": "mflux.models.common.resolution.actions.ConfigAction",
    "مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_رول": "mflux.models.common.resolution.actions.Rule",
    "مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_كوانتيزاتيون_اكتيون": "mflux.models.common.resolution.actions.QuantizationAction",
    "مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_لورا_اكتيون": "mflux.models.common.resolution.actions.LoraAction",
    "مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_مسار_اكتيون": "mflux.models.common.resolution.actions.PathAction",
    "مفلوكس_موديلس_كومون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون": "mflux.models.common.resolution.quantization_resolution.QuantizationResolution",
    "مفلوكس_موديلس_كومون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون_ريسولف": "mflux.models.common.resolution.quantization_resolution.QuantizationResolution.resolve",
    "مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون": "mflux.models.common.resolution.lora_resolution.LoraResolution",
    "مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_جلب_ريجيستري": "mflux.models.common.resolution.lora_resolution.LoraResolution.get_registry",
    "مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ديسكوفير_فيليس": "mflux.models.common.resolution.lora_resolution.LoraResolution.discover_files",
    "مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ريسولف": "mflux.models.common.resolution.lora_resolution.LoraResolution.resolve",
    "مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ريسولف_باثس": "mflux.models.common.resolution.lora_resolution.LoraResolution.resolve_paths",
    "مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ريسولف_سكاليس": "mflux.models.common.resolution.lora_resolution.LoraResolution.resolve_scales",
    "مفلوكس_موديلس_كومون_ريسولوتيون_مسار_ريسولوتيون_مسار_ريسولوتيون": "mflux.models.common.resolution.path_resolution.PathResolution",
    "مفلوكس_موديلس_كومون_ريسولوتيون_مسار_ريسولوتيون_مسار_ريسولوتيون_ريسولف": "mflux.models.common.resolution.path_resolution.PathResolution.resolve",
    "مفلوكس_موديلس_كومون_ريسولوتيون_موديل_ريفيسيونس_موديل_ريفيسيونس": "mflux.models.common.resolution.model_revisions.ModelRevisions",
    "مفلوكس_موديلس_كومون_ريسولوتيون_موديل_ريفيسيونس_موديل_ريفيسيونس_جلب": "mflux.models.common.resolution.model_revisions.ModelRevisions.get",
    "مفلوكس_موديلس_كومون_كفج_نهاية_كفج_نهاية_كفج_نهاية": "mflux.models.common.cfg_end.cfg_end.CfgEnd",
    "مفلوكس_موديلس_كومون_كفج_نهاية_كفج_نهاية_كفج_نهاية_جينيراتيون_باراميتيرس": "mflux.models.common.cfg_end.cfg_end.CfgEnd.generation_parameters",
    "مفلوكس_موديلس_كومون_كفج_نهاية_كفج_نهاية_كفج_نهاية_كوتوف": "mflux.models.common.cfg_end.cfg_end.CfgEnd.cutoff",
    "مفلوكس_موديلس_كومون_كلي_لورا_ليبراري_مين": "mflux.models.common.cli.lora_library.main",
    "مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا": "mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata",
    "مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا_الفا": "mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata.alpha",
    "مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا_كونفيجس": "mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata.configs",
    "مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_ريندير_لينس_تشات": "mflux.models.lens.model.text_encoder.lens_prompt_template.render_lens_chat",
    "مفلوكس_وتيلس_ابل_سيليكون_ابل_سيليكون_وتيل": "mflux.utils.apple_silicon.AppleSiliconUtil",
    "مفلوكس_وتيلس_ابل_سيليكون_ابل_سيليكون_وتيل_هل_م_1_ور_م_2": "mflux.utils.apple_silicon.AppleSiliconUtil.is_m1_or_m2",
    "مفلوكس_وتيلس_برومبت_وتيل_برومبت_وتيل": "mflux.utils.prompt_util.PromptUtil",
    "مفلوكس_وتيلس_برومبت_وتيل_برومبت_وتيل_اقرأ_برومبت": "mflux.utils.prompt_util.PromptUtil.read_prompt",
    "مفلوكس_وتيلس_برومبت_وتيل_برومبت_وتيل_اقرأ_نيجاتيف_برومبت": "mflux.utils.prompt_util.PromptUtil.read_negative_prompt",
    "مفلوكس_وتيلس_بوكس_قيم_ابسولوت_بوكس_قيم": "mflux.utils.box_values.AbsoluteBoxValues",
    "مفلوكس_وتيلس_بوكس_قيم_بوكس_قيم": "mflux.utils.box_values.BoxValues",
    "مفلوكس_وتيلس_بوكس_قيم_بوكس_قيم_بارس": "mflux.utils.box_values.BoxValues.parse",
    "مفلوكس_وتيلس_بوكس_قيم_بوكس_قيم_نورماليز_إلى_ديمينسيونس": "mflux.utils.box_values.BoxValues.normalize_to_dimensions",
    "مفلوكس_وتيلس_بوكس_قيم_بوكس_قيمة_خطأ": "mflux.utils.box_values.BoxValueError",
    "مفلوكس_وتيلس_تسجيل_وتيل_تسجيل_وتيل": "mflux.utils.logging_util.LoggingUtil",
    "مفلوكس_وتيلس_تسجيل_وتيل_تسجيل_وتيل_كونفيجور_تسجيل": "mflux.utils.logging_util.LoggingUtil.configure_logging",
    "مفلوكس_وتيلس_ديمينسيون_ريسولفير_ديمينسيون_ريسولفير": "mflux.utils.dimension_resolver.DimensionResolver",
    "مفلوكس_وتيلس_ديمينسيون_ريسولفير_ديمينسيون_ريسولفير_ريسولف": "mflux.utils.dimension_resolver.DimensionResolver.resolve",
    "مفلوكس_وتيلس_سكال_عامل_سكال_عامل": "mflux.utils.scale_factor.ScaleFactor",
    "مفلوكس_وتيلس_سكال_عامل_سكال_عامل_بارس": "mflux.utils.scale_factor.ScaleFactor.parse",
    "مفلوكس_وتيلس_سكال_عامل_سكال_عامل_جلب_سكاليد_قيمة": "mflux.utils.scale_factor.ScaleFactor.get_scaled_value",
    "مفلوكس_وتيلس_فيرسيون_وتيل_فيرسيون_وتيل": "mflux.utils.version_util.VersionUtil",
    "مفلوكس_وتيلس_فيرسيون_وتيل_فيرسيون_وتيل_جلب_مفلوكس_فيرسيون": "mflux.utils.version_util.VersionUtil.get_mflux_version",
    "مفلوكس_وتيلس_لورا_ليبراري_وتيل_لورا_ليبراري_وتيل": "mflux.utils.lora_library_util.LoraLibraryUtil",
    "مفلوكس_وتيلس_لورا_ليبراري_وتيل_لورا_ليبراري_وتيل_قائمة_لوراس": "mflux.utils.lora_library_util.LoraLibraryUtil.list_loras",
    "مفلوكس_وتيلس_لورا_ليبراري_وتيل_لورا_ليبراري_وتيل_يبيلوج": "mflux.utils.lora_library_util.LoraLibraryUtil.epilog",
    "مفلوكس_وتيلس_معلومات_وتيل_معلومات_وتيل": "mflux.utils.info_util.InfoUtil",
    "مفلوكس_وتيلس_معلومات_وتيل_معلومات_وتيل_فورمات_ميتاداتا": "mflux.utils.info_util.InfoUtil.format_metadata",
    "مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير": "mflux.utils.metadata_builder.MetadataBuilder",
    "مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير_بويلد_كسمب_باكيت": "mflux.utils.metadata_builder.MetadataBuilder.build_xmp_packet",
    "مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير_بويلد_يبتك_بيناري": "mflux.utils.metadata_builder.MetadataBuilder.build_iptc_binary",
    "مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير_يمبيد_ميتاداتا": "mflux.utils.metadata_builder.MetadataBuilder.embed_metadata",
    "مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير": "mflux.utils.metadata_reader.MetadataReader",
    "مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير_اقرأ_كسمب_ميتاداتا": "mflux.utils.metadata_reader.MetadataReader.read_xmp_metadata",
    "مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير_اقرأ_كل_ميتاداتا": "mflux.utils.metadata_reader.MetadataReader.read_all_metadata",
    "مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير_اقرأ_يكسيف_ميتاداتا": "mflux.utils.metadata_reader.MetadataReader.read_exif_metadata",
    "مفلوكس_وتيلس_يكسيبتيونس_M_فلوكس_استثناء": "mflux.utils.exceptions.MFluxException",
    "مفلوكس_وتيلس_يكسيبتيونس_M_فلوكس_وسير_استثناء": "mflux.utils.exceptions.MFluxUserException",
    "مفلوكس_وتيلس_يكسيبتيونس_إيقاف_ترينينج_استثناء": "mflux.utils.exceptions.StopTrainingException",
    "مفلوكس_وتيلس_يكسيبتيونس_إيقاف_يماج_جينيراتيون_استثناء": "mflux.utils.exceptions.StopImageGenerationException",
    "مفلوكس_وتيلس_يكسيبتيونس_برومبت_ملف_اقرأ_خطأ": "mflux.utils.exceptions.PromptFileReadError",
    "مفلوكس_وتيلس_يكسيبتيونس_ريفيرينك_فس_اوتبوت_يماج_خطأ": "mflux.utils.exceptions.ReferenceVsOutputImageError",
    "مفلوكس_وتيلس_يكسيبتيونس_كوماند_يكسيكوتيون_خطأ": "mflux.utils.exceptions.CommandExecutionError",
    "مفلوكس_وتيلس_يكسيبتيونس_موديل_إعداد_خطأ": "mflux.utils.exceptions.ModelConfigError",
    "مفلوكس_وتيلس_يكسيبتيونس_ميتاداتا_يمبيد_استثناء": "mflux.utils.exceptions.MetadataEmbedException",
    "مفلوكس_وتيلس_يكسيبتيونس_يماج_سافينج_استثناء": "mflux.utils.exceptions.ImageSavingException",
    "مفلوكس_وتيلس_يكسيبتيونس_ينفاليد_أساس_موديل": "mflux.utils.exceptions.InvalidBaseModel",
    "مفلوكس_وتيلس_يكسيف_ورينتاتيون_افتح_ورينتيد": "mflux.utils.exif_orientation.open_oriented",
    "مفلوكس_وتيلس_يكسيف_ورينتاتيون_ورينتيد_حجم": "mflux.utils.exif_orientation.oriented_size",
    "مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار": "mflux.utils.image_compare.ImageCompare",
    "مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_تشيك_يماجيس_أغلق_يناوغ": "mflux.utils.image_compare.ImageCompare.check_images_close_enough",
    "مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_كومبار_يماجيس": "mflux.utils.image_compare.ImageCompare.compare_images",
}

MFLUX_CONSTS = {
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_IMAGE_سترينجث": "mflux.cli.defaults.defaults.IMAGE_STRENGTH",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_UNION_كونترولنيت_سترينجث": "mflux.cli.defaults.defaults.UNION_CONTROLNET_STRENGTH",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_WIDTH": "mflux.cli.defaults.defaults.WIDTH",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_افتراضي_DEPTH_جويدانك": "mflux.cli.defaults.defaults.DEFAULT_DEPTH_GUIDANCE",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_افتراضي_DEV_FILL_جويدانك": "mflux.cli.defaults.defaults.DEFAULT_DEV_FILL_GUIDANCE",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_افتراضي_ينفيرينك_STEPS": "mflux.cli.defaults.defaults.DEFAULT_INFERENCE_STEPS",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_باتيري_بيرسينتاج_STOP_LIMIT": "mflux.cli.defaults.defaults.BATTERY_PERCENTAGE_STOP_LIMIT",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_جويدانك_SCALE": "mflux.cli.defaults.defaults.GUIDANCE_SCALE",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_جويدانك_SCALE_كونتيكست": "mflux.cli.defaults.defaults.GUIDANCE_SCALE_KONTEXT",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_ديمينسيون_STEP_بيكسيلس": "mflux.cli.defaults.defaults.DIMENSION_STEP_PIXELS",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_كونترولنيت_سترينجث": "mflux.cli.defaults.defaults.CONTROLNET_STRENGTH",
    "مفلوكس_كلي_ديفاولتس_ديفاولتس_هيغت": "mflux.cli.defaults.defaults.HEIGHT",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_IC_EDIT_LORA_REPO_ID": "mflux.models.flux.variants.in_context.utils.in_context_loras.IC_EDIT_LORA_REPO_ID",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_IC_EDIT_LORA_SCALE": "mflux.models.flux.variants.in_context.utils.in_context_loras.IC_EDIT_LORA_SCALE",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_IC_EDIT_LORA_فيلينام": "mflux.models.flux.variants.in_context.utils.in_context_loras.IC_EDIT_LORA_FILENAME",
    "مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_LORA_REPO_ID": "mflux.models.flux.variants.in_context.utils.in_context_loras.LORA_REPO_ID",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_جراوندينج_برومبت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.GROUNDING_PROMPT",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_ريوريت_برومبت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.REWRITE_PROMPT",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_فيريفي_برومبت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.VERIFY_PROMPT",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_جراوندينج_برومبت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.GROUNDING_PROMPT",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_ريوريت_برومبت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.REWRITE_PROMPT",
    "مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_فيريفي_برومبت": "mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.VERIFY_PROMPT",
    "مفلوكس_موديلس_كومون_بيد_ديكودير_كابتيون_ينكودير_كونستانتس_CHI_برومبت": "mflux.models.common.pid_decoder.caption_encoder_constants.CHI_PROMPT",
    "مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_FILE_NAME_RUN_مانيفيست": "mflux.models.common.training.state.training_spec.TRAINING_FILE_NAME_RUN_MANIFEST",
    "مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_TYPE_تشيكينج": "mflux.models.common.resolution.config_resolution.TYPE_CHECKING",
    "مفلوكس_موديلس_كومون_ريسولوتيون_مسار_ريسولوتيون_HF_HUB_CACHE": "mflux.models.common.resolution.path_resolution.HF_HUB_CACHE",
    "مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا_ميتاداتا_KEY": "mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata.METADATA_KEY",
    "مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_LENS_MAX_توكينس": "mflux.models.lens.model.text_encoder.lens_prompt_template.LENS_MAX_TOKENS",
    "مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_LENS_PAD_TOKEN_ID": "mflux.models.lens.model.text_encoder.lens_prompt_template.LENS_PAD_TOKEN_ID",
    "مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_LENS_TXT_وفسيت": "mflux.models.lens.model.text_encoder.lens_prompt_template.LENS_TXT_OFFSET",
    "مفلوكس_وتيلس_سكال_عامل_ديمينسيون_STEP_بيكسيلس": "mflux.utils.scale_factor.DIMENSION_STEP_PIXELS",
    "مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_ENV_ميسماتش_ثريشولد": "mflux.utils.image_compare.ImageCompare.ENV_MISMATCH_THRESHOLD",
    "مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_افتراضي_ميسماتش_ثريشولد": "mflux.utils.image_compare.ImageCompare.DEFAULT_MISMATCH_THRESHOLD",
}

IMPORT_MODULES = ['mflux', 'mflux.cli.defaults.defaults', 'mflux.models.common.cfg_end.cfg_end', 'mflux.models.common.cli.lora_library', 'mflux.models.common.lora.mapping.peft_lora_metadata', 'mflux.models.common.pid_decoder.caption_encoder_constants', 'mflux.models.common.pid_decoder.gemma2.gemma2_config', 'mflux.models.common.resolution.actions', 'mflux.models.common.resolution.config_resolution', 'mflux.models.common.resolution.lora_resolution', 'mflux.models.common.resolution.model_revisions', 'mflux.models.common.resolution.path_resolution', 'mflux.models.common.resolution.quantization_resolution', 'mflux.models.common.training.state.training_spec', 'mflux.models.common.training.state.zip_util', 'mflux.models.common.training.statistics.statistics', 'mflux.models.fibo_vlm.model.util', 'mflux.models.fibo_vlm.tokenizer.qwen2vl_image_processor', 'mflux.models.fibo_vlm.tokenizer.qwen2vl_processor', 'mflux.models.flux.variants.in_context.utils.in_context_fill_util', 'mflux.models.flux.variants.in_context.utils.in_context_loras', 'mflux.models.lens.model.text_encoder.lens_prompt_template', 'mflux.models.qwen.tokenizer.qwen_image_processor', 'mflux.models.qwen21.model.qwen21_text_encoder.grounding', 'mflux.models.qwen21.model.qwen21_vae.qwen21_vae_config', 'mflux.release.git_operations', 'mflux.release.github_api', 'mflux.release.pypi_publisher', 'mflux.release.release_manager', 'mflux.release.release_notes', 'mflux.release.release_script', 'mflux.release.release_validator', 'mflux.utils.apple_silicon', 'mflux.utils.box_values', 'mflux.utils.dimension_resolver', 'mflux.utils.exceptions', 'mflux.utils.exif_orientation', 'mflux.utils.image_compare', 'mflux.utils.info_util', 'mflux.utils.logging_util', 'mflux.utils.lora_library_util', 'mflux.utils.metadata_builder', 'mflux.utils.metadata_reader', 'mflux.utils.prompt_util', 'mflux.utils.scale_factor', 'mflux.utils.version_util']
IMPORT_CHECK = r"(?<![\w.])(?:mflux)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MFLUX_HELP = [
    "# mflux - مكتبة mflux للغة APL",
]

_MFLUX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mflux_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MFLUX_CONSTS:
        return MFLUX_CONSTS[word]
    if word in MFLUX_FUNCS:
        return MFLUX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MFLUX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MFLUX_TOKEN.sub(_mflux_replace, text)
