"""مولّد تلقائياً — مكتبة plantweb لـ APL.

مكتبة plantweb للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية plantweb، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PLANTWEB_FUNCS = {
    "بلانت_ويب_ارجس_بارس_ارجس": "plantweb.args.parse_args",
    "بلانت_ويب_ارجس_فاليدات_ارجس": "plantweb.args.validate_args",
    "بلانت_ويب_ارجس_ينفاليد_ارجومينتس": "plantweb.args.InvalidArguments",
    "بلانت_ويب_بلانتومل_بلانتومل": "plantweb.plantuml.plantuml",
    "بلانت_ويب_بلانتومل_كومبريس_اند_ينكود": "plantweb.plantuml.compress_and_encode",
    "بلانت_ويب_بلانتومل_ينكود": "plantweb.plantuml.encode",
    "بلانت_ويب_ديريكتيف_بلانتويب": "plantweb.directive.Plantweb",
    "بلانت_ويب_ديريكتيف_بلانتويب_شغّل": "plantweb.directive.Plantweb.run",
    "بلانت_ويب_ديريكتيف_بويلدير_ينيتيد_هاندلير": "plantweb.directive.builder_inited_handler",
    "بلانت_ويب_ديريكتيف_جراف_ديريكتيف": "plantweb.directive.GraphDirective",
    "بلانت_ويب_ديريكتيف_دياجرام_ديريكتيف": "plantweb.directive.DiagramDirective",
    "بلانت_ويب_ديريكتيف_ديفاولتس_بروفيدير": "plantweb.directive.defaults_provider",
    "بلانت_ويب_ديريكتيف_سيتوب": "plantweb.directive.setup",
    "بلانت_ويب_ديريكتيف_ومل_ديريكتيف": "plantweb.directive.UmlDirective",
    "بلانت_ويب_ديفاولتس_اقرأ_ديفاولتس": "plantweb.defaults.read_defaults",
    "بلانت_ويب_ريندير_ديتيرمين_ينجين": "plantweb.render.determine_engine",
    "بلانت_ويب_ريندير_ريندير": "plantweb.render.render",
    "بلانت_ويب_ريندير_ريندير_مخزّن": "plantweb.render.render_cached",
    "بلانت_ويب_ريندير_ريندير_ملف": "plantweb.render.render_file",
    "بلانت_ويب_مين_مين": "plantweb.main.main",
}

PLANTWEB_CONSTS = {
    "بلانت_ويب_ارجس_فورمات": "plantweb.args.FORMAT",
    "بلانت_ويب_ديفاولتس_PIPE": "plantweb.defaults.PIPE",
}

IMPORT_MODULES = ['plantweb', 'plantweb.args', 'plantweb.defaults', 'plantweb.directive', 'plantweb.main', 'plantweb.plantuml', 'plantweb.render']
IMPORT_CHECK = r"(?<![\w.])(?:plantweb)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PLANTWEB_HELP = [
    "# plantweb - مكتبة plantweb للغة APL",
]

_PLANTWEB_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _plantweb_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PLANTWEB_CONSTS:
        return PLANTWEB_CONSTS[word]
    if word in PLANTWEB_FUNCS:
        return PLANTWEB_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PLANTWEB_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PLANTWEB_TOKEN.sub(_plantweb_replace, text)
