# ✅ Data Analysis Projects

## 📂 Project 1: Data Cleaning & Preprocessing
```python
import pandas as pd

# قراءة ملف CSV (ممكن تغير الاسم لملفك الحقيقي)
df = pd.read_csv("data.csv")

# ✅ خطوات التنظيف (To-Do List)
# - [x] إزالة القيم المفقودة
# - [x] إزالة التكرارات
# - [ ] التعامل مع القيم الشاذة (Outliers)

# إزالة القيم المفقودة
df = df.dropna()

# إزالة التكرارات
df = df.drop_duplicates()

# حفظ ملف جديد نظيف
df.to_csv("cleaned_data.csv", index=False)

print("Data cleaning completed. File saved as cleaned_data.csv")
```

---

## 📂 Project 2: Exploratory Data Analysis (EDA)
```python
import pandas as pd
import matplotlib.pyplot as plt

# قراءة البيانات
eda_df = pd.read_csv("cleaned_data.csv")

# ✅ خطوات التحليل (To-Do List)
# - [x] حساب إحصائيات أساسية
# - [x] استخراج الارتباطات بين المتغيرات
# - [x] رسم Histogram
# - [x] رسم Scatter Plot
# - [ ] إنشاء Boxplot للتوزيع

# إحصائيات بسيطة
print("Mean values:\n", eda_df.mean(numeric_only=True))
print("Correlation:\n", eda_df.corr(numeric_only=True))

# رسم هيستوجرام لأول عمود رقمي
eda_df.select_dtypes(include="number").iloc[:,0].hist()
plt.title("Histogram")
plt.savefig("histogram.png")
plt.close()

# رسم scatter plot لأول عمودين رقميين
cols = eda_df.select_dtypes(include="number").columns
if len(cols) >= 2:
    eda_df.plot.scatter(x=cols[0], y=cols[1])
    plt.title("Scatter Plot")
    plt.savefig("scatter_plot.png")
    plt.close()

print("EDA completed. Plots saved as histogram.png and scatter_plot.png")
```

---

## 📂 Project 3: Sales Dashboard (Python)
```python
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# إنشاء بيانات وهمية
np.random.seed(42)
sales_data = pd.DataFrame({
    "Month": pd.date_range(start="2023-01-01", periods=12, freq="M"),
    "Revenue": np.random.randint(1000, 5000, size=12),
    "Orders": np.random.randint(50, 200, size=12),
    "Customers": np.random.randint(20, 100, size=12)
})

# ✅ خطوات التحليل (To-Do List)
# - [x] إنشاء بيانات وهمية
# - [x] حساب KPIs (الإيرادات – الطلبات – العملاء)
# - [x] رسم اتجاه الإيرادات
# - [ ] إنشاء Dashboard تفاعلي بـ Power BI أو Streamlit

# حساب KPIs
print("Total Revenue:", sales_data["Revenue"].sum())
print("Total Orders:", sales_data["Orders"].sum())
print("Unique Customers:", sales_data["Customers"].sum())

# رسم خط الاتجاه للإيرادات
sales_data.plot(x="Month", y="Revenue", kind="line", marker="o", title="Monthly Revenue")
plt.savefig("revenue_trend.png")
plt.close()

print("Sales dashboard completed. Chart saved as revenue_trend.png")
```
