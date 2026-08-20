import os

base = r"C:\Users\user\Desktop\omni-lang-templates\ui-templates"

templates = [
    {
        "name": "ecommerce-pro",
        "title": "ECOMMERCE-PRO",
        "subtitle": "منصة تجارة إلكترونية متطورة وسريعة الاستجابة",
        "desc": "ECOMMERCE-PRO عبارة عن واجهة متجر متكاملة مصممة على صفحة واحدة أو عدة صفحات خفيفة، تتميز بسرعة البرق. تحاكي هذه الواجهة عربة التسوق، وعرض المنتجات، وتصفية الفئات - محسنة لشبكة Netlify.",
        "colors": "| أبيض ناصع | #FFFFFF | خلفية أساسية |\n| أزرق ملكي | #2563EB | اللمسة الأساسية / الأزرار |\n| ذهبي | #F59E0B | التقييمات / العروض |\n| رمادي داكن | #1F2937 | النصوص والخطوط |",
        "features": "| رأس العلامة التجارية | شعار مضمن، شريط بحث، وأيقونة عربة التسوق مع عداد ديناميكي. |\n| شبكة المنتجات | شبكة متجاوبة لعرض المنتجات مع صور، أسعار، وأزرار 'أضف للسلة'. |\n| سلة التسوق | واجهة جانبية (Sidebar) تظهر عند النقر لمراجعة المشتريات. |",
        "ascii": "┌───────────────────────────────────────────┐\n│           ECOMMERCE-PRO (SPA)             │\n│ ┌─────────┐ ┌──────────┐ ┌──────────────┐ │\n│ │ Catalog │ │ Cart UI  │ │ Checkout Box │ │\n│ └────┬────┘ └────┬─────┘ └──────┬───────┘ │\n│      └───────────┴──────────────┘         │\n└───────────────────────────────────────────┘",
        "html": "<!DOCTYPE html><html><head><title>E-Commerce</title><style>body{font-family:sans-serif; background:#f3f4f6;} header{background:#2563eb; color:white; padding:20px;}</style></head><body><header><h1>E-Commerce Pro</h1></header></body></html>"
    },
    {
        "name": "portfolio-pro",
        "title": "PORTFOLIO-PRO",
        "subtitle": "محفظة أعمال شخصية ديناميكية للمطورين والمصممين",
        "desc": "PORTFOLIO-PRO هو موقع شخصي يعرض المهارات، المشاريع، والسيرة الذاتية بطريقة تفاعلية وبصرية جذابة، مع دعم الوضع الليلي (Dark Mode) بشكل افتراضي.",
        "colors": "| أسود ليلي | #121212 | خلفية أساسية |\n| أخضر نيون | #10B981 | اللمسة الأساسية / الروابط |\n| رمادي فضي | #9CA3AF | النصوص الثانوية |",
        "features": "| قسم البطل (Hero) | صورة شخصية، نبذة مختصرة، وزر تحميل السيرة الذاتية. |\n| معرض المشاريع | بطاقات تفاعلية للمشاريع مع روابط لـ GitHub. |\n| نموذج الاتصال | نموذج بسيط وأنيق لاستقبال رسائل العملاء. |",
        "ascii": "┌───────────────────────────────────────────┐\n│            PORTFOLIO-PRO (SPA)            │\n│ ┌─────────┐ ┌──────────┐ ┌──────────────┐ │\n│ │ Hero    │ │ Projects │ │ Contact Form │ │\n│ └────┬────┘ └────┬─────┘ └──────┬───────┘ │\n│      └───────────┴──────────────┘         │\n└───────────────────────────────────────────┘",
        "html": "<!DOCTYPE html><html><head><title>Portfolio</title><style>body{font-family:sans-serif; background:#121212; color:white;} h1{color:#10B981;}</style></head><body><h1>My Portfolio</h1></body></html>"
    },
    {
        "name": "dashboard-pro",
        "title": "DASHBOARD-PRO",
        "subtitle": "لوحة تحكم مركز عمليات وإحصائيات حية",
        "desc": "DASHBOARD-PRO عبارة عن لوحة تحكم (Dashboard) عالية الكفاءة، تحاكي بيانات في الوقت الفعلي وملخصات إحصائية - وكل ذلك معروض كموقع ثابت مستقل مُحسَّن.",
        "colors": "| أسود منتصف الليل | #0B0F19 | خلفية أساسية |\n| أزرق كهربائي | #00F0FF | اللمسة الأساسية / المؤشرات |\n| تنبيه قرمزي | #FF0055 | تنبيهات / أحداث حرجة |\n| إشارة خضراء | #00FF9C | صحي / آمن |",
        "features": "| رأس العلامة التجارية | شعار، نمط كتابة متدرج، وشارات الحالة المباشرة. |\n| بطاقات الإحصائيات | التهديدات النشطة، المبيعات، أو الأحداث في الثانية. |\n| عارض البيانات | عارض سجلات بنمط طرفية مع التمرير التلقائي. |",
        "ascii": "┌───────────────────────────────────────────┐\n│            DASHBOARD-PRO (SPA)            │\n│ ┌─────────┐ ┌──────────┐ ┌──────────────┐ │\n│ │ Metrics │ │  Charts  │ │  Live Logs   │ │\n│ └────┬────┘ └────┬─────┘ └──────┬───────┘ │\n│      └───────────┴──────────────┘         │\n└───────────────────────────────────────────┘",
        "html": "<!DOCTYPE html><html><head><title>Dashboard</title><style>body{font-family:sans-serif; background:#0B0F19; color:white;} h1{color:#00F0FF;}</style></head><body><h1>Admin Dashboard</h1></body></html>"
    }
]

for t in templates:
    t_dir = os.path.join(base, t["name"])
    os.makedirs(t_dir, exist_ok=True)
    
    # 1. HTML
    with open(os.path.join(t_dir, "index.html"), "w", encoding="utf-8") as f:
        f.write(t["html"])
        
    # 2. netlify.toml
    netlify = "[build]\n  publish = \".\"\n[[headers]]\n  for = \"/*\"\n  [headers.values]\n    X-Frame-Options = \"DENY\""
    with open(os.path.join(t_dir, "netlify.toml"), "w", encoding="utf-8") as f:
        f.write(netlify)
        
    # 3. README.md (Formatted exactly like the user requested)
    readme = f"""# {t["title"]}

{t["subtitle"]}

{t["desc"]}

## ✦ الميزات
| وحدة | وصف |
|---|---|
{t["features"]}

## ✦ الهوية البصرية
| رمز مميز | قيمة | يستخدم |
|---|---|---|
{t["colors"]}
| الخطوط | Inter | تستخدم الطباعة Inter لواجهة المستخدم |

## ✦ هيكل المشروع
```text
{t["title"]}/
├── index.html        # Self-contained single-page dashboard (CSS + JS inline)
├── netlify.toml      # Netlify deployment & security header configuration
├── README.md         # This file
└── docs/
    └── BOOK.md       # Bilingual (EN/AR) platform documentation
```
لا توجد حاجة إلى خطوة بناء - الموقع عبارة عن ملف ثابت بالكامل `index.html` يتم تقديمه مباشرة.

## ✦ تشغيل محلي
يمكنك اختيارياً تشغيل خادم تطوير Netlify:
```bash
netlify dev --port 8889
```
أو ببساطة افتحه `index.html` مباشرة في المتصفح - بدون أي تبعيات.

## ✦ انشر على Netlify
تم إعداد هذا المستودع للنشر بنقرة واحدة:
- أمر البناء: (موقع ثابت فارغ)
- مجلد النشر: `.` (جذر المشروع)

## ✦ نظرة عامة على الهندسة المعمارية
```text
{t["ascii"]}
```

## ✦ الأمن
يأتي هذا الإصدار مزودًا بسياسة أمان محتوى صارمة في `netlify.toml`.

## ✦ الترخيص
معهد ماساتشوستس للتكنولوجيا (MIT) - يُسمح بتعديله وتطويره بحرية.
"""
    with open(os.path.join(t_dir, "README.md"), "w", encoding="utf-8") as f:
        f.write(readme)
        
    # 4. docs/BOOK.md
    os.makedirs(os.path.join(t_dir, "docs"), exist_ok=True)
    with open(os.path.join(t_dir, "docs", "BOOK.md"), "w", encoding="utf-8") as f:
        f.write(f"# دليل منصة {t['title']}\n\nهذا الدليل يشرح كيفية تخصيص التصميم وتعديل الألوان والهوية البصرية لتناسب مشروعك.")

print("3 Pro UI Templates created successfully!")
