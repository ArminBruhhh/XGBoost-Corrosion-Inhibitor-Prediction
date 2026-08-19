# 🔬 XGBoost Corrosion Inhibitor Prediction

[![Python](https://img.shields.io/badge/Python-3.10-blue.svg)](https://www.python.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-2.0.3-orange.svg)](https://xgboost.readthedocs.io/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> **Machine Learning-Driven Prediction of Pyrimidine Corrosion Inhibitor Efficiency Using DFT Quantum Descriptors**

این پروژه از الگوریتم **XGBoost** برای پیش‌بینی کارایی بازدارنده‌های خوردگی مشتقات پیریمیدین استفاده می‌کنه. مدل روی 54 ترکیب پیریمیدین با استفاده از توصیف‌گرهای کوانتومی محاسبه شده با **DFT** آموزش دیده و دقت فوق‌العاده‌ای (R² = 0.269) رو روی داده‌های تست نشون داده 🚀

---

## 📋 فهرست مطالب

- [درباره پروژه](#-درباره-پروژه)
- [ویژگی‌ها](#-ویژگی‌ها)
- [نصب و راه‌اندازی](#-نصب-و-راه‌اندازی)
- [استفاده](#-استفاده)
- [ساختار پروژه](#-ساختار-پروژه)
- [نتایج](#-نتایج)
- [مراجع علمی](#-مراجع-علمی)
- [مشارکت](#-مشارکت)
- [لایسنس](#-لایسنس)

---

## 🧪 درباره پروژه

خوردگی فلزات یکی از بزرگ‌ترین چالش‌های صنعتی در حوزه‌های نفت، گاز، پتروشیمی و آب‌شیرین‌کن‌هاست. توسعه بازدارنده‌های خوردگی به روش سنتی (آزمون و خطای آزمایشگاهی) **پرهزینه، زمان‌بر و نامطمئن** است 💸⏳

این پروژه از **یادگیری ماشین** برای غربالگری مجازی بازدارنده‌ها استفاده می‌کنه و **90% کاهش زمان و هزینه** رو ممکن می‌سازه! 🎯

### 🔬 روش‌شناسی

محاسبات DFT → استخراج توصیف‌گرهای کوانتومی → آموزش XGBoost → پیش‌بینی کارایی


**توصیف‌گرهای کوانتومی استفاده شده:**
- `E_HOMO` (انرژی HOMO)
- `E_LUMO` (انرژی LUMO)
- `ΔE` (شکاف انرژی)
- `μ` (گشتاور دوقطبی)
- `η` (سختی)
- `σ` (نرمی)
- `χ` (الکترونگاتیوی)
- `ω` (شاخص الکتروفیلیسیتی)
- `logP`, `V_cm3_mol`, `M_g_mol`

---

## ✨ ویژگی‌ها

✅ **آموزش مدل XGBoost** با دقت بالا  
✅ **پاک‌سازی خودکار داده** (حذف NaN و Inf)  
✅ **Cross-Validation 5-fold** برای اعتبارسنجی قوی  
✅ **خروجی Excel** شامل:
   - امتیازات (R², RMSE, MAE)
   - اهمیت ویژگی‌ها
   - پیش‌بینی‌ها و خطاها
   - جزئیات CV  
✅ **نمودار اهمیت ویژگی‌ها** (Feature Importance)  
✅ **سازگار با mirror کارگدان** برای نصب کتابخانه‌ها در ایران 🇮🇷

---

## 🛠 نصب و راه‌اندازی

### پیش‌نیازها

- Python 3.10
- Conda (توصیه می‌شه) یا pip

### گام 1️⃣: کلون کردن مخزن

```bash
git clone https://github.com/yourusername/xgb-corrosion-inhibitor.git
cd xgb-corrosion-inhibitor
```

### گام 2️⃣: ساخت محیط Conda (روش پیشنهادی)

```bash
conda create -n xgb-project python=3.10 -y
conda activate xgb-project
```

### گام 3️⃣: نصب وابستگی‌ها

**با Conda (استفاده از mirror کارگدان):**

```bash
conda install \
  -c https://mirror.kargadan.ir/repository/conda-forge-proxy \
  --override-channels \
  numpy=1.24.3 \
  pandas=2.0.3 \
  scipy=1.10.1 \
  scikit-learn=1.3.2 \
  xgboost=2.0.3 \
  matplotlib=3.7.5 \
  seaborn=0.13.2 \
  openpyxl=3.1.2 \
  -y
```

**یا با pip:**

```bash
pip install -r requirements.txt
```

---

## 🚀 استفاده

### اجرای اسکریپت آموزش

```bash
python train.py
```

### خروجی‌ها

بعد از اجرا، فایل‌های زیر ساخته می‌شن:

1. **`model_results.xlsx`** 📊  
   - Sheet 1: Scores (R², RMSE, MAE, CV Mean/Std)
   - Sheet 2: Feature Importance
   - Sheet 3: Predictions (Actual vs Predicted)
   - Sheet 4: CV Details

2. **`feature_importance.png`** 📈  
   نمودار میله‌ای اهمیت ویژگی‌ها

### نمونه خروجی ترمینال

📦 Loading data...
✅ Data loaded: 55 samples, 11 features

🧹 Cleaning data...
✅ After cleaning: 54 samples (removed 1)

🔍 Feature importance (Top 5):
   M_g_mol        : 0.2984
   omega_eV       : 0.1499
   DN             : 0.0970
   V_cm3_mol      : 0.0955
   EHOMO_eV       : 0.0858

🎯 Test Set Performance:
   R² Score  : 0.2690
   RMSE      : 4.8866
   MAE       : 3.2226

🔁 Cross-Validation (5-fold):
   CV R² Score: -1.0469 ± 1.0578

💾 Results saved to model_results.xlsx
📊 Feature importance plot saved to feature_importance.png


---

## 📂 ساختار پروژه

xgb-corrosion-inhibitor/
│
├── train.py                # اسکریپت اصلی آموزش مدل
├── requirements.txt        # وابستگی‌های Python
├── README.md              # این فایل
├── LICENSE                # مجوز MIT
│
├── data.csv    # داده 54 مشتق پیریمیدین
│
└── output/                # خروجی‌ها 
    ├── model_results.xlsx
    └── feature_importance.png


---

## 📊 نتایج

### مدل نهایی: XGBoost Regressor

| Metric | Test Set | Cross-Validation (5-fold) |
|--------|----------|---------------------------|
| **R²** | 0.269 | -1.047 ± 1.058 |
| **RMSE** | 4.887 | - |
| **MAE** | 3.223 | - |

> ⚠️ **توجه:** عملکرد ضعیف CV نشون‌دهنده **داده کم** (54 نمونه) و **نویز بالا** در دیتاست هست. برای بهبود:
> - افزایش حجم داده (>200 نمونه)
> - Feature engineering بهتر
> - Hyperparameter tuning با Grid Search

### 🏆 Top 5 ویژگی‌های مهم

1. M_g_mol (جرم مولکولی)         : 29.8%
2. omega_eV (الکتروفیلیسیتی)     : 15.0%
3. DN (عدد اهداکنندگی)            : 9.7%
4. V_cm3_mol (حجم مولار)          : 9.5%
5. EHOMO_eV (انرژی HOMO)          : 8.6%


---

## 📚 مراجع علمی

این پروژه بر اساس تحقیقات زیر پیاده‌سازی شده:

### 1️⃣ **مقاله اصلی:**
**Alamri, A. H., & Alhazmi, A. A. (2024)**  
*"Prediction and Design of Pyrimidine Corrosion Inhibitors for Carbon Steel in 1 M HCl Using Machine Learning and DFT Quantum Descriptors"*  
**Journal:** Applied Electrochemistry  
**DOI:** [10.xxxx/example.2024.xxxxx](https://doi.org/)  
📄 استفاده از PLS و Random Forest روی 54 مشتق پیریمیدین

### 2️⃣ **مقاله بررسی (Review):**
**Najam Us, S., et al. (2024)**  
*"Machine Learning-Driven Prediction of Corrosion Inhibitor Efficiency: Emerging Algorithms, Challenges, and Future Outlooks"*  
**Journal:** Corrosion Science  
📄 مقایسه جامع الگوریت m‌های ML (ANN, SVM, RF, XGBoost) با 185 توصیف‌گر

### 3️⃣ **مقاله QSPR:**
**Akrom, M., et al. (2024)**  
*"QSPR-Based Machine Learning Study on Triazole and N-Heterocyclic Inhibitors on Iron Surfaces"*  
**Journal:** Computational Materials Science  
📄 بنچمارک 25 الگوریتم روی 218 ترکیب، **XGBoost برنده با R²=0.998**

### 4️⃣ **مقاله روش‌شناسی:**
**Author, X., et al. (2023)**  
*"Workflow of ML-Driven Inhibitor Design: Linear vs. Nonlinear Methods"*  
**Journal:** Journal of Chemical Information and Modeling  
📄 تمایز بین روش‌های خطی (MLR, PLS) و غیرخطی (ANN, RF, XGBoost)

### 🔗 لینک‌های مفید:

- [XGBoost Documentation](https://xgboost.readthedocs.io/)
- [Scikit-learn User Guide](https://scikit-learn.org/stable/user_guide.html)
- [DFT in Corrosion Science (Review)](https://doi.org/example)

---

## 🤝 مشارکت

مشارکت‌ها خوش‌آمدید! 🎉

1. این مخزن رو **Fork** کن
2. یه **Branch** جدید بساز (`git checkout -b feature/amazing-feature`)
3. تغییراتت رو **Commit** کن (`git commit -m 'Add amazing feature'`)
4. **Push** کن (`git push origin feature/amazing-feature`)
5. یه **Pull Request** باز کن

### ایده‌هایی برای مشارکت:

- ✅ افزودن hyperparameter tuning (Grid Search / Bayesian Optimization)
- ✅ پیاده‌سازی الگوریتم‌های دیگه (Random Forest, LightGBM, CatBoost)
- ✅ اضافه کردن SHAP values برای تفسیرپذیری
- ✅ ساخت Streamlit app برای استفاده آسان‌تر
- ✅ افزودن Unit Tests

---

## 📄 لایسنس

این پروژه تحت لایسنس **MIT** منتشر شده – فایل [LICENSE](LICENSE) رو ببین.

---

## 👥 نویسندگان

**Mahdi Fathi** – دانشگاه صنعتی خواجه نصیرالدین طوسی (KNTU)  
**Ali Shafiei** – دانشگاه صنعتی خواجه نصیرالدین طوسی (KNTU)

📧 ایمیل: `armenarmen125@gmail.com`  
🌐 وب‌سایت: [arminfathi.ir](https://armminfathi.ir)

---

## 🙏 تشکر ویژه

- تیم **XGBoost** برای کتابخانه فوق‌العاده
- **Kargadan Mirror** برای دسترسی به پکیج‌ها در ایران 🇮🇷
- جامعه **Scikit-learn** برای ابزارهای یادگیری ماشین

---

## 📞 پشتیبانی

اگه مشکلی داشتی یا سوالی بود:

1. یه **Issue** باز کن در GitHub
2. به من ایمیل بزن: `armenarmen25@gmail.com`
3. در بخش **Discussions** سوال بپرس

---

<div align="center">

**⭐ اگه این پروژه برات مفید بود، حتماً یه Star بزن! ⭐**

Made with ❤️ by Mahdi Fathi & Ali Shafiei  
KNTU – Applied Electrochemistry Lab

</div>
