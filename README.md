<!-- cover-section:start -->
<p align="center"><img src="docs/cover.png" alt="منظّف بيانات إكسل — Excel Data Cleaner" width="100%"></p>

## منظّف بيانات إكسل — Excel Data Cleaner

**Live demo:** https://alrfide.github.io/excel-data-cleaner/


أداة تنظّف ملفات Excel/CSV الفوضوية كما يرسلها العملاء فعلاً.

### المشكلة
مكررات ومسافات زائدة وأرقام عربية (١٢٣) وتطويل وخلايا ناقصة تفسد أي تحليل.

### الحل
تنظيف وتوحيد عربي تلقائي، ملف نظيف جاهز مع تقرير يوضح كل تغيير حدث.

### أمثلة ومميزات
- حذف المكررات، تحويل الأرقام العربية، إزالة التطويل والمسافات، تقرير تغييرات مفصّل.

**التقنيات:** Python، Excel/CSV.

> Cleans messy Excel/CSV files the way clients actually send them: duplicates, Arabic numerals, tatweel, stray spaces — outputs a clean file plus a full change report.

---
<!-- cover-section:end -->

# Excel Data Cleaner — منظّف بيانات إكسل

أداة بايثون تنظّف ملفات Excel/CSV الفوضوية كما يرسلها العملاء فعلاً، وتخرج ملفاً نظيفاً مع تقرير بالتغييرات.
A Python tool that cleans messy Excel/CSV files the way clients actually send them, and outputs a clean file plus a change report.

## ماذا تفعل؟ / What it does
- إزالة المسافات الزائدة وتوحيد النصوص العربية (حذف التطويل، تحويل الأرقام العربية ١٢٣ إلى 123)
- حذف الصفوف الفارغة والمكررة — حتى التكرار الذي يظهر فقط بعد التنظيف
- توحيد أرقام الهواتف اليمنية والدولية إلى صيغة `+967XXXXXXXXX`
- توحيد التواريخ المختلفة إلى صيغة ISO `YYYY-MM-DD`
- تقرير واضح: كم صفاً دخل وخرج، وكم هاتفاً وتاريخاً أُصلح

- Trims stray spaces, normalizes Arabic text (tatweel removal, Arabic-Indic digits → Western)
- Removes empty rows and duplicates — including duplicates that only appear after cleaning
- Normalizes Yemeni/international phone numbers to `+967XXXXXXXXX`
- Unifies mixed date formats to ISO `YYYY-MM-DD`
- Clear report: rows in/out, phones and dates fixed

## التشغيل / Usage
```bash
pip install openpyxl          # needed only for .xlsx files
python3 cleaner.py samples/messy_customers.csv -o cleaned.csv --report report.txt
python3 cleaner.py customers.xlsx -o cleaned.xlsx
python3 -m unittest discover -s tests   # run the test suite
```

## مثال حقيقي / Real example
`samples/messy_customers.csv` (7 صفوف فوضوية) ← `samples/cleaned_customers.csv` (4 صفوف نظيفة)
مع `samples/report.txt`. جرّبه بنفسك وقارن.

`samples/messy_customers.csv` (7 messy rows) → `samples/cleaned_customers.csv` (4 clean rows)
with `samples/report.txt`. Run it and compare.

## تحتاج تنظيف ملفك؟ / Need your file cleaned?
أنا عبد العليم الرفيد، مطور عربي من ذمار، اليمن. أنظّف ملفات Excel وأحوّل PDF إلى جداول
وأبني لوحات متابعة — تسليم سريع وسعر إطلاق منافس لأول العملاء.

I'm Abdulaleem Al-Rofaid, an Arabic developer from Dhamar, Yemen. I clean Excel files,
convert PDFs to tables, and build dashboards — fast delivery, launch pricing for first clients.

- Ureed: https://app.ureed.com/profile/251260
- Upwork: https://www.upwork.com/freelancers/~01c649544d95f430ce
- GitHub: https://github.com/alrfide

## الترخيص / License
MIT — استخدمه بحرية. / MIT — use it freely.

---

## اطلب نظاماً مشابهاً لنشاطك

أبني مواقع وأنظمة عربية RTL للمطاعم والمتاجر والعيادات والمعاهد: صفحة طلب واتساب، منيو QR، حجز مواعيد، لوحة تحكم، أو شات بوت دعم — بتصميم بهوية نشاطك وتسليم سريع.

- واتساب: https://wa.me/967771796368
- ملفي وخدماتي على Contra: https://contra.com/abdulaleem_alrfide_gvhbctkn
