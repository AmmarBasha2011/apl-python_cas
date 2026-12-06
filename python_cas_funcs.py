"""مولّد تلقائياً — مكتبة python_cas لـ APL.

مكتبة cas للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cas، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYTHON_CAS_FUNCS = {
    "كاس_CAS_خطأ": "cas.CASError",
    "كاس_CAS_كلينت": "cas.CASClient",
    "كاس_CAS_كلينت_V_1": "cas.CASClientV1",
    "كاس_CAS_كلينت_V_1_فيريفي_تيكيت": "cas.CASClientV1.verify_ticket",
    "كاس_CAS_كلينت_V_2": "cas.CASClientV2",
    "كاس_CAS_كلينت_V_2_بارس_اتريبوتيس_كسمل_يليمينت": "cas.CASClientV2.parse_attributes_xml_element",
    "كاس_CAS_كلينت_V_2_بارس_ريسبونس_كسمل": "cas.CASClientV2.parse_response_xml",
    "كاس_CAS_كلينت_V_2_جلب_فيريفيكاتيون_ريسبونس": "cas.CASClientV2.get_verification_response",
    "كاس_CAS_كلينت_V_2_فيريفي_تيكيت": "cas.CASClientV2.verify_ticket",
    "كاس_CAS_كلينت_V_2_فيريفي_ريسبونس": "cas.CASClientV2.verify_response",
    "كاس_CAS_كلينت_V_3": "cas.CASClientV3",
    "كاس_CAS_كلينت_V_3_بارس_اتريبوتيس_كسمل_يليمينت": "cas.CASClientV3.parse_attributes_xml_element",
    "كاس_CAS_كلينت_V_3_فيريفي_ريسبونس": "cas.CASClientV3.verify_response",
    "كاس_CAS_كلينت_أساس": "cas.CASClientBase",
    "كاس_CAS_كلينت_أساس_جلب_بروكسي_تيكيت": "cas.CASClientBase.get_proxy_ticket",
    "كاس_CAS_كلينت_أساس_جلب_بروكسي_ورل": "cas.CASClientBase.get_proxy_url",
    "كاس_CAS_كلينت_أساس_جلب_لوجاوت_ورل": "cas.CASClientBase.get_logout_url",
    "كاس_CAS_كلينت_أساس_جلب_لوجين_ورل": "cas.CASClientBase.get_login_url",
    "كاس_CAS_كلينت_أساس_فيريفي_تيكيت": "cas.CASClientBase.verify_ticket",
    "كاس_CAS_كلينت_ويث_SAMLV_1": "cas.CASClientWithSAMLV1",
    "كاس_CAS_كلينت_ويث_SAMLV_1_جلب_سامل_اسيرتيون": "cas.CASClientWithSAMLV1.get_saml_assertion",
    "كاس_CAS_كلينت_ويث_SAMLV_1_فيتش_سامل_فاليداتيون": "cas.CASClientWithSAMLV1.fetch_saml_validation",
    "كاس_CAS_كلينت_ويث_SAMLV_1_فيريفي_تيكيت": "cas.CASClientWithSAMLV1.verify_ticket",
    "كاس_سينجل_لوجاوت_ميكسين": "cas.SingleLogoutMixin",
    "كاس_سينجل_لوجاوت_ميكسين_جلب_سامل_سلوس": "cas.SingleLogoutMixin.get_saml_slos",
    "كاس_سينجل_لوجاوت_ميكسين_فيريفي_لوجاوت_ريكويست": "cas.SingleLogoutMixin.verify_logout_request",
}

PYTHON_CAS_CONSTS = {
    "كاس_SAML_1_0_NS": "cas.SAML_1_0_NS",
    "كاس_SAML_1_0_اسيرتيون_NS": "cas.SAML_1_0_ASSERTION_NS",
    "كاس_SAML_1_0_بروتوكول_NS": "cas.SAML_1_0_PROTOCOL_NS",
    "كاس_SAML_اسيرتيون_تيمبلات": "cas.SAML_ASSERTION_TEMPLATE",
}

IMPORT_MODULES = ['cas']
IMPORT_CHECK = r"(?<![\w.])(?:cas)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYTHON_CAS_HELP = [
    "# python_cas - مكتبة cas للغة APL",
]

_PYTHON_CAS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _python_cas_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYTHON_CAS_CONSTS:
        return PYTHON_CAS_CONSTS[word]
    if word in PYTHON_CAS_FUNCS:
        return PYTHON_CAS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYTHON_CAS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYTHON_CAS_TOKEN.sub(_python_cas_replace, text)
