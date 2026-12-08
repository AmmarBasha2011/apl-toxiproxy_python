"""مولّد تلقائياً — مكتبة toxiproxy_python لـ APL.

مكتبة toxiproxy للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية toxiproxy، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

TOXIPROXY_PYTHON_FUNCS = {
    "توكسيبروكسي_ابي_API_كونسومير": "toxiproxy.api.APIConsumer",
    "توكسيبروكسي_ابي_API_كونسومير_احذف": "toxiproxy.api.APIConsumer.delete",
    "توكسيبروكسي_ابي_API_كونسومير_بوست": "toxiproxy.api.APIConsumer.post",
    "توكسيبروكسي_ابي_API_كونسومير_جلب": "toxiproxy.api.APIConsumer.get",
    "توكسيبروكسي_ابي_فاليدات_ريسبونس": "toxiproxy.api.validate_response",
    "توكسيبروكسي_بروكسي_بروكسي": "toxiproxy.proxy.Proxy",
    "توكسيبروكسي_بروكسي_بروكسي_أضف_توكسيك": "toxiproxy.proxy.Proxy.add_toxic",
    "توكسيبروكسي_بروكسي_بروكسي_توكسيكس": "toxiproxy.proxy.Proxy.toxics",
    "توكسيبروكسي_بروكسي_بروكسي_جلب_توكسيك": "toxiproxy.proxy.Proxy.get_toxic",
    "توكسيبروكسي_بروكسي_بروكسي_دون": "toxiproxy.proxy.Proxy.down",
    "توكسيبروكسي_بروكسي_بروكسي_ديسابل": "toxiproxy.proxy.Proxy.disable",
    "توكسيبروكسي_بروكسي_بروكسي_ديستروي": "toxiproxy.proxy.Proxy.destroy",
    "توكسيبروكسي_بروكسي_بروكسي_ديستروي_توكسيك": "toxiproxy.proxy.Proxy.destroy_toxic",
    "توكسيبروكسي_بروكسي_بروكسي_ينابل": "toxiproxy.proxy.Proxy.enable",
    "توكسيبروكسي_توكسيك_توكسيك": "toxiproxy.toxic.Toxic",
    "توكسيبروكسي_سيرفير_توكسيبروكسي": "toxiproxy.server.Toxiproxy",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_إنشاء": "toxiproxy.server.Toxiproxy.create",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_بروكسيس": "toxiproxy.server.Toxiproxy.proxies",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_بوبولات": "toxiproxy.server.Toxiproxy.populate",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_جلب_بروكسي": "toxiproxy.server.Toxiproxy.get_proxy",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_حدّث_ابي_كونسومير": "toxiproxy.server.Toxiproxy.update_api_consumer",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_ديستروي": "toxiproxy.server.Toxiproxy.destroy",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_ديستروي_كل": "toxiproxy.server.Toxiproxy.destroy_all",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_رونينج": "toxiproxy.server.Toxiproxy.running",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_ريسيت": "toxiproxy.server.Toxiproxy.reset",
    "توكسيبروكسي_سيرفير_توكسيبروكسي_فيرسيون": "toxiproxy.server.Toxiproxy.version",
    "توكسيبروكسي_وتيلس_كان_كونيكت_إلى": "toxiproxy.utils.can_connect_to",
    "توكسيبروكسي_يكسيبتيونس_بروكسي_يكسيستس": "toxiproxy.exceptions.ProxyExists",
    "توكسيبروكسي_يكسيبتيونس_نوت_فاوند": "toxiproxy.exceptions.NotFound",
    "توكسيبروكسي_يكسيبتيونس_ينفاليد_توكسيك": "toxiproxy.exceptions.InvalidToxic",
}

TOXIPROXY_PYTHON_CONSTS = {
}

IMPORT_MODULES = ['toxiproxy', 'toxiproxy.api', 'toxiproxy.exceptions', 'toxiproxy.proxy', 'toxiproxy.server', 'toxiproxy.toxic', 'toxiproxy.utils']
IMPORT_CHECK = r"(?<![\w.])(?:toxiproxy)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

TOXIPROXY_PYTHON_HELP = [
    "# toxiproxy_python - مكتبة toxiproxy للغة APL",
]

_TOXIPROXY_PYTHON_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _toxiproxy_python_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in TOXIPROXY_PYTHON_CONSTS:
        return TOXIPROXY_PYTHON_CONSTS[word]
    if word in TOXIPROXY_PYTHON_FUNCS:
        return TOXIPROXY_PYTHON_FUNCS[word] + (open_paren or "")
    return match.group(0)


def TOXIPROXY_PYTHON_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _TOXIPROXY_PYTHON_TOKEN.sub(_toxiproxy_python_replace, text)
