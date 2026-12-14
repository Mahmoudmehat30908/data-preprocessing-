import pandas as pd
import sqlite3
import matplotlib.pyplot as plt
import seaborn as sns
conn=sqlite3.connect("database.db")# نصنع ملف الداتا بيز الي هنضيف في الجداول
def read_save_unclean(file):
    df=pd.read_csv(file)#تقرا الداتا الي بها اخطا من ملف الاكسل
    df.to_sql("unclean_version",conn,if_exists="replace",index=False)#تاخد الداتا الي فيها اخطاء وتضيفها في جدول بداخل الدات بيز

    return df
def visualize_before(data:pd.DataFrame):
     num_col = ["Price Per Unit", "Quantity", "Total Spent"]  # الأعمدة اللي هنوضح فيها القيم قبل التنظيف
     fig, axes = plt.subplots(3, 1, figsize=(11, 8.5))  # شيلنا sharex=True وزودنا الطول لـ 8.5 عشان كل رسمة تاخد راحتها
     axes: list[plt.Axes]  # معلومة مساعدة لـ VS Code

     fig.suptitle("Numeric Columns Distribution (Before Cleaning)", fontsize=14, fontweight="bold")  # العنوان الرئيسي للصفحة

     for index, i in enumerate(num_col):
        axes[index].plot(data[i].iloc[:100].values, marker="o", markersize=4, linewidth=1.5, color="#1f77b4")  # رسمة كل عمود
        axes[index].axhline(0, color="red", linestyle="--", linewidth=1.2)  # خط يفصل الموجب عن السالب
        axes[index].set_title(i, fontsize=11, fontweight="bold", pad=8)  # اسم كل رسمة بمسافة خفيفة فوقها
        axes[index].set_ylabel(i, fontsize=9, fontweight="bold")  # اسم المحور الرأسي
        axes[index].set_xlabel("Row Index", fontsize=8, color="#444444")  # اسم محور X تحت كل رسمة بخط صغير وهادي
        axes[index].grid(True, linestyle=":", alpha=0.5)  # شبكة مربعات خفيفة

     plt.tight_layout()  # تنظيم العرض
     plt.subplots_adjust(top=0.90, hspace=0.55)  # مسافة فاصلة واسعة ومنظمة (0.55) بين كل رسمة والتانية
     plt.show()
def describe(data:pd.DataFrame):#بنوصف الداتا لاكتشاف الاخطاء
    print(data.describe().T.to_string())#تعرض ملخص رياضي لقيم الاعمده
    data.info()#انواع البيانات بكل عمود
    print(data.isnull().sum())#عدد القيم الفارغه بكل عمود
    print(data.duplicated().sum())#عدد القيم المتكرره
def clean(data:pd.DataFrame):
     
     data["Item"]=data["Item"].fillna("no_item")
     cols=["Price Per Unit"	,"Quantity"	]#الاعمده الي عايزين نعمل عليها نفس عمليه التنضيف
     for i in cols:
         data[i]=data[i].fillna(data[i].median())#نملي بالوسيط 
         Q1=data[i].quantile(0.25)
         Q3=data[i].quantile(0.75)
         IQR=Q3-Q1
         max_i=Q3+(1.5*IQR )#القيمه القصوي المنطقيه قبل التضخم 
         data=data[(data[i]>0)&(data[i]<=max_i)]# نحذف القيم الخطا اي الاقل من 0 والاعلي من الحد الاقصي المنطقي الطبيعي
         
     data["Total Spent"]=data["Price Per Unit"]*data["Quantity"]
     
    
     cols2=['Payment Method','Location']
     for b in cols2:
              data[b]=data[b].fillna(data[b].mode()[0])# نملا الفارغ بهذا العمودان بالاكثر تكرارا
     # 1. نوحّد الحروف لصغيرة ونشيل المسافات
     data["Discount Applied"] = data["Discount Applied"].astype(str).str.strip().str.lower()

    # 2. نحول كل الأشكال المتنوعة (بما فيها "nan" النصية) لـ 1 و 0 و NaN
     data["Discount Applied"] = data["Discount Applied"].map({
    "true": 1, "yes": 1, "1": 1,
    "false": 0, "no": 0, "0": 0}) 
     data["Discount Applied"] = data["Discount Applied"].fillna(data["Discount Applied"].mode()[0]).astype(int)
     data["Order Size"]=data["Order Size"].fillna(data["Order Size"].mode()[0])
     values2=data["Order Size"].unique()
     data["Order Size"]=data["Order Size"].map({values2[0]:1,values2[1]:0})
     return data
def visualize_after(data:pd.DataFrame):#لعرض الرسومات البيانيه بعد التنضيف 
             num_col = ["Price Per Unit", "Quantity", "Total Spent"]  # الأعمدة اللي هنوضح فيها القيم قبل التنظيف
             fig, axes = plt.subplots(3, 1, figsize=(11, 8.5))  # شيلنا sharex=True وزودنا الطول لـ 8.5 عشان كل رسمة تاخد راحتها
             axes: list[plt.Axes]  # معلومة مساعدة لـ VS Code
        
             fig.suptitle("Numeric Columns Distribution (After Cleaning)", fontsize=14, fontweight="bold")  # العنوان الرئيسي للصفحة
        
             for index, i in enumerate(num_col):
                axes[index].plot(data[i].iloc[:100].values, marker="o", markersize=4, linewidth=1.5, color="#1f77b4")  # رسمة كل عمود
                axes[index].axhline(0, color="red", linestyle="--", linewidth=1.2)  # خط يفصل الموجب عن السالب
                axes[index].set_title(i, fontsize=11, fontweight="bold", pad=8)  # اسم كل رسمة بمسافة خفيفة فوقها
                axes[index].set_ylabel(i, fontsize=9, fontweight="bold")  # اسم المحور الرأسي
                axes[index].set_xlabel("Row Index", fontsize=8, color="#444444")  # اسم محور X تحت كل رسمة بخط صغير وهادي
                axes[index].grid(True, linestyle=":", alpha=0.5)  # شبكة مربعات خفيفة
        
             plt.tight_layout()  # تنظيم العرض
             plt.subplots_adjust(top=0.90, hspace=0.55)  # مسافة فاصلة واسعة ومنظمة (0.55) بين كل رسمة والتانية
             plt.show()
def random_sample(data:pd.DataFrame):#لسحب عينه من الداتا لتاكيد تنضيف تلك الداتا
     print(data.sample(n=20,random_state=42))
def save_clean(data:pd.DataFrame):# حفظ الداتا بعد التنضيف
    data.to_sql("clean",conn,if_exists="replace",index=False)
    return data
def main():
  df= read_save_unclean("data_dirty_v2.csv")# قبل التنضيف
  visualize_before(df)#نعملها رسم بياني
  describe(df)# نوصفها رياضيا
  df2=clean(df)# الداتا بعد التنضيف
  visualize_after(df2)#نعملها رسم بياني للمقارنه
  random_sample(df2)
  save_clean(df2)#حفظ الجدول للدتا بعد لتنضيف
#تشغيل الكود

main()