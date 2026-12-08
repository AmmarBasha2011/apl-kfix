"""مولّد تلقائياً — مكتبة kfix لـ APL.

مكتبة kfix للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية kfix، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

KFIX_FUNCS = {
    "كفيكس_إعداد_إعداد": "kfix.config.Config",
    "كفيكس_إعداد_إعداد_جلب": "kfix.config.Config.get",
    "كفيكس_إعداد_إعداد_جلب_ابي_مفتاح": "kfix.config.Config.get_api_key",
    "كفيكس_إعداد_إعداد_ضبط_ابي_مفتاح": "kfix.config.Config.set_api_key",
    "كفيكس_كلي_إعداد_ضبط": "kfix.cli.config_set",
    "كفيكس_كلي_جلب_دياجنوستيسيان": "kfix.cli.get_diagnostician",
    "كفيكس_كلي_دياجنوس_بود": "kfix.cli.diagnose_pod",
    "كفيكس_كلي_دياجنوس_نود": "kfix.cli.diagnose_node",
    "كفيكس_كلي_فيرسيون": "kfix.cli.version",
    "كفيكس_كلي_يكسبلين": "kfix.cli.explain",
    "كفيكس_كوبيكتل_كوبيكتل": "kfix.kubectl.Kubectl",
    "كفيكس_كوبيكتل_كوبيكتل_تشيك_كلوستير_اكسيس": "kfix.kubectl.Kubectl.check_cluster_access",
    "كفيكس_كوبيكتل_كوبيكتل_جاثير_بود_دياجنوستيكس": "kfix.kubectl.Kubectl.gather_pod_diagnostics",
    "كفيكس_كوبيكتل_كوبيكتل_جاثير_نود_دياجنوستيكس": "kfix.kubectl.Kubectl.gather_node_diagnostics",
    "كفيكس_كوبيكتل_كوبيكتل_جلب_بود_لوجس": "kfix.kubectl.Kubectl.get_pod_logs",
    "كفيكس_كوبيكتل_كوبيكتل_جلب_بود_يامل": "kfix.kubectl.Kubectl.get_pod_yaml",
    "كفيكس_كوبيكتل_كوبيكتل_جلب_بود_يفينتس": "kfix.kubectl.Kubectl.get_pod_events",
    "كفيكس_كوبيكتل_كوبيكتل_جلب_نود_يفينتس": "kfix.kubectl.Kubectl.get_node_events",
    "كفيكس_كوبيكتل_كوبيكتل_خطأ": "kfix.kubectl.KubectlError",
    "كفيكس_كوبيكتل_كوبيكتل_ديسكريب_بود": "kfix.kubectl.Kubectl.describe_pod",
    "كفيكس_كوبيكتل_كوبيكتل_ديسكريب_نود": "kfix.kubectl.Kubectl.describe_node",
    "كفيكس_ي_دياجنوستيسيان": "kfix.ai.Diagnostician",
    "كفيكس_ي_دياجنوستيسيان_دياجنوس_بود": "kfix.ai.Diagnostician.diagnose_pod",
    "كفيكس_ي_دياجنوستيسيان_دياجنوس_نود": "kfix.ai.Diagnostician.diagnose_node",
    "كفيكس_ي_دياجنوستيسيان_يكسبلين_خطأ": "kfix.ai.Diagnostician.explain_error",
}

KFIX_CONSTS = {
}

IMPORT_MODULES = ['kfix', 'kfix.ai', 'kfix.cli', 'kfix.config', 'kfix.kubectl']
IMPORT_CHECK = r"(?<![\w.])(?:kfix)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

KFIX_HELP = [
    "# kfix - مكتبة kfix للغة APL",
]

_KFIX_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _kfix_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in KFIX_CONSTS:
        return KFIX_CONSTS[word]
    if word in KFIX_FUNCS:
        return KFIX_FUNCS[word] + (open_paren or "")
    return match.group(0)


def KFIX_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _KFIX_TOKEN.sub(_kfix_replace, text)
