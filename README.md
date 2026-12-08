# مكتبة spectomate للغة APL

مكتبة spectomate للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `spectomate`.

## التثبيت

```
عمار مكتبة تحميل spectomate
```

أو من داخل مشروعك:

```apl
استورد spectomate
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `spectomate`، فلازم تكون متسطبة:

```
pip install spectomate
```

## الكلمات اللي بتضيفها

**78 عنصراً عربياً** (الدوال: 78، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `سبيكتومات_جيت_كلي_جلب_بروجيكت_روت` | `spectomate.git_cli.get_project_root` | دالة |
| `سبيكتومات_جيت_كلي_شغّل_كوماند` | `spectomate.git_cli.run_command` | دالة |
| `سبيكتومات_حدّث_كلي_اناليز_بروجيكت_يسويس` | `spectomate.update_cli.analyze_project_issues` | دالة |
| `سبيكتومات_حدّث_كلي_برومبت_ويث_افتراضي` | `spectomate.update_cli.prompt_with_default` | دالة |
| `سبيكتومات_حدّث_كلي_شغّل_حدّث_سكريبت` | `spectomate.update_cli.run_update_script` | دالة |
| `سبيكتومات_حدّث_كلي_ينتيراكتيف_حدّث` | `spectomate.update_cli.interactive_update` | دالة |
| `سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما` | `spectomate.schemas.poetry_schema.PoetrySchema` | دالة |
| `سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_اكتب_بيبروجيكت_تومل` | `spectomate.schemas.poetry_schema.PoetrySchema.write_pyproject_toml` | دالة |
| `سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_بارس_ملف` | `spectomate.schemas.poetry_schema.PoetrySchema.parse_file` | دالة |
| `سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_جينيرات_بيبروجيكت_تومل` | `spectomate.schemas.poetry_schema.PoetrySchema.generate_pyproject_toml` | دالة |
| `سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_كونفيرت_فروم_بيب` | `spectomate.schemas.poetry_schema.PoetrySchema.convert_from_pip` | دالة |
| `سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_يكستراكت_ديبيندينسيس` | `spectomate.schemas.poetry_schema.PoetrySchema.extract_dependencies` | دالة |
| `سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما` | `spectomate.schemas.pip_schema.PipSchema` | دالة |
| `سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_اكتب_ريكويريمينتس_تكست` | `spectomate.schemas.pip_schema.PipSchema.write_requirements_txt` | دالة |
| `سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_بارس_ريكويريمينت` | `spectomate.schemas.pip_schema.PipSchema.parse_requirement` | دالة |
| `سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_بارس_ملف` | `spectomate.schemas.pip_schema.PipSchema.parse_file` | دالة |
| `سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_جينيرات_ريكويريمينتس_تكست` | `spectomate.schemas.pip_schema.PipSchema.generate_requirements_txt` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما` | `spectomate.schemas.conda_schema.CondaSchema` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_اكتب_ينفيرونمينت_يمل` | `spectomate.schemas.conda_schema.CondaSchema.write_environment_yml` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_بارس_ملف` | `spectomate.schemas.conda_schema.CondaSchema.parse_file` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_جينيرات_ينفيرونمينت_يمل` | `spectomate.schemas.conda_schema.CondaSchema.generate_environment_yml` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_ميرج_ينفيرونمينتس` | `spectomate.schemas.conda_schema.CondaSchema.merge_environments` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_يكستراكت_بيب_ديبيندينسيس` | `spectomate.schemas.conda_schema.CondaSchema.extract_pip_dependencies` | دالة |
| `سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_يكستراكت_كوندا_ديبيندينسيس` | `spectomate.schemas.conda_schema.CondaSchema.extract_conda_dependencies` | دالة |
| `سبيكتومات_فورمات_كلي_شغّل_كوماند` | `spectomate.format_cli.run_command` | دالة |
| `سبيكتومات_كلي_مين` | `spectomate.cli.main` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير` | `spectomate.core.base_converter.BaseConverter` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_اقرأ_ساورك` | `spectomate.core.base_converter.BaseConverter.read_source` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_اكتب_تارجيت` | `spectomate.core.base_converter.BaseConverter.write_target` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_جلب_تارجيت_فورمات` | `spectomate.core.base_converter.BaseConverter.get_target_format` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_جلب_ساورك_فورمات` | `spectomate.core.base_converter.BaseConverter.get_source_format` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_كونفيرت` | `spectomate.core.base_converter.BaseConverter.convert` | دالة |
| `سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_يكسيكوت` | `spectomate.core.base_converter.BaseConverter.execute` | دالة |
| `سبيكتومات_كور_ريجيستري_ريجيستير_كونفيرتير` | `spectomate.core.registry.register_converter` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري` | `spectomate.core.registry.ConverterRegistry` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_اوتبوت_فورماتس` | `spectomate.core.registry.ConverterRegistry.get_output_formats` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_تارجيت_فورماتس` | `spectomate.core.registry.ConverterRegistry.get_target_formats` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_ساورك_فورماتس` | `spectomate.core.registry.ConverterRegistry.get_source_formats` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_كل_فورماتس` | `spectomate.core.registry.ConverterRegistry.get_all_formats` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_كونفيرتير` | `spectomate.core.registry.ConverterRegistry.get_converter` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_كونفيرتيرس` | `spectomate.core.registry.ConverterRegistry.get_converters` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_ينبوت_فورماتس` | `spectomate.core.registry.ConverterRegistry.get_input_formats` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_ريجيستير` | `spectomate.core.registry.ConverterRegistry.register` | دالة |
| `سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_يملك_كونفيرتير` | `spectomate.core.registry.ConverterRegistry.has_converter` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_أضف_نوع_يجنور_كومينتس` | `spectomate.core.mypy_helper.add_type_ignore_comments` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_إنشاء_ميبي_إعداد` | `spectomate.core.mypy_helper.create_mypy_config` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_ابلي_مونكيتيب` | `spectomate.core.mypy_helper.apply_monkeytype` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_جينيرات_ستوبس_فور_مودول` | `spectomate.core.mypy_helper.generate_stubs_for_module` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_ديسبلي_ميبي_يسويس` | `spectomate.core.mypy_helper.display_mypy_issues` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_شغّل_ميبي` | `spectomate.core.mypy_helper.run_mypy` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_فيكس_كومون_ميبي_يسويس` | `spectomate.core.mypy_helper.fix_common_mypy_issues` | دالة |
| `سبيكتومات_كور_ميبي_هيلبير_ميبي_يسوي` | `spectomate.core.mypy_helper.MypyIssue` | دالة |
| `سبيكتومات_كور_وتيلس_تشيك_باكاج_ين_كوندا` | `spectomate.core.utils.check_package_in_conda` | دالة |
| `سبيكتومات_كور_وتيلس_جلب_افتراضي_اوتبوت_ملف` | `spectomate.core.utils.get_default_output_file` | دالة |
| `سبيكتومات_كور_وتيلس_جلب_افيلابل_فورماتس` | `spectomate.core.utils.get_available_formats` | دالة |
| `سبيكتومات_كور_وتيلس_جلب_بروجيكت_روت` | `spectomate.core.utils.get_project_root` | دالة |
| `سبيكتومات_كور_وتيلس_شغّل_سوبروسيس` | `spectomate.core.utils.run_subprocess` | دالة |
| `سبيكتومات_كور_وتيلس_هل_يكستيرنال_تول_افيلابل` | `spectomate.core.utils.is_external_tool_available` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_اقرأ_ساورك` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter.read_source` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_اكتب_تارجيت` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter.write_target` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_جلب_تارجيت_فورمات` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter.get_target_format` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_جلب_ساورك_فورمات` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter.get_source_format` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_كونفيرت` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter.convert` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_يكسيكوت` | `spectomate.converters.pip_to_poetry.PipToPoetryConverter.execute` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير` | `spectomate.converters.pip_to_conda.PipToCondaConverter` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_اقرأ_ساورك` | `spectomate.converters.pip_to_conda.PipToCondaConverter.read_source` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_اكتب_تارجيت` | `spectomate.converters.pip_to_conda.PipToCondaConverter.write_target` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_جلب_تارجيت_فورمات` | `spectomate.converters.pip_to_conda.PipToCondaConverter.get_target_format` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_جلب_ساورك_فورمات` | `spectomate.converters.pip_to_conda.PipToCondaConverter.get_source_format` | دالة |
| `سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_كونفيرت` | `spectomate.converters.pip_to_conda.PipToCondaConverter.convert` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير` | `spectomate.converters.conda_to_pip.CondaToPipConverter` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_اقرأ_ساورك` | `spectomate.converters.conda_to_pip.CondaToPipConverter.read_source` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_اكتب_تارجيت` | `spectomate.converters.conda_to_pip.CondaToPipConverter.write_target` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_جلب_تارجيت_فورمات` | `spectomate.converters.conda_to_pip.CondaToPipConverter.get_target_format` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_جلب_ساورك_فورمات` | `spectomate.converters.conda_to_pip.CondaToPipConverter.get_source_format` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_كونفيرت` | `spectomate.converters.conda_to_pip.CondaToPipConverter.convert` | دالة |
| `سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_يكسيكوت` | `spectomate.converters.conda_to_pip.CondaToPipConverter.execute` | دالة |
