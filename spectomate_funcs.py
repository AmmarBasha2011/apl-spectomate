"""مولّد تلقائياً — مكتبة spectomate لـ APL.

مكتبة spectomate للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية spectomate، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

SPECTOMATE_FUNCS = {
    "سبيكتومات_جيت_كلي_جلب_بروجيكت_روت": "spectomate.git_cli.get_project_root",
    "سبيكتومات_جيت_كلي_شغّل_كوماند": "spectomate.git_cli.run_command",
    "سبيكتومات_حدّث_كلي_اناليز_بروجيكت_يسويس": "spectomate.update_cli.analyze_project_issues",
    "سبيكتومات_حدّث_كلي_برومبت_ويث_افتراضي": "spectomate.update_cli.prompt_with_default",
    "سبيكتومات_حدّث_كلي_شغّل_حدّث_سكريبت": "spectomate.update_cli.run_update_script",
    "سبيكتومات_حدّث_كلي_ينتيراكتيف_حدّث": "spectomate.update_cli.interactive_update",
    "سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما": "spectomate.schemas.poetry_schema.PoetrySchema",
    "سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_اكتب_بيبروجيكت_تومل": "spectomate.schemas.poetry_schema.PoetrySchema.write_pyproject_toml",
    "سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_بارس_ملف": "spectomate.schemas.poetry_schema.PoetrySchema.parse_file",
    "سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_جينيرات_بيبروجيكت_تومل": "spectomate.schemas.poetry_schema.PoetrySchema.generate_pyproject_toml",
    "سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_كونفيرت_فروم_بيب": "spectomate.schemas.poetry_schema.PoetrySchema.convert_from_pip",
    "سبيكتومات_ستشيماس_بويتري_ستشيما_بويتري_ستشيما_يكستراكت_ديبيندينسيس": "spectomate.schemas.poetry_schema.PoetrySchema.extract_dependencies",
    "سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما": "spectomate.schemas.pip_schema.PipSchema",
    "سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_اكتب_ريكويريمينتس_تكست": "spectomate.schemas.pip_schema.PipSchema.write_requirements_txt",
    "سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_بارس_ريكويريمينت": "spectomate.schemas.pip_schema.PipSchema.parse_requirement",
    "سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_بارس_ملف": "spectomate.schemas.pip_schema.PipSchema.parse_file",
    "سبيكتومات_ستشيماس_بيب_ستشيما_بيب_ستشيما_جينيرات_ريكويريمينتس_تكست": "spectomate.schemas.pip_schema.PipSchema.generate_requirements_txt",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما": "spectomate.schemas.conda_schema.CondaSchema",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_اكتب_ينفيرونمينت_يمل": "spectomate.schemas.conda_schema.CondaSchema.write_environment_yml",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_بارس_ملف": "spectomate.schemas.conda_schema.CondaSchema.parse_file",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_جينيرات_ينفيرونمينت_يمل": "spectomate.schemas.conda_schema.CondaSchema.generate_environment_yml",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_ميرج_ينفيرونمينتس": "spectomate.schemas.conda_schema.CondaSchema.merge_environments",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_يكستراكت_بيب_ديبيندينسيس": "spectomate.schemas.conda_schema.CondaSchema.extract_pip_dependencies",
    "سبيكتومات_ستشيماس_كوندا_ستشيما_كوندا_ستشيما_يكستراكت_كوندا_ديبيندينسيس": "spectomate.schemas.conda_schema.CondaSchema.extract_conda_dependencies",
    "سبيكتومات_فورمات_كلي_شغّل_كوماند": "spectomate.format_cli.run_command",
    "سبيكتومات_كلي_مين": "spectomate.cli.main",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير": "spectomate.core.base_converter.BaseConverter",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_اقرأ_ساورك": "spectomate.core.base_converter.BaseConverter.read_source",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_اكتب_تارجيت": "spectomate.core.base_converter.BaseConverter.write_target",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_جلب_تارجيت_فورمات": "spectomate.core.base_converter.BaseConverter.get_target_format",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_جلب_ساورك_فورمات": "spectomate.core.base_converter.BaseConverter.get_source_format",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_كونفيرت": "spectomate.core.base_converter.BaseConverter.convert",
    "سبيكتومات_كور_أساس_كونفيرتير_أساس_كونفيرتير_يكسيكوت": "spectomate.core.base_converter.BaseConverter.execute",
    "سبيكتومات_كور_ريجيستري_ريجيستير_كونفيرتير": "spectomate.core.registry.register_converter",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري": "spectomate.core.registry.ConverterRegistry",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_اوتبوت_فورماتس": "spectomate.core.registry.ConverterRegistry.get_output_formats",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_تارجيت_فورماتس": "spectomate.core.registry.ConverterRegistry.get_target_formats",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_ساورك_فورماتس": "spectomate.core.registry.ConverterRegistry.get_source_formats",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_كل_فورماتس": "spectomate.core.registry.ConverterRegistry.get_all_formats",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_كونفيرتير": "spectomate.core.registry.ConverterRegistry.get_converter",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_كونفيرتيرس": "spectomate.core.registry.ConverterRegistry.get_converters",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_جلب_ينبوت_فورماتس": "spectomate.core.registry.ConverterRegistry.get_input_formats",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_ريجيستير": "spectomate.core.registry.ConverterRegistry.register",
    "سبيكتومات_كور_ريجيستري_كونفيرتير_ريجيستري_يملك_كونفيرتير": "spectomate.core.registry.ConverterRegistry.has_converter",
    "سبيكتومات_كور_ميبي_هيلبير_أضف_نوع_يجنور_كومينتس": "spectomate.core.mypy_helper.add_type_ignore_comments",
    "سبيكتومات_كور_ميبي_هيلبير_إنشاء_ميبي_إعداد": "spectomate.core.mypy_helper.create_mypy_config",
    "سبيكتومات_كور_ميبي_هيلبير_ابلي_مونكيتيب": "spectomate.core.mypy_helper.apply_monkeytype",
    "سبيكتومات_كور_ميبي_هيلبير_جينيرات_ستوبس_فور_مودول": "spectomate.core.mypy_helper.generate_stubs_for_module",
    "سبيكتومات_كور_ميبي_هيلبير_ديسبلي_ميبي_يسويس": "spectomate.core.mypy_helper.display_mypy_issues",
    "سبيكتومات_كور_ميبي_هيلبير_شغّل_ميبي": "spectomate.core.mypy_helper.run_mypy",
    "سبيكتومات_كور_ميبي_هيلبير_فيكس_كومون_ميبي_يسويس": "spectomate.core.mypy_helper.fix_common_mypy_issues",
    "سبيكتومات_كور_ميبي_هيلبير_ميبي_يسوي": "spectomate.core.mypy_helper.MypyIssue",
    "سبيكتومات_كور_وتيلس_تشيك_باكاج_ين_كوندا": "spectomate.core.utils.check_package_in_conda",
    "سبيكتومات_كور_وتيلس_جلب_افتراضي_اوتبوت_ملف": "spectomate.core.utils.get_default_output_file",
    "سبيكتومات_كور_وتيلس_جلب_افيلابل_فورماتس": "spectomate.core.utils.get_available_formats",
    "سبيكتومات_كور_وتيلس_جلب_بروجيكت_روت": "spectomate.core.utils.get_project_root",
    "سبيكتومات_كور_وتيلس_شغّل_سوبروسيس": "spectomate.core.utils.run_subprocess",
    "سبيكتومات_كور_وتيلس_هل_يكستيرنال_تول_افيلابل": "spectomate.core.utils.is_external_tool_available",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير": "spectomate.converters.pip_to_poetry.PipToPoetryConverter",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_اقرأ_ساورك": "spectomate.converters.pip_to_poetry.PipToPoetryConverter.read_source",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_اكتب_تارجيت": "spectomate.converters.pip_to_poetry.PipToPoetryConverter.write_target",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_جلب_تارجيت_فورمات": "spectomate.converters.pip_to_poetry.PipToPoetryConverter.get_target_format",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_جلب_ساورك_فورمات": "spectomate.converters.pip_to_poetry.PipToPoetryConverter.get_source_format",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_كونفيرت": "spectomate.converters.pip_to_poetry.PipToPoetryConverter.convert",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_بويتري_بيب_إلى_بويتري_كونفيرتير_يكسيكوت": "spectomate.converters.pip_to_poetry.PipToPoetryConverter.execute",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير": "spectomate.converters.pip_to_conda.PipToCondaConverter",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_اقرأ_ساورك": "spectomate.converters.pip_to_conda.PipToCondaConverter.read_source",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_اكتب_تارجيت": "spectomate.converters.pip_to_conda.PipToCondaConverter.write_target",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_جلب_تارجيت_فورمات": "spectomate.converters.pip_to_conda.PipToCondaConverter.get_target_format",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_جلب_ساورك_فورمات": "spectomate.converters.pip_to_conda.PipToCondaConverter.get_source_format",
    "سبيكتومات_كونفيرتيرس_بيب_إلى_كوندا_بيب_إلى_كوندا_كونفيرتير_كونفيرت": "spectomate.converters.pip_to_conda.PipToCondaConverter.convert",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير": "spectomate.converters.conda_to_pip.CondaToPipConverter",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_اقرأ_ساورك": "spectomate.converters.conda_to_pip.CondaToPipConverter.read_source",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_اكتب_تارجيت": "spectomate.converters.conda_to_pip.CondaToPipConverter.write_target",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_جلب_تارجيت_فورمات": "spectomate.converters.conda_to_pip.CondaToPipConverter.get_target_format",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_جلب_ساورك_فورمات": "spectomate.converters.conda_to_pip.CondaToPipConverter.get_source_format",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_كونفيرت": "spectomate.converters.conda_to_pip.CondaToPipConverter.convert",
    "سبيكتومات_كونفيرتيرس_كوندا_إلى_بيب_كوندا_إلى_بيب_كونفيرتير_يكسيكوت": "spectomate.converters.conda_to_pip.CondaToPipConverter.execute",
}

SPECTOMATE_CONSTS = {
}

IMPORT_MODULES = ['spectomate', 'spectomate.cli', 'spectomate.converters.conda_to_pip', 'spectomate.converters.pip_to_conda', 'spectomate.converters.pip_to_poetry', 'spectomate.core.base_converter', 'spectomate.core.mypy_helper', 'spectomate.core.registry', 'spectomate.core.utils', 'spectomate.format_cli', 'spectomate.git_cli', 'spectomate.schemas.conda_schema', 'spectomate.schemas.pip_schema', 'spectomate.schemas.poetry_schema', 'spectomate.update_cli']
IMPORT_CHECK = r"(?<![\w.])(?:spectomate)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

SPECTOMATE_HELP = [
    "# spectomate - مكتبة spectomate للغة APL",
]

_SPECTOMATE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _spectomate_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in SPECTOMATE_CONSTS:
        return SPECTOMATE_CONSTS[word]
    if word in SPECTOMATE_FUNCS:
        return SPECTOMATE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def SPECTOMATE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _SPECTOMATE_TOKEN.sub(_spectomate_replace, text)
