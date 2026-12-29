Last updated: 2026-12-08

# مكتبة kfix للغة APL

مكتبة kfix للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `kfix`.

## التثبيت

```
عمار مكتبة تحميل kfix
```

أو من داخل مشروعك:

```apl
استورد kfix
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `kfix`، فلازم تكون متسطبة:

```
pip install kfix
```

## الكلمات اللي بتضيفها

**25 عنصراً عربياً** (الدوال: 25، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كفيكس_إعداد_إعداد` | `kfix.config.Config` | دالة |
| `كفيكس_إعداد_إعداد_جلب` | `kfix.config.Config.get` | دالة |
| `كفيكس_إعداد_إعداد_جلب_ابي_مفتاح` | `kfix.config.Config.get_api_key` | دالة |
| `كفيكس_إعداد_إعداد_ضبط_ابي_مفتاح` | `kfix.config.Config.set_api_key` | دالة |
| `كفيكس_كلي_إعداد_ضبط` | `kfix.cli.config_set` | دالة |
| `كفيكس_كلي_جلب_دياجنوستيسيان` | `kfix.cli.get_diagnostician` | دالة |
| `كفيكس_كلي_دياجنوس_بود` | `kfix.cli.diagnose_pod` | دالة |
| `كفيكس_كلي_دياجنوس_نود` | `kfix.cli.diagnose_node` | دالة |
| `كفيكس_كلي_فيرسيون` | `kfix.cli.version` | دالة |
| `كفيكس_كلي_يكسبلين` | `kfix.cli.explain` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل` | `kfix.kubectl.Kubectl` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_تشيك_كلوستير_اكسيس` | `kfix.kubectl.Kubectl.check_cluster_access` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_جاثير_بود_دياجنوستيكس` | `kfix.kubectl.Kubectl.gather_pod_diagnostics` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_جاثير_نود_دياجنوستيكس` | `kfix.kubectl.Kubectl.gather_node_diagnostics` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_جلب_بود_لوجس` | `kfix.kubectl.Kubectl.get_pod_logs` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_جلب_بود_يامل` | `kfix.kubectl.Kubectl.get_pod_yaml` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_جلب_بود_يفينتس` | `kfix.kubectl.Kubectl.get_pod_events` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_جلب_نود_يفينتس` | `kfix.kubectl.Kubectl.get_node_events` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_خطأ` | `kfix.kubectl.KubectlError` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_ديسكريب_بود` | `kfix.kubectl.Kubectl.describe_pod` | دالة |
| `كفيكس_كوبيكتل_كوبيكتل_ديسكريب_نود` | `kfix.kubectl.Kubectl.describe_node` | دالة |
| `كفيكس_ي_دياجنوستيسيان` | `kfix.ai.Diagnostician` | دالة |
| `كفيكس_ي_دياجنوستيسيان_دياجنوس_بود` | `kfix.ai.Diagnostician.diagnose_pod` | دالة |
| `كفيكس_ي_دياجنوستيسيان_دياجنوس_نود` | `kfix.ai.Diagnostician.diagnose_node` | دالة |
| `كفيكس_ي_دياجنوستيسيان_يكسبلين_خطأ` | `kfix.ai.Diagnostician.explain_error` | دالة |
