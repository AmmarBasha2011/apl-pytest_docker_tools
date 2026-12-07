"""مولّد تلقائياً — مكتبة pytest_docker_tools لـ APL.

مكتبة pytest_docker_tools للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pytest_docker_tools، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTEST_DOCKER_TOOLS_FUNCS = {
    "بيتيست_دوكير_تولس_بلوجين_بيتيست_ادوبتيون": "pytest_docker_tools.plugin.pytest_addoption",
    "بيتيست_دوكير_تولس_بلوجين_بيتيست_رونتيست_ماكيريبورت": "pytest_docker_tools.plugin.pytest_runtest_makereport",
    "بيتيست_دوكير_تولس_بويلدير_بويلد_فيكستور_فونكتيون": "pytest_docker_tools.builder.build_fixture_function",
    "بيتيست_دوكير_تولس_بويلدير_فيكستور_فاكتوري": "pytest_docker_tools.builder.fixture_factory",
    "بيتيست_دوكير_تولس_تيمبلاتيس_جد_فيكستوريس_ين_بارامس": "pytest_docker_tools.templates.find_fixtures_in_params",
    "بيتيست_دوكير_تولس_تيمبلاتيس_ريسولف_فيكستوريس_ين_بارامس": "pytest_docker_tools.templates.resolve_fixtures_in_params",
    "بيتيست_دوكير_تولس_تيمبلاتيس_رينديرير": "pytest_docker_tools.templates.Renderer",
    "بيتيست_دوكير_تولس_تيمبلاتيس_رينديرير_فيسيت": "pytest_docker_tools.templates.Renderer.visit",
    "بيتيست_دوكير_تولس_تيمبلاتيس_رينديرير_فيسيت_قائمة": "pytest_docker_tools.templates.Renderer.visit_list",
    "بيتيست_دوكير_تولس_تيمبلاتيس_رينديرير_فيسيت_قاموس": "pytest_docker_tools.templates.Renderer.visit_dict",
    "بيتيست_دوكير_تولس_تيمبلاتيس_رينديرير_فيسيت_قيمة": "pytest_docker_tools.templates.Renderer.visit_value",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فورماتير": "pytest_docker_tools.templates.FixtureFormatter",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فورماتير_جلب_قيمة": "pytest_docker_tools.templates.FixtureFormatter.get_value",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فيندير": "pytest_docker_tools.templates.FixtureFinder",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فيندير_فيسيت": "pytest_docker_tools.templates.FixtureFinder.visit",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فيندير_فيسيت_قائمة": "pytest_docker_tools.templates.FixtureFinder.visit_list",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فيندير_فيسيت_قاموس": "pytest_docker_tools.templates.FixtureFinder.visit_dict",
    "بيتيست_دوكير_تولس_تيمبلاتيس_فيكستور_فيندير_فيسيت_قيمة": "pytest_docker_tools.templates.FixtureFinder.visit_value",
    "بيتيست_دوكير_تولس_وتيلس_أساس_64_ينكودير": "pytest_docker_tools.utils.Base64Encoder",
    "بيتيست_دوكير_تولس_وتيلس_أساس_64_ينكودير_افتراضي": "pytest_docker_tools.utils.Base64Encoder.default",
    "بيتيست_دوكير_تولس_وتيلس_انتظار_فور_كالابل": "pytest_docker_tools.utils.wait_for_callable",
    "بيتيست_دوكير_تولس_وتيلس_تشيك_سيجناتور": "pytest_docker_tools.utils.check_signature",
    "بيتيست_دوكير_تولس_وتيلس_تيستس_ينسيد_كونتينير": "pytest_docker_tools.utils.tests_inside_container",
    "بيتيست_دوكير_تولس_وتيلس_ضبط_ريوسابل_لابيلس": "pytest_docker_tools.utils.set_reusable_labels",
    "بيتيست_دوكير_تولس_وتيلس_ضبط_سيجناتور": "pytest_docker_tools.utils.set_signature",
    "بيتيست_دوكير_تولس_وتيلس_هاش_بارامس": "pytest_docker_tools.utils.hash_params",
    "بيتيست_دوكير_تولس_وتيلس_هل_ريوسابل_فولوم": "pytest_docker_tools.utils.is_reusable_volume",
    "بيتيست_دوكير_تولس_وتيلس_هل_ريوسابل_كونتينير": "pytest_docker_tools.utils.is_reusable_container",
    "بيتيست_دوكير_تولس_وتيلس_هل_ريوسابل_نيتورك": "pytest_docker_tools.utils.is_reusable_network",
    "بيتيست_دوكير_تولس_وتيلس_هل_وسينج_فولوم": "pytest_docker_tools.utils.is_using_volume",
    "بيتيست_دوكير_تولس_وتيلس_هل_وسينج_نيتورك": "pytest_docker_tools.utils.is_using_network",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_بورت_طبّق": "pytest_docker_tools.wrappers.container.PortMap",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_بورت_طبّق_مفاتيح": "pytest_docker_tools.wrappers.container.PortMap.keys",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير": "pytest_docker_tools.wrappers.container.Container",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_احذف": "pytest_docker_tools.wrappers.container.Container.remove",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_جلب_ادر": "pytest_docker_tools.wrappers.container.Container.get_addr",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_جلب_افتح_تكب_بورتس": "pytest_docker_tools.wrappers.container.Container.get_open_tcp_ports",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_جلب_افتح_ودب_بورتس": "pytest_docker_tools.wrappers.container.Container.get_open_udp_ports",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_جلب_فيليس": "pytest_docker_tools.wrappers.container.Container.get_files",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_جلب_نص": "pytest_docker_tools.wrappers.container.Container.get_text",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_ريدي": "pytest_docker_tools.wrappers.container.Container.ready",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_ريستارت": "pytest_docker_tools.wrappers.container.Container.restart",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_ريلود": "pytest_docker_tools.wrappers.container.Container.reload",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_كيل": "pytest_docker_tools.wrappers.container.Container.kill",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_لوجس": "pytest_docker_tools.wrappers.container.Container.logs",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_كونتينير_يكسيك_شغّل": "pytest_docker_tools.wrappers.container.Container.exec_run",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_يب_طبّق": "pytest_docker_tools.wrappers.container.IpMap",
    "بيتيست_دوكير_تولس_ورابيرس_كونتينير_يب_طبّق_مفاتيح": "pytest_docker_tools.wrappers.container.IpMap.keys",
    "بيتيست_دوكير_تولس_يكسيبتيونس_كونتينير_خطأ": "pytest_docker_tools.exceptions.ContainerError",
    "بيتيست_دوكير_تولس_يكسيبتيونس_كونتينير_فيليد": "pytest_docker_tools.exceptions.ContainerFailed",
    "بيتيست_دوكير_تولس_يكسيبتيونس_كونتينير_نوت_ريدي": "pytest_docker_tools.exceptions.ContainerNotReady",
    "بيتيست_دوكير_تولس_يكسيبتيونس_مهلة_خطأ": "pytest_docker_tools.exceptions.TimeoutError",
}

PYTEST_DOCKER_TOOLS_CONSTS = {
    "بيتيست_دوكير_تولس_وتيلس_LABEL_ريوسابل": "pytest_docker_tools.utils.LABEL_REUSABLE",
    "بيتيست_دوكير_تولس_وتيلس_LABEL_سيجناتور": "pytest_docker_tools.utils.LABEL_SIGNATURE",
}

IMPORT_MODULES = ['pytest_docker_tools', 'pytest_docker_tools.builder', 'pytest_docker_tools.exceptions', 'pytest_docker_tools.factories.image_or_build', 'pytest_docker_tools.plugin', 'pytest_docker_tools.templates', 'pytest_docker_tools.utils', 'pytest_docker_tools.wrappers.container']
IMPORT_CHECK = r"(?<![\w.])(?:pytest_docker_tools)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTEST_DOCKER_TOOLS_HELP = [
    "# pytest_docker_tools - مكتبة pytest_docker_tools للغة APL",
]

_PYTEST_DOCKER_TOOLS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pytest_docker_tools_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTEST_DOCKER_TOOLS_CONSTS:
        return PYTEST_DOCKER_TOOLS_CONSTS[word]
    if word in PYTEST_DOCKER_TOOLS_FUNCS:
        return PYTEST_DOCKER_TOOLS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTEST_DOCKER_TOOLS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTEST_DOCKER_TOOLS_TOKEN.sub(_pytest_docker_tools_replace, text)
