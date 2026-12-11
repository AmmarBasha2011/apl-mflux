# مكتبة mflux للغة APL

مكتبة mflux للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `mflux`.

## التثبيت

```
عمار مكتبة تحميل mflux
```

أو من داخل مشروعك:

```apl
استورد mflux
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `mflux`، فلازم تكون متسطبة:

```
pip install mflux
```

## الكلمات اللي بتضيفها

**193 عنصراً عربياً** (الدوال: 160، الثوابت: 33).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير` | `mflux.release.pypi_publisher.PyPIPublisher` | دالة |
| `مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير_بوبليش_إلى_بيبي` | `mflux.release.pypi_publisher.PyPIPublisher.publish_to_pypi` | دالة |
| `مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير_بويلد_اند_فيريفي_باكاج` | `mflux.release.pypi_publisher.PyPIPublisher.build_and_verify_package` | دالة |
| `مفلوكس_ريليس_بيبي_بوبليشير_بي_PI_بوبليشير_فيرسيون_يكسيستس_عند_بيبي` | `mflux.release.pypi_publisher.PyPIPublisher.version_exists_on_pypi` | دالة |
| `مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس` | `mflux.release.git_operations.GitOperations` | دالة |
| `مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس_إنشاء_اند_بوش_تاج` | `mflux.release.git_operations.GitOperations.create_and_push_tag` | دالة |
| `مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس_تشيك_تاج_يكسيستس` | `mflux.release.git_operations.GitOperations.check_tag_exists` | دالة |
| `مفلوكس_ريليس_جيت_وبيراتيونس_جيت_وبيراتيونس_شغّل_كوماند` | `mflux.release.git_operations.GitOperations.run_command` | دالة |
| `مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API` | `mflux.release.github_api.GitHubAPI` | دالة |
| `مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_إنشاء_جيثوب_ريليس` | `mflux.release.github_api.GitHubAPI.create_github_release` | دالة |
| `مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_إنشاء_درافت_ريليس` | `mflux.release.github_api.GitHubAPI.create_draft_release` | دالة |
| `مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_بوبليش_درافت_ريليس` | `mflux.release.github_api.GitHubAPI.publish_draft_release` | دالة |
| `مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_تشيك_جيثوب_ريليس_يكسيستس` | `mflux.release.github_api.GitHubAPI.check_github_release_exists` | دالة |
| `مفلوكس_ريليس_جيثوب_ابي_جيت_هوب_API_جد_ريليس` | `mflux.release.github_api.GitHubAPI.find_release` | دالة |
| `مفلوكس_ريليس_ريليس_سكريبت_مين` | `mflux.release.release_script.main` | دالة |
| `مفلوكس_ريليس_ريليس_فاليداتور_ريليس_فاليداتور` | `mflux.release.release_validator.ReleaseValidator` | دالة |
| `مفلوكس_ريليس_ريليس_فاليداتور_ريليس_فاليداتور_فاليدات_ريليس_ريدي` | `mflux.release.release_validator.ReleaseValidator.validate_release_ready` | دالة |
| `مفلوكس_ريليس_ريليس_ماناجير_ريليس_ماناجير` | `mflux.release.release_manager.ReleaseManager` | دالة |
| `مفلوكس_ريليس_ريليس_ماناجير_ريليس_ماناجير_إنشاء_ريليس` | `mflux.release.release_manager.ReleaseManager.create_release` | دالة |
| `مفلوكس_ريليس_ريليس_ماناجير_ريليس_ماناجير_درافت_نوتيس` | `mflux.release.release_manager.ReleaseManager.draft_notes` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس` | `mflux.release.release_notes.ReleaseNotes` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_أسقط_ريفيرتيد_أزواج` | `mflux.release.release_notes.ReleaseNotes.drop_reverted_pairs` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_ريندير` | `mflux.release.release_notes.ReleaseNotes.render` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_فيتش_بر` | `mflux.release.release_notes.ReleaseNotes.fetch_pr` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_لاتيست_ريليس_تاج` | `mflux.release.release_notes.ReleaseNotes.latest_release_tag` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_ميرجيد_بر_أرقام` | `mflux.release.release_notes.ReleaseNotes.merged_pr_numbers` | دالة |
| `مفلوكس_ريليس_ريليس_نوتيس_ريليس_نوتيس_يكستراكت_ريليس_نوت` | `mflux.release.release_notes.ReleaseNotes.extract_release_note` | دالة |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_موديل_ينفيرينك_ستيبس` | `mflux.cli.defaults.defaults.model_inference_steps` | دالة |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_فيل_وتيل_فلوكس_ين_كونتيكست_فيل_وتيل` | `mflux.models.flux.variants.in_context.utils.in_context_fill_util.FluxInContextFillUtil` | دالة |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_فيل_وتيل_فلوكس_ين_كونتيكست_فيل_وتيل_جلب_يفيكتيف_يك_يديت_برومبت` | `mflux.models.flux.variants.in_context.utils.in_context_fill_util.FluxInContextFillUtil.get_effective_ic_edit_prompt` | دالة |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_فيل_وتيل_فلوكس_ين_كونتيكست_فيل_وتيل_ريسيز_فور_يك_يديت_وبتيمال_ويدث` | `mflux.models.flux.variants.in_context.utils.in_context_fill_util.FluxInContextFillUtil.resize_for_ic_edit_optimal_width` | دالة |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_جلب_لورا_مسار` | `mflux.models.flux.variants.in_context.utils.in_context_loras.get_lora_path` | دالة |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_جلب_يك_يديت_لورا_مسار` | `mflux.models.flux.variants.in_context.utils.in_context_loras.get_ic_edit_lora_path` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_توكينيزير_قوين_2_فل_بروسيسور_قوين_2_VL_بروسيسور` | `mflux.models.fibo_vlm.tokenizer.qwen2vl_processor.Qwen2VLProcessor` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_توكينيزير_قوين_2_فل_بروسيسور_قوين_2_VL_بروسيسور_ابلي_تشات_تيمبلات` | `mflux.models.fibo_vlm.tokenizer.qwen2vl_processor.Qwen2VLProcessor.apply_chat_template` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_توكينيزير_قوين_2_فل_يماج_بروسيسور_قوين_2_VL_يماج_بروسيسور` | `mflux.models.fibo_vlm.tokenizer.qwen2vl_image_processor.Qwen2VLImageProcessor` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل` | `mflux.models.fibo_vlm.model.util.FiboVLMUtil` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل_جلب_ستروكتوريد_برومبت` | `mflux.models.fibo_vlm.model.util.FiboVLMUtil.get_structured_prompt` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل_حمّل_يماج` | `mflux.models.fibo_vlm.model.util.FiboVLMUtil.load_image` | دالة |
| `مفلوكس_موديلس_فيبو_فلم_موديل_وتيل_فيبو_VLM_وتيل_ساف_جسون_برومبت` | `mflux.models.fibo_vlm.model.util.FiboVLMUtil.save_json_prompt` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_فاي_قوين_21_فاي_إعداد_قوين_21_VAE_إعداد` | `mflux.models.qwen21.model.qwen21_vae.qwen21_vae_config.Qwen21VAEConfig` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_فاي_قوين_21_فاي_إعداد_قوين_21_VAE_إعداد_ريسولف` | `mflux.models.qwen21.model.qwen21_vae.qwen21_vae_config.Qwen21VAEConfig.resolve` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_إلى_لاتينت_ماسك` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.to_latent_mask` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بارس_بوكس` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.parse_bbox` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بارس_ريوريت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.parse_rewrite` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بارس_فيريفيكاتيون` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.parse_verification` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_بالانسيد_جسون_سبانس` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.balanced_json_spans` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_تشات` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.chat` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_راستيريز_ماسك` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.rasterize_mask` | دالة |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_ريوريت_ريكويست` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.rewrite_request` | دالة |
| `مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_سمارت_ريسيز` | `mflux.models.qwen.tokenizer.qwen_image_processor.smart_resize` | دالة |
| `مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_قوين_يماج_بروسيسور` | `mflux.models.qwen.tokenizer.qwen_image_processor.QwenImageProcessor` | دالة |
| `مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_قوين_يماج_بروسيسور_بريبروسيس` | `mflux.models.qwen.tokenizer.qwen_image_processor.QwenImageProcessor.preprocess` | دالة |
| `مفلوكس_موديلس_قوين_توكينيزير_قوين_يماج_بروسيسور_قوين_يماج_بروسيسور_جلب_رقم_من_يماج_باتشيس` | `mflux.models.qwen.tokenizer.qwen_image_processor.QwenImageProcessor.get_number_of_image_patches` | دالة |
| `مفلوكس_موديلس_كومون_بيد_ديكودير_جيما_2_جيما_2_إعداد_جيما_2_إعداد` | `mflux.models.common.pid_decoder.gemma2.gemma2_config.Gemma2Config` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات` | `mflux.models.common.training.statistics.statistics.Statistics` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_ألحق_باتش_قيم` | `mflux.models.common.training.statistics.statistics.Statistics.append_batch_values` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_ألحق_قيم` | `mflux.models.common.training.statistics.statistics.Statistics.append_values` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_ساف` | `mflux.models.common.training.statistics.statistics.Statistics.save` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_إحصاءات_إحصاءات_إحصاءات_فروم_سبيك` | `mflux.models.common.training.statistics.statistics.Statistics.from_spec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_اضمم_وتيل_اضمم_وتيل` | `mflux.models.common.training.state.zip_util.ZipUtil` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_اضمم_وتيل_اضمم_وتيل_فك_الضم` | `mflux.models.common.training.state.zip_util.ZipUtil.unzip` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_اضمم_وتيل_اضمم_وتيل_يكستراكت_كل` | `mflux.models.common.training.state.zip_util.ZipUtil.extract_all` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_إحصاءات_سبيك` | `mflux.models.common.training.state.training_spec.StatisticsSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بلوك_مدى` | `mflux.models.common.training.state.training_spec.BlockRange` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بلوك_مدى_جلب_بلوكس` | `mflux.models.common.training.state.training_spec.BlockRange.get_blocks` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بيانات_سبيك` | `mflux.models.common.training.state.training_spec.DataSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_بيانات_سبيك_إنشاء` | `mflux.models.common.training.state.training_spec.DataSpec.create` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك` | `mflux.models.common.training.state.training_spec.TrainingSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك_إلى_جسون` | `mflux.models.common.training.state.training_spec.TrainingSpec.to_json` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك_ريسولف` | `mflux.models.common.training.state.training_spec.TrainingSpec.resolve` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_سبيك_فروم_كونف` | `mflux.models.common.training.state.training_spec.TrainingSpec.from_conf` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_لوب_سبيك` | `mflux.models.common.training.state.training_spec.TrainingLoopSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_تشيكبوينت_سبيك` | `mflux.models.common.training.state.training_spec.CheckpointSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_لورا_تارجيت_سبيك` | `mflux.models.common.training.state.training_spec.LoraTargetSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_لورا_ليرس_سبيك` | `mflux.models.common.training.state.training_spec.LoraLayersSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_مونيتورينج_سبيك` | `mflux.models.common.training.state.training_spec.MonitoringSpec` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_مونيتورينج_سبيك_إنشاء` | `mflux.models.common.training.state.training_spec.MonitoringSpec.create` | دالة |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_وبتيميزير_سبيك` | `mflux.models.common.training.state.training_spec.OptimizerSpec` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون` | `mflux.models.common.resolution.config_resolution.ConfigResolution` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_أساس_موديل_مفاتيح` | `mflux.models.common.resolution.config_resolution.ConfigResolution.base_model_keys` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_أساس_موديل_ناميس` | `mflux.models.common.resolution.config_resolution.ConfigResolution.base_model_names` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ريسولف` | `mflux.models.common.resolution.config_resolution.ConfigResolution.resolve` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ريسولف_ريستريكتيد` | `mflux.models.common.resolution.config_resolution.ConfigResolution.resolve_restricted` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ريسولف_مفتاح` | `mflux.models.common.resolution.config_resolution.ConfigResolution.resolve_key` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_إعداد_ريسولوتيون_ينفير_فاميلي_ميمبير` | `mflux.models.common.resolution.config_resolution.ConfigResolution.infer_family_member` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_إعداد_اكتيون` | `mflux.models.common.resolution.actions.ConfigAction` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_رول` | `mflux.models.common.resolution.actions.Rule` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_كوانتيزاتيون_اكتيون` | `mflux.models.common.resolution.actions.QuantizationAction` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_لورا_اكتيون` | `mflux.models.common.resolution.actions.LoraAction` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_اكتيونس_مسار_اكتيون` | `mflux.models.common.resolution.actions.PathAction` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون` | `mflux.models.common.resolution.quantization_resolution.QuantizationResolution` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون_كوانتيزاتيون_ريسولوتيون_ريسولف` | `mflux.models.common.resolution.quantization_resolution.QuantizationResolution.resolve` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون` | `mflux.models.common.resolution.lora_resolution.LoraResolution` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_جلب_ريجيستري` | `mflux.models.common.resolution.lora_resolution.LoraResolution.get_registry` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ديسكوفير_فيليس` | `mflux.models.common.resolution.lora_resolution.LoraResolution.discover_files` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ريسولف` | `mflux.models.common.resolution.lora_resolution.LoraResolution.resolve` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ريسولف_باثس` | `mflux.models.common.resolution.lora_resolution.LoraResolution.resolve_paths` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_لورا_ريسولوتيون_لورا_ريسولوتيون_ريسولف_سكاليس` | `mflux.models.common.resolution.lora_resolution.LoraResolution.resolve_scales` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_مسار_ريسولوتيون_مسار_ريسولوتيون` | `mflux.models.common.resolution.path_resolution.PathResolution` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_مسار_ريسولوتيون_مسار_ريسولوتيون_ريسولف` | `mflux.models.common.resolution.path_resolution.PathResolution.resolve` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_موديل_ريفيسيونس_موديل_ريفيسيونس` | `mflux.models.common.resolution.model_revisions.ModelRevisions` | دالة |
| `مفلوكس_موديلس_كومون_ريسولوتيون_موديل_ريفيسيونس_موديل_ريفيسيونس_جلب` | `mflux.models.common.resolution.model_revisions.ModelRevisions.get` | دالة |
| `مفلوكس_موديلس_كومون_كفج_نهاية_كفج_نهاية_كفج_نهاية` | `mflux.models.common.cfg_end.cfg_end.CfgEnd` | دالة |
| `مفلوكس_موديلس_كومون_كفج_نهاية_كفج_نهاية_كفج_نهاية_جينيراتيون_باراميتيرس` | `mflux.models.common.cfg_end.cfg_end.CfgEnd.generation_parameters` | دالة |
| `مفلوكس_موديلس_كومون_كفج_نهاية_كفج_نهاية_كفج_نهاية_كوتوف` | `mflux.models.common.cfg_end.cfg_end.CfgEnd.cutoff` | دالة |
| `مفلوكس_موديلس_كومون_كلي_لورا_ليبراري_مين` | `mflux.models.common.cli.lora_library.main` | دالة |
| `مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا` | `mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata` | دالة |
| `مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا_الفا` | `mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata.alpha` | دالة |
| `مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا_كونفيجس` | `mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata.configs` | دالة |
| `مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_ريندير_لينس_تشات` | `mflux.models.lens.model.text_encoder.lens_prompt_template.render_lens_chat` | دالة |
| `مفلوكس_وتيلس_ابل_سيليكون_ابل_سيليكون_وتيل` | `mflux.utils.apple_silicon.AppleSiliconUtil` | دالة |
| `مفلوكس_وتيلس_ابل_سيليكون_ابل_سيليكون_وتيل_هل_م_1_ور_م_2` | `mflux.utils.apple_silicon.AppleSiliconUtil.is_m1_or_m2` | دالة |
| `مفلوكس_وتيلس_برومبت_وتيل_برومبت_وتيل` | `mflux.utils.prompt_util.PromptUtil` | دالة |
| `مفلوكس_وتيلس_برومبت_وتيل_برومبت_وتيل_اقرأ_برومبت` | `mflux.utils.prompt_util.PromptUtil.read_prompt` | دالة |
| `مفلوكس_وتيلس_برومبت_وتيل_برومبت_وتيل_اقرأ_نيجاتيف_برومبت` | `mflux.utils.prompt_util.PromptUtil.read_negative_prompt` | دالة |
| `مفلوكس_وتيلس_بوكس_قيم_ابسولوت_بوكس_قيم` | `mflux.utils.box_values.AbsoluteBoxValues` | دالة |
| `مفلوكس_وتيلس_بوكس_قيم_بوكس_قيم` | `mflux.utils.box_values.BoxValues` | دالة |
| `مفلوكس_وتيلس_بوكس_قيم_بوكس_قيم_بارس` | `mflux.utils.box_values.BoxValues.parse` | دالة |
| `مفلوكس_وتيلس_بوكس_قيم_بوكس_قيم_نورماليز_إلى_ديمينسيونس` | `mflux.utils.box_values.BoxValues.normalize_to_dimensions` | دالة |
| `مفلوكس_وتيلس_بوكس_قيم_بوكس_قيمة_خطأ` | `mflux.utils.box_values.BoxValueError` | دالة |
| `مفلوكس_وتيلس_تسجيل_وتيل_تسجيل_وتيل` | `mflux.utils.logging_util.LoggingUtil` | دالة |
| `مفلوكس_وتيلس_تسجيل_وتيل_تسجيل_وتيل_كونفيجور_تسجيل` | `mflux.utils.logging_util.LoggingUtil.configure_logging` | دالة |
| `مفلوكس_وتيلس_ديمينسيون_ريسولفير_ديمينسيون_ريسولفير` | `mflux.utils.dimension_resolver.DimensionResolver` | دالة |
| `مفلوكس_وتيلس_ديمينسيون_ريسولفير_ديمينسيون_ريسولفير_ريسولف` | `mflux.utils.dimension_resolver.DimensionResolver.resolve` | دالة |
| `مفلوكس_وتيلس_سكال_عامل_سكال_عامل` | `mflux.utils.scale_factor.ScaleFactor` | دالة |
| `مفلوكس_وتيلس_سكال_عامل_سكال_عامل_بارس` | `mflux.utils.scale_factor.ScaleFactor.parse` | دالة |
| `مفلوكس_وتيلس_سكال_عامل_سكال_عامل_جلب_سكاليد_قيمة` | `mflux.utils.scale_factor.ScaleFactor.get_scaled_value` | دالة |
| `مفلوكس_وتيلس_فيرسيون_وتيل_فيرسيون_وتيل` | `mflux.utils.version_util.VersionUtil` | دالة |
| `مفلوكس_وتيلس_فيرسيون_وتيل_فيرسيون_وتيل_جلب_مفلوكس_فيرسيون` | `mflux.utils.version_util.VersionUtil.get_mflux_version` | دالة |
| `مفلوكس_وتيلس_لورا_ليبراري_وتيل_لورا_ليبراري_وتيل` | `mflux.utils.lora_library_util.LoraLibraryUtil` | دالة |
| `مفلوكس_وتيلس_لورا_ليبراري_وتيل_لورا_ليبراري_وتيل_قائمة_لوراس` | `mflux.utils.lora_library_util.LoraLibraryUtil.list_loras` | دالة |
| `مفلوكس_وتيلس_لورا_ليبراري_وتيل_لورا_ليبراري_وتيل_يبيلوج` | `mflux.utils.lora_library_util.LoraLibraryUtil.epilog` | دالة |
| `مفلوكس_وتيلس_معلومات_وتيل_معلومات_وتيل` | `mflux.utils.info_util.InfoUtil` | دالة |
| `مفلوكس_وتيلس_معلومات_وتيل_معلومات_وتيل_فورمات_ميتاداتا` | `mflux.utils.info_util.InfoUtil.format_metadata` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير` | `mflux.utils.metadata_builder.MetadataBuilder` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير_بويلد_كسمب_باكيت` | `mflux.utils.metadata_builder.MetadataBuilder.build_xmp_packet` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير_بويلد_يبتك_بيناري` | `mflux.utils.metadata_builder.MetadataBuilder.build_iptc_binary` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_بويلدير_ميتاداتا_بويلدير_يمبيد_ميتاداتا` | `mflux.utils.metadata_builder.MetadataBuilder.embed_metadata` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير` | `mflux.utils.metadata_reader.MetadataReader` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير_اقرأ_كسمب_ميتاداتا` | `mflux.utils.metadata_reader.MetadataReader.read_xmp_metadata` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير_اقرأ_كل_ميتاداتا` | `mflux.utils.metadata_reader.MetadataReader.read_all_metadata` | دالة |
| `مفلوكس_وتيلس_ميتاداتا_ريدير_ميتاداتا_ريدير_اقرأ_يكسيف_ميتاداتا` | `mflux.utils.metadata_reader.MetadataReader.read_exif_metadata` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_M_فلوكس_استثناء` | `mflux.utils.exceptions.MFluxException` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_M_فلوكس_وسير_استثناء` | `mflux.utils.exceptions.MFluxUserException` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_إيقاف_ترينينج_استثناء` | `mflux.utils.exceptions.StopTrainingException` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_إيقاف_يماج_جينيراتيون_استثناء` | `mflux.utils.exceptions.StopImageGenerationException` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_برومبت_ملف_اقرأ_خطأ` | `mflux.utils.exceptions.PromptFileReadError` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_ريفيرينك_فس_اوتبوت_يماج_خطأ` | `mflux.utils.exceptions.ReferenceVsOutputImageError` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_كوماند_يكسيكوتيون_خطأ` | `mflux.utils.exceptions.CommandExecutionError` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_موديل_إعداد_خطأ` | `mflux.utils.exceptions.ModelConfigError` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_ميتاداتا_يمبيد_استثناء` | `mflux.utils.exceptions.MetadataEmbedException` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_يماج_سافينج_استثناء` | `mflux.utils.exceptions.ImageSavingException` | دالة |
| `مفلوكس_وتيلس_يكسيبتيونس_ينفاليد_أساس_موديل` | `mflux.utils.exceptions.InvalidBaseModel` | دالة |
| `مفلوكس_وتيلس_يكسيف_ورينتاتيون_افتح_ورينتيد` | `mflux.utils.exif_orientation.open_oriented` | دالة |
| `مفلوكس_وتيلس_يكسيف_ورينتاتيون_ورينتيد_حجم` | `mflux.utils.exif_orientation.oriented_size` | دالة |
| `مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار` | `mflux.utils.image_compare.ImageCompare` | دالة |
| `مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_تشيك_يماجيس_أغلق_يناوغ` | `mflux.utils.image_compare.ImageCompare.check_images_close_enough` | دالة |
| `مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_كومبار_يماجيس` | `mflux.utils.image_compare.ImageCompare.compare_images` | دالة |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_IMAGE_سترينجث` | `mflux.cli.defaults.defaults.IMAGE_STRENGTH` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_UNION_كونترولنيت_سترينجث` | `mflux.cli.defaults.defaults.UNION_CONTROLNET_STRENGTH` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_WIDTH` | `mflux.cli.defaults.defaults.WIDTH` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_افتراضي_DEPTH_جويدانك` | `mflux.cli.defaults.defaults.DEFAULT_DEPTH_GUIDANCE` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_افتراضي_DEV_FILL_جويدانك` | `mflux.cli.defaults.defaults.DEFAULT_DEV_FILL_GUIDANCE` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_افتراضي_ينفيرينك_STEPS` | `mflux.cli.defaults.defaults.DEFAULT_INFERENCE_STEPS` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_باتيري_بيرسينتاج_STOP_LIMIT` | `mflux.cli.defaults.defaults.BATTERY_PERCENTAGE_STOP_LIMIT` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_جويدانك_SCALE` | `mflux.cli.defaults.defaults.GUIDANCE_SCALE` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_جويدانك_SCALE_كونتيكست` | `mflux.cli.defaults.defaults.GUIDANCE_SCALE_KONTEXT` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_ديمينسيون_STEP_بيكسيلس` | `mflux.cli.defaults.defaults.DIMENSION_STEP_PIXELS` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_كونترولنيت_سترينجث` | `mflux.cli.defaults.defaults.CONTROLNET_STRENGTH` | ثابت |
| `مفلوكس_كلي_ديفاولتس_ديفاولتس_هيغت` | `mflux.cli.defaults.defaults.HEIGHT` | ثابت |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_IC_EDIT_LORA_REPO_ID` | `mflux.models.flux.variants.in_context.utils.in_context_loras.IC_EDIT_LORA_REPO_ID` | ثابت |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_IC_EDIT_LORA_SCALE` | `mflux.models.flux.variants.in_context.utils.in_context_loras.IC_EDIT_LORA_SCALE` | ثابت |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_IC_EDIT_LORA_فيلينام` | `mflux.models.flux.variants.in_context.utils.in_context_loras.IC_EDIT_LORA_FILENAME` | ثابت |
| `مفلوكس_موديلس_فلوكس_فاريانتس_ين_كونتيكست_وتيلس_ين_كونتيكست_لوراس_LORA_REPO_ID` | `mflux.models.flux.variants.in_context.utils.in_context_loras.LORA_REPO_ID` | ثابت |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_جراوندينج_برومبت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.GROUNDING_PROMPT` | ثابت |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_ريوريت_برومبت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.REWRITE_PROMPT` | ثابت |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_فيريفي_برومبت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.VERIFY_PROMPT` | ثابت |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_جراوندينج_برومبت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.GROUNDING_PROMPT` | ثابت |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_ريوريت_برومبت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.REWRITE_PROMPT` | ثابت |
| `مفلوكس_موديلس_قوين_21_موديل_قوين_21_نص_ينكودير_جراوندينج_قوين_يماج_21_جراوندينج_فيريفي_برومبت` | `mflux.models.qwen21.model.qwen21_text_encoder.grounding.QwenImage21Grounding.VERIFY_PROMPT` | ثابت |
| `مفلوكس_موديلس_كومون_بيد_ديكودير_كابتيون_ينكودير_كونستانتس_CHI_برومبت` | `mflux.models.common.pid_decoder.caption_encoder_constants.CHI_PROMPT` | ثابت |
| `مفلوكس_موديلس_كومون_ترينينج_حالة_ترينينج_سبيك_ترينينج_FILE_NAME_RUN_مانيفيست` | `mflux.models.common.training.state.training_spec.TRAINING_FILE_NAME_RUN_MANIFEST` | ثابت |
| `مفلوكس_موديلس_كومون_ريسولوتيون_إعداد_ريسولوتيون_TYPE_تشيكينج` | `mflux.models.common.resolution.config_resolution.TYPE_CHECKING` | ثابت |
| `مفلوكس_موديلس_كومون_ريسولوتيون_مسار_ريسولوتيون_HF_HUB_CACHE` | `mflux.models.common.resolution.path_resolution.HF_HUB_CACHE` | ثابت |
| `مفلوكس_موديلس_كومون_لورا_مابينج_بيفت_لورا_ميتاداتا_بيفت_لو_RA_ميتاداتا_ميتاداتا_KEY` | `mflux.models.common.lora.mapping.peft_lora_metadata.PeftLoRAMetadata.METADATA_KEY` | ثابت |
| `مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_LENS_MAX_توكينس` | `mflux.models.lens.model.text_encoder.lens_prompt_template.LENS_MAX_TOKENS` | ثابت |
| `مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_LENS_PAD_TOKEN_ID` | `mflux.models.lens.model.text_encoder.lens_prompt_template.LENS_PAD_TOKEN_ID` | ثابت |
| `مفلوكس_موديلس_لينس_موديل_نص_ينكودير_لينس_برومبت_تيمبلات_LENS_TXT_وفسيت` | `mflux.models.lens.model.text_encoder.lens_prompt_template.LENS_TXT_OFFSET` | ثابت |
| `مفلوكس_وتيلس_سكال_عامل_ديمينسيون_STEP_بيكسيلس` | `mflux.utils.scale_factor.DIMENSION_STEP_PIXELS` | ثابت |
| `مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_ENV_ميسماتش_ثريشولد` | `mflux.utils.image_compare.ImageCompare.ENV_MISMATCH_THRESHOLD` | ثابت |
| `مفلوكس_وتيلس_يماج_كومبار_يماج_كومبار_افتراضي_ميسماتش_ثريشولد` | `mflux.utils.image_compare.ImageCompare.DEFAULT_MISMATCH_THRESHOLD` | ثابت |
