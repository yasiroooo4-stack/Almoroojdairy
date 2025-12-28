# 🥛 نظام ذكاء اصطناعي لإدارة استلام الحليب

## شركة المروج للألبان
**Almorooj Dairy - AI-Powered Milk Collection System**

---

## 📖 نظرة عامة

نظام ذكي متكامل لأتمتة عملية استلام وتسجيل الحليب من المربين باستخدام تقنيات الذكاء الاصطناعي، التعرف البصري على النصوص (OCR)، وإنترنت الأشياء (IoT).

### 🎯 الأهداف الرئيسية

- ✅ **التعرف التلقائي** على كود المربي من الدلو باستخدام OCR
- ⚖️ **قياس أوتوماتيكي** للكمية والجودة ونسبة الدهون
- 💾 **التسجيل الفوري** في قاعدة البيانات
- 📊 **تقارير وتحليلات** شاملة ومتقدمة
- 🔮 **التنبؤ بالإنتاج** باستخدام الذكاء الاصطناعي

---

## 🏗️ المكونات التقنية

### 1. 📷 الكاميرات عالية الدقة
- تصوير الدلو عند نقطة الاستلام
- دعم الإضاءة المنخفضة
- تكامل مع نظام OCR

### 2. 🤖 خوارزميات التعرف على النصوص (OCR)
- **Tesseract OCR** للمعالجة المحلية
- **Azure Computer Vision** (اختياري) للسحابة
- معالجة متقدمة للصور
- دعم اللغتين العربية والإنجليزية

### 3. ⚖️ أجهزة القياس المتصلة (IoT)
- حساسات الوزن الرقمية
- أجهزة تحليل الدهون والجودة
- قياس درجة الحرارة
- اتصال عبر بروتوكول MQTT

### 4. 🧠 نظام الذكاء الاصطناعي
- دمج البيانات من جميع المصادر
- التنبؤ بكميات الإنتاج
- تحليل جودة الحليب
- كشف القيم الشاذة

### 5. 💻 واجهة الإدارة ولوحة التحكم
- عرض البيانات لحظياً
- تقارير تفصيلية وإحصائيات
- رسوم بيانية تفاعلية
- واجهة عربية سهلة الاستخدام

### 6. 💾 قاعدة البيانات والـ Backend
- PostgreSQL لتخزين البيانات
- FastAPI للـ REST API
- SQLAlchemy ORM
- مصادقة وأمان متقدم

---

## 🛠️ التقنيات المستخدمة

### Backend
- **Python 3.11+** - اللغة الأساسية
- **FastAPI** - إطار عمل الـ API
- **PostgreSQL** - قاعدة البيانات
- **SQLAlchemy** - ORM
- **Pydantic** - التحقق من البيانات

### AI & Computer Vision
- **TensorFlow / PyTorch** - التعلم الآلي
- **OpenCV** - معالجة الصور
- **Tesseract OCR** - التعرف على النصوص
- **scikit-learn** - الخوارزميات

### IoT
- **MQTT Protocol** - التواصل مع الأجهزة
- **Paho MQTT** - عميل MQTT
- **Eclipse Mosquitto** - MQTT Broker

### Frontend
- **React 18** - إطار العمل
- **Vite** - أداة البناء
- **Material-UI (MUI)** - مكتبة المكونات
- **Chart.js** - الرسوم البيانية
- **Axios** - HTTP Client

### DevOps
- **Docker** - الحاويات
- **Docker Compose** - إدارة الخدمات
- **GitHub Actions** - CI/CD (اختياري)

---

## 📂 هيكل المشروع

```
Almoroojdairy/
├── 📁 backend/               # الخادم والـ API
│   ├── api/                  # نقاط النهاية
│   │   ├── main.py          # التطبيق الرئيسي
│   │   └── routes/          # المسارات
│   ├── database/            # قاعدة البيانات
│   │   ├── models.py        # النماذج
│   │   └── connection.py    # الاتصال
│   └── services/            # الخدمات
│
├── 📁 ocr-module/           # وحدة التعرف البصري
│   ├── preprocessing/       # معالجة الصور
│   │   └── image_processor.py
│   └── extraction/          # استخراج الأكواد
│       └── code_extractor.py
│
├── 📁 ai-engine/            # محرك الذكاء الاصطناعي
│   ├── data-integration/    # دمج البيانات
│   │   └── integrator.py
│   ├── models/              # نماذج التنبؤ
│   │   └── predictor.py
│   └── validation/          # التحقق
│
├── 📁 iot-integration/      # ربط IoT
│   ├── mqtt-broker/         # إعدادات MQTT
│   └── sensors-client/      # عميل الحساسات
│       └── mqtt_client.py
│
├── 📁 frontend/             # الواجهة الأمامية
│   └── dashboard/           # لوحة التحكم
│       ├── src/
│       │   ├── pages/       # الصفحات
│       │   ├── components/  # المكونات
│       │   └── App.jsx
│       ├── package.json
│       └── vite.config.js
│
├── 📁 hardware/             # الأجهزة
│   ├── camera-setup/        # إعدادات الكاميرات
│   └── sensors/             # الحساسات
│
├── 📁 docker/               # Docker
│   ├── Dockerfile.backend
│   ├── Dockerfile.frontend
│   └── docker-compose.yml
│
├── 📁 tests/                # الاختبارات
│   ├── unit/
│   └── integration/
│
├── 📁 docs/                 # التوثيق
│   ├── architecture.md
│   ├── api-documentation.md
│   └── user-guide.md
│
├── .env.example             # متغيرات البيئة
├── .gitignore
├── requirements.txt         # متطلبات Python
├── LICENSE
└── README.md
```

---

## 🚀 التثبيت والتشغيل

### المتطلبات الأساسية

- **Python 3.11+**
- **Node.js 18+**
- **PostgreSQL 15+**
- **Docker & Docker Compose** (اختياري)
- **Tesseract OCR**

### 1️⃣ استنساخ المشروع

```bash
git clone https://github.com/yasiroooo4-stack/Almoroojdairy.git
cd Almoroojdairy
```

### 2️⃣ إعداد Backend

```bash
# إنشاء بيئة افتراضية
python -m venv venv
source venv/bin/activate  # Linux/Mac
# أو
venv\Scripts\activate  # Windows

# تثبيت المتطلبات
pip install -r requirements.txt

# نسخ ملف البيئة
cp .env.example .env

# تعديل .env بالإعدادات الخاصة بك
nano .env

# تهيئة قاعدة البيانات
python -c "from backend.database.connection import init_db; init_db()"

# تشغيل الخادم
uvicorn backend.api.main:app --reload --host 0.0.0.0 --port 8000
```

الـ API سيعمل على:  http://localhost:8000

التوثيق التفاعلي: http://localhost:8000/docs

### 3️⃣ إعداد Frontend

```bash
cd frontend/dashboard

# تثبيت المتطلبات
npm install

# تشغيل في وضع التطوير
npm run dev

# أو للبناء
npm run build
```

لوحة التحكم ستعمل على: http://localhost:3000

### 4️⃣ التشغيل باستخدام Docker (موصى به)

```bash
# بناء وتشغيل جميع الخدمات
docker-compose -f docker/docker-compose.yml up -d

# عرض السجلات
docker-compose -f docker/docker-compose.yml logs -f

# إيقاف الخدمات
docker-compose -f docker/docker-compose.yml down
```

**الخدمات:**
- Backend API:  http://localhost:8000
- Frontend: http://localhost:3000
- PostgreSQL: localhost:5432
- MQTT Broker: localhost:1883
- pgAdmin: http://localhost:5050

---

## 📊 الاستخدام

### 1. تسجيل مربي جديد

```bash
curl -X POST http://localhost:8000/api/farmers/ \
  -H "Content-Type: application/json" \
  -d '{
    "code": "MRB-001",
    "name": "ياسر كشوب",
    "phone": "+96899694906",
    "location": "صلاله"
  }'
```

### 2. مسح كود المربي (OCR)

```python
from ocr_module.extraction.code_extractor import CodeExtractor

extractor = CodeExtractor()
result = extractor.extract_with_details("bucket_image.jpg")
print(result)
```

### 3. تسجيل عملية استلام

```bash
curl -X POST http://localhost:8000/api/collections/ \
  -H "Content-Type: application/json" \
  -d '{
    "farmer_code": "MRB-001",
    "quantity": 150.5,
    "fat_percentage": 3.8,
    "quality_score": 95.5,
    "temperature": 4.5
  }'
```

### 4. إرسال بيانات من IoT

```python
from iot_integration.sensors_client.mqtt_client import AlmoroojMQTTClient

mqtt = AlmoroojMQTTClient()
mqtt.connect()
mqtt.publish_weight_data("MRB-001", 150.5)
mqtt.publish_quality_data("MRB-001", 3.8, 95.5, 4.5)
```

---

## 🧪 الاختبارات

```bash
# تشغيل جميع الاختبارات
pytest

# اختبارات محددة
pytest tests/unit/test_ocr.py

# مع التغطية
pytest --cov=backend --cov-report=html
```

---

## 📈 خارطة الطريق

- [x] إعداد البنية التحتية الأساسية
- [x] تطوير Backend API
- [x] تطوير وحدة OCR
- [x] ربط أجهزة IoT
- [x] بناء محرك الذكاء الاصطناعي
- [x] تطوير لوحة التحكم
- [ ] تطبيق الجوال (مستقبلاً)
- [ ] نظام المصادقة والصلاحيات
- [ ] التقارير المتقدمة والتصدير
- [ ] نشر السحابي (Cloud Deployment)
- [ ] تحسينات الأمان
- [ ] دعم لغات إضافية

---

## 👥 الفريق

**شركة المروج للألبان**  
Almorooj Dairy Company

---

## 📄 الترخيص

هذا المشروع مرخص بموجب MIT License

---

## 📞 التواصل والدعم

- 🌐 الموقع: almoroojdairy.com
- 📧 البريد: yasirkashoobit@almoroojdairy.om
- 📱 الهاتف: +968-99694906

---

## 🙏 شكر وتقدير

نشكر جميع المساهمين والمطورين الذين ساهموا في إنجاح هذا المشروع.

<div align="center">

**صُنع بـ ❤️ في سلطنة عمان**

🥛 **شركة المروج للألبان** 🥛

</div>
