# مكتبة python_cas للغة APL

مكتبة cas للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cas`.

## التثبيت

```
عمار مكتبة تحميل python_cas
```

أو من داخل مشروعك:

```apl
استورد cas
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cas`، فلازم تكون متسطبة:

```
pip install python-cas
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 26، الثوابت: 4).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كاس_CAS_خطأ` | `cas.CASError` | دالة |
| `كاس_CAS_كلينت` | `cas.CASClient` | دالة |
| `كاس_CAS_كلينت_V_1` | `cas.CASClientV1` | دالة |
| `كاس_CAS_كلينت_V_1_فيريفي_تيكيت` | `cas.CASClientV1.verify_ticket` | دالة |
| `كاس_CAS_كلينت_V_2` | `cas.CASClientV2` | دالة |
| `كاس_CAS_كلينت_V_2_بارس_اتريبوتيس_كسمل_يليمينت` | `cas.CASClientV2.parse_attributes_xml_element` | دالة |
| `كاس_CAS_كلينت_V_2_بارس_ريسبونس_كسمل` | `cas.CASClientV2.parse_response_xml` | دالة |
| `كاس_CAS_كلينت_V_2_جلب_فيريفيكاتيون_ريسبونس` | `cas.CASClientV2.get_verification_response` | دالة |
| `كاس_CAS_كلينت_V_2_فيريفي_تيكيت` | `cas.CASClientV2.verify_ticket` | دالة |
| `كاس_CAS_كلينت_V_2_فيريفي_ريسبونس` | `cas.CASClientV2.verify_response` | دالة |
| `كاس_CAS_كلينت_V_3` | `cas.CASClientV3` | دالة |
| `كاس_CAS_كلينت_V_3_بارس_اتريبوتيس_كسمل_يليمينت` | `cas.CASClientV3.parse_attributes_xml_element` | دالة |
| `كاس_CAS_كلينت_V_3_فيريفي_ريسبونس` | `cas.CASClientV3.verify_response` | دالة |
| `كاس_CAS_كلينت_أساس` | `cas.CASClientBase` | دالة |
| `كاس_CAS_كلينت_أساس_جلب_بروكسي_تيكيت` | `cas.CASClientBase.get_proxy_ticket` | دالة |
| `كاس_CAS_كلينت_أساس_جلب_بروكسي_ورل` | `cas.CASClientBase.get_proxy_url` | دالة |
| `كاس_CAS_كلينت_أساس_جلب_لوجاوت_ورل` | `cas.CASClientBase.get_logout_url` | دالة |
| `كاس_CAS_كلينت_أساس_جلب_لوجين_ورل` | `cas.CASClientBase.get_login_url` | دالة |
| `كاس_CAS_كلينت_أساس_فيريفي_تيكيت` | `cas.CASClientBase.verify_ticket` | دالة |
| `كاس_CAS_كلينت_ويث_SAMLV_1` | `cas.CASClientWithSAMLV1` | دالة |
| `كاس_CAS_كلينت_ويث_SAMLV_1_جلب_سامل_اسيرتيون` | `cas.CASClientWithSAMLV1.get_saml_assertion` | دالة |
| `كاس_CAS_كلينت_ويث_SAMLV_1_فيتش_سامل_فاليداتيون` | `cas.CASClientWithSAMLV1.fetch_saml_validation` | دالة |
| `كاس_CAS_كلينت_ويث_SAMLV_1_فيريفي_تيكيت` | `cas.CASClientWithSAMLV1.verify_ticket` | دالة |
| `كاس_سينجل_لوجاوت_ميكسين` | `cas.SingleLogoutMixin` | دالة |
| `كاس_سينجل_لوجاوت_ميكسين_جلب_سامل_سلوس` | `cas.SingleLogoutMixin.get_saml_slos` | دالة |
| `كاس_سينجل_لوجاوت_ميكسين_فيريفي_لوجاوت_ريكويست` | `cas.SingleLogoutMixin.verify_logout_request` | دالة |
| `كاس_SAML_1_0_NS` | `cas.SAML_1_0_NS` | ثابت |
| `كاس_SAML_1_0_اسيرتيون_NS` | `cas.SAML_1_0_ASSERTION_NS` | ثابت |
| `كاس_SAML_1_0_بروتوكول_NS` | `cas.SAML_1_0_PROTOCOL_NS` | ثابت |
| `كاس_SAML_اسيرتيون_تيمبلات` | `cas.SAML_ASSERTION_TEMPLATE` | ثابت |
