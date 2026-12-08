# مكتبة toxiproxy_python للغة APL

مكتبة toxiproxy للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `toxiproxy`.

## التثبيت

```
عمار مكتبة تحميل toxiproxy_python
```

أو من داخل مشروعك:

```apl
استورد toxiproxy
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `toxiproxy`، فلازم تكون متسطبة:

```
pip install toxiproxy-python
```

## الكلمات اللي بتضيفها

**30 عنصراً عربياً** (الدوال: 30، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `توكسيبروكسي_ابي_API_كونسومير` | `toxiproxy.api.APIConsumer` | دالة |
| `توكسيبروكسي_ابي_API_كونسومير_احذف` | `toxiproxy.api.APIConsumer.delete` | دالة |
| `توكسيبروكسي_ابي_API_كونسومير_بوست` | `toxiproxy.api.APIConsumer.post` | دالة |
| `توكسيبروكسي_ابي_API_كونسومير_جلب` | `toxiproxy.api.APIConsumer.get` | دالة |
| `توكسيبروكسي_ابي_فاليدات_ريسبونس` | `toxiproxy.api.validate_response` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي` | `toxiproxy.proxy.Proxy` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_أضف_توكسيك` | `toxiproxy.proxy.Proxy.add_toxic` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_توكسيكس` | `toxiproxy.proxy.Proxy.toxics` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_جلب_توكسيك` | `toxiproxy.proxy.Proxy.get_toxic` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_دون` | `toxiproxy.proxy.Proxy.down` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_ديسابل` | `toxiproxy.proxy.Proxy.disable` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_ديستروي` | `toxiproxy.proxy.Proxy.destroy` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_ديستروي_توكسيك` | `toxiproxy.proxy.Proxy.destroy_toxic` | دالة |
| `توكسيبروكسي_بروكسي_بروكسي_ينابل` | `toxiproxy.proxy.Proxy.enable` | دالة |
| `توكسيبروكسي_توكسيك_توكسيك` | `toxiproxy.toxic.Toxic` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي` | `toxiproxy.server.Toxiproxy` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_إنشاء` | `toxiproxy.server.Toxiproxy.create` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_بروكسيس` | `toxiproxy.server.Toxiproxy.proxies` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_بوبولات` | `toxiproxy.server.Toxiproxy.populate` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_جلب_بروكسي` | `toxiproxy.server.Toxiproxy.get_proxy` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_حدّث_ابي_كونسومير` | `toxiproxy.server.Toxiproxy.update_api_consumer` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_ديستروي` | `toxiproxy.server.Toxiproxy.destroy` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_ديستروي_كل` | `toxiproxy.server.Toxiproxy.destroy_all` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_رونينج` | `toxiproxy.server.Toxiproxy.running` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_ريسيت` | `toxiproxy.server.Toxiproxy.reset` | دالة |
| `توكسيبروكسي_سيرفير_توكسيبروكسي_فيرسيون` | `toxiproxy.server.Toxiproxy.version` | دالة |
| `توكسيبروكسي_وتيلس_كان_كونيكت_إلى` | `toxiproxy.utils.can_connect_to` | دالة |
| `توكسيبروكسي_يكسيبتيونس_بروكسي_يكسيستس` | `toxiproxy.exceptions.ProxyExists` | دالة |
| `توكسيبروكسي_يكسيبتيونس_نوت_فاوند` | `toxiproxy.exceptions.NotFound` | دالة |
| `توكسيبروكسي_يكسيبتيونس_ينفاليد_توكسيك` | `toxiproxy.exceptions.InvalidToxic` | دالة |
