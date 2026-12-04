"""مولّد تلقائياً — مكتبة cloudscraper لـ APL.

مكتبة cloudscraper للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cloudscraper، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CLOUDSCRAPER_FUNCS = {
    "كلاودسكرابير_سيفير_سويت_ادابتير": "cloudscraper.CipherSuiteAdapter",
    "كلاودسكرابير_سيفير_سويت_ادابتير_بروكسي_ماناجير_فور": "cloudscraper.CipherSuiteAdapter.proxy_manager_for",
    "كلاودسكرابير_سيفير_سويت_ادابتير_وراب_سوكيت": "cloudscraper.CipherSuiteAdapter.wrap_socket",
    "كلاودسكرابير_سيفير_سويت_ادابتير_ينيت_بولماناجير": "cloudscraper.CipherSuiteAdapter.init_poolmanager",
    "كلاودسكرابير_كابتشا_9_كو_كابتشا_سولفير": "cloudscraper.captcha.9kw.captchaSolver",
    "كلاودسكرابير_كابتشا_9_كو_كابتشا_سولفير_تشيك_خطأ_ستاتوس": "cloudscraper.captcha.9kw.captchaSolver.checkErrorStatus",
    "كلاودسكرابير_كابتشا_9_كو_كابتشا_سولفير_جلب_كابتشا_انسوير": "cloudscraper.captcha.9kw.captchaSolver.getCaptchaAnswer",
    "كلاودسكرابير_كابتشا_9_كو_كابتشا_سولفير_ريكويست_جوب": "cloudscraper.captcha.9kw.captchaSolver.requestJob",
    "كلاودسكرابير_كابتشا_9_كو_كابتشا_سولفير_ريكويست_سولف": "cloudscraper.captcha.9kw.captchaSolver.requestSolve",
    "كلاودسكرابير_كابتشا_كابتشا": "cloudscraper.captcha.Captcha",
    "كلاودسكرابير_كابتشا_كابتشا_جلب_كابتشا_انسوير": "cloudscraper.captcha.Captcha.getCaptchaAnswer",
    "كلاودسكرابير_كابتشا_كابتشا_ديناميك_يمبورت": "cloudscraper.captcha.Captcha.dynamicImport",
    "كلاودسكرابير_كابتشا_كابتشا_سولف_كابتشا": "cloudscraper.captcha.Captcha.solveCaptcha",
    "كلاودسكرابير_كلاود_سكرابير": "cloudscraper.CloudScraper",
    "كلاودسكرابير_كلاود_سكرابير_إنشاء_سكرابير": "cloudscraper.CloudScraper.create_scraper",
    "كلاودسكرابير_كلاود_سكرابير_بيرفورم_ريكويست": "cloudscraper.CloudScraper.perform_request",
    "كلاودسكرابير_كلاود_سكرابير_جلب_توكينس": "cloudscraper.CloudScraper.get_tokens",
    "كلاودسكرابير_كلاود_سكرابير_جلب_كوكي_نص": "cloudscraper.CloudScraper.get_cookie_string",
    "كلاودسكرابير_كلاود_سكرابير_ديبوج_ريكويست": "cloudscraper.CloudScraper.debugRequest",
    "كلاودسكرابير_كلاود_سكرابير_ديكود_بروتلي": "cloudscraper.CloudScraper.decodeBrotli",
    "كلاودسكرابير_كلاود_سكرابير_ريكويست": "cloudscraper.CloudScraper.request",
    "كلاودسكرابير_كلاود_سكرابير_سيمبل_استثناء": "cloudscraper.CloudScraper.simpleException",
    "كلاودسكرابير_كلاودفلار_كلاودفلار": "cloudscraper.cloudflare.Cloudflare",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_IUAM_تشالينج_ريسبونس": "cloudscraper.cloudflare.Cloudflare.IUAM_Challenge_Response",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_تشالينج_ريسبونس": "cloudscraper.cloudflare.Cloudflare.Challenge_Response",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_كابتشا_تشالينج_ريسبونس": "cloudscraper.cloudflare.Cloudflare.captcha_Challenge_Response",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_هل_IUAM_تشالينج": "cloudscraper.cloudflare.Cloudflare.is_IUAM_Challenge",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_هل_تشالينج_ريكويست": "cloudscraper.cloudflare.Cloudflare.is_Challenge_Request",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_هل_جديد_IUAM_تشالينج": "cloudscraper.cloudflare.Cloudflare.is_New_IUAM_Challenge",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_هل_جديد_كابتشا_تشالينج": "cloudscraper.cloudflare.Cloudflare.is_New_Captcha_Challenge",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_هل_فيريوال_بلوكيد": "cloudscraper.cloudflare.Cloudflare.is_Firewall_Blocked",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_هل_كابتشا_تشالينج": "cloudscraper.cloudflare.Cloudflare.is_Captcha_Challenge",
    "كلاودسكرابير_كلاودفلار_كلاودفلار_ونيسكاب": "cloudscraper.cloudflare.Cloudflare.unescape",
    "كلاودسكرابير_هيلب_جلب_بوسيبل_سيفيرس": "cloudscraper.help.getPossibleCiphers",
    "كلاودسكرابير_هيلب_سيستيم_معلومات": "cloudscraper.help.systemInfo",
    "كلاودسكرابير_وسير_اجينت_وسير_اجينت": "cloudscraper.user_agent.User_Agent",
    "كلاودسكرابير_وسير_اجينت_وسير_اجينت_تري_طابق_كوستوم": "cloudscraper.user_agent.User_Agent.tryMatchCustom",
    "كلاودسكرابير_وسير_اجينت_وسير_اجينت_حمّل_وسير_اجينت": "cloudscraper.user_agent.User_Agent.loadUserAgent",
    "كلاودسكرابير_وسير_اجينت_وسير_اجينت_صفّي_اجينتس": "cloudscraper.user_agent.User_Agent.filterAgents",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_API_خطأ": "cloudscraper.exceptions.CaptchaAPIError",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_استثناء": "cloudscraper.exceptions.CaptchaException",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_اكاونت_خطأ": "cloudscraper.exceptions.CaptchaAccountError",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_باد_جوب_ID": "cloudscraper.exceptions.CaptchaBadJobID",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_باراميتير": "cloudscraper.exceptions.CaptchaParameter",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_ريبورت_خطأ": "cloudscraper.exceptions.CaptchaReportError",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_سيرفيك_ونافيلابل": "cloudscraper.exceptions.CaptchaServiceUnavailable",
    "كلاودسكرابير_يكسيبتيونس_كابتشا_مهلة": "cloudscraper.exceptions.CaptchaTimeout",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_IUAM_خطأ": "cloudscraper.exceptions.CloudflareIUAMError",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_استثناء": "cloudscraper.exceptions.CloudflareException",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_تشالينج_خطأ": "cloudscraper.exceptions.CloudflareChallengeError",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_سولف_خطأ": "cloudscraper.exceptions.CloudflareSolveError",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_كابتشا_بروفيدير": "cloudscraper.exceptions.CloudflareCaptchaProvider",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_كابتشا_خطأ": "cloudscraper.exceptions.CloudflareCaptchaError",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_كود_1020": "cloudscraper.exceptions.CloudflareCode1020",
    "كلاودسكرابير_يكسيبتيونس_كلاودفلار_لوب_بروتيكتيون": "cloudscraper.exceptions.CloudflareLoopProtection",
    "كلاودسكرابير_ينتيربريتيرس_تشاكراكور_تشالينج_ينتيربريتير": "cloudscraper.interpreters.chakracore.ChallengeInterpreter",
    "كلاودسكرابير_ينتيربريتيرس_تشاكراكور_تشالينج_ينتيربريتير_يفال": "cloudscraper.interpreters.chakracore.ChallengeInterpreter.eval",
    "كلاودسكرابير_ينتيربريتيرس_جافا_سكريبت_ينتيربريتير": "cloudscraper.interpreters.JavaScriptInterpreter",
    "كلاودسكرابير_ينتيربريتيرس_جافا_سكريبت_ينتيربريتير_ديناميك_يمبورت": "cloudscraper.interpreters.JavaScriptInterpreter.dynamicImport",
    "كلاودسكرابير_ينتيربريتيرس_جافا_سكريبت_ينتيربريتير_سولف_تشالينج": "cloudscraper.interpreters.JavaScriptInterpreter.solveChallenge",
    "كلاودسكرابير_ينتيربريتيرس_جافا_سكريبت_ينتيربريتير_يفال": "cloudscraper.interpreters.JavaScriptInterpreter.eval",
    "كلاودسكرابير_ينتيربريتيرس_جسونفوك_جسونفوك": "cloudscraper.interpreters.jsunfuck.jsunfuck",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_بارينثيسيس": "cloudscraper.interpreters.native.Parentheses",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_بارينثيسيس_دفس": "cloudscraper.interpreters.native.Parentheses.dfs",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_بارينثيسيس_فيكس": "cloudscraper.interpreters.native.Parentheses.fix",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_بارينثيسيس_ينفاليد": "cloudscraper.interpreters.native.Parentheses.invalid",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_تشالينج_ينتيربريتير": "cloudscraper.interpreters.native.ChallengeInterpreter",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_تشالينج_ينتيربريتير_يفال": "cloudscraper.interpreters.native.ChallengeInterpreter.eval",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_كالك": "cloudscraper.interpreters.native.Calc",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_كالك_دو_ماث": "cloudscraper.interpreters.native.Calc.doMath",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_كالك_فيسيت_بين_وب": "cloudscraper.interpreters.native.Calc.visit_BinOp",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_كالك_فيسيت_نوم": "cloudscraper.interpreters.native.Calc.visit_Num",
    "كلاودسكرابير_ينتيربريتيرس_ناتيف_كالك_فيسيت_يكسبر": "cloudscraper.interpreters.native.Calc.visit_Expr",
    "كلاودسكرابير_ينتيربريتيرس_نوديجس_تشالينج_ينتيربريتير": "cloudscraper.interpreters.nodejs.ChallengeInterpreter",
    "كلاودسكرابير_ينتيربريتيرس_نوديجس_تشالينج_ينتيربريتير_يفال": "cloudscraper.interpreters.nodejs.ChallengeInterpreter.eval",
    "كلاودسكرابير_ينتيربريتيرس_ينكابسولاتيد_تيمبلات": "cloudscraper.interpreters.encapsulated.template",
}

CLOUDSCRAPER_CONSTS = {
}

IMPORT_MODULES = ['cloudscraper', 'cloudscraper.captcha', 'cloudscraper.captcha.9kw', 'cloudscraper.cloudflare', 'cloudscraper.exceptions', 'cloudscraper.help', 'cloudscraper.interpreters', 'cloudscraper.interpreters.chakracore', 'cloudscraper.interpreters.encapsulated', 'cloudscraper.interpreters.jsunfuck', 'cloudscraper.interpreters.native', 'cloudscraper.interpreters.nodejs', 'cloudscraper.user_agent']
IMPORT_CHECK = r"(?<![\w.])(?:cloudscraper)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CLOUDSCRAPER_HELP = [
    "# cloudscraper - مكتبة cloudscraper للغة APL",
]

_CLOUDSCRAPER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cloudscraper_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CLOUDSCRAPER_CONSTS:
        return CLOUDSCRAPER_CONSTS[word]
    if word in CLOUDSCRAPER_FUNCS:
        return CLOUDSCRAPER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CLOUDSCRAPER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CLOUDSCRAPER_TOKEN.sub(_cloudscraper_replace, text)
