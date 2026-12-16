import pandas as pd
import sqlite3
import matplotlib.pyplot as plt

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
        axes[index].grid(True, linestyle=":", alpha=0.5)  # شبكة مربعات خفيفةw

     plt.tight_layout()  # تنظيم العرض
     plt.subplots_adjust(top=0.90, hspace=0.55)  # مسافة فاصلة واسعة ومنظمة (0.55) بين كل رسمة والتانية
     plt.show()
def describe(data:pd.DataFrame):#بنوصف الداتا لاكتشاف الاخطاء
    print(data.describe().T.to_string())#تعرض ملخص رياضي لقيم الاعمده
    data.info()#انواع البيانات بكل عمود
    print(data.isnull().sum())#عدد القيم الفارغه بكل عمود
    print(data.duplicated().sum())#عدد القيم المتكرره
def clean(data:pd.DataFrame):
    data=data.drop_duplicates()
    cat_code = {
    # Food
    'Food': 'FOOD', 'food': 'FOOD', ' Food ': 'FOOD', ' food ': 'FOOD',
    
    # Milk Products
    'Milk Products': 'MILK', ' Milk Products ': 'MILK', 'Milk Product': 'MILK',
    'milk product': 'MILK', 'milk products': 'MILK', ' milk products ': 'MILK',
    
    # Butchers
    'Butchers': 'BUT', 'Butcher': 'BUT', ' Butchers ': 'BUT',
    'butchers': 'BUT', ' butchers ': 'BUT', 'butcher': 'BUT',
    
    # Patisserie
    'Patisserie': 'PAT', ' Patisserie ': 'PAT', 'patisserie': 'PAT',
    ' patisserie ': 'PAT', 'Patisseri': 'PAT',
    
    # Beverages
    'Beverages': 'BEV', 'beverages': 'BEV', ' Beverages ': 'BEV', 'Beverage': 'BEV',
    
    # Furniture
    'Furniture': 'FUR', 'furniture': 'FUR', ' Furniture ': 'FUR', 'Furnitur': 'FUR',
    
    # Electric household essentials
    'Electric household essentials': 'EHE', 'electric household essentials': 'EHE',
    'Electric household essential': 'EHE', ' Electric household essentials ': 'EHE',
    ' Electric household essentials': 'EHE', ' electric household essentials ': 'EHE',
    
    # Computers and electric accessories
    'Computers and electric accessories': 'CEA', 'computers and electric accessories': 'CEA',
    ' Computers and electric accessories ': 'CEA', 'Computers and electric accessorie': 'CEA'
}
    code_to_cat = {
    'FOOD': 'Food', 'MILK': 'Milk Products', 'BUT': 'Butchers',
    'PAT': 'Patisserie', 'BEV': 'Beverages', 'FUR': 'Furniture',
    'EHE': 'Electric household essentials',
    'CEA': 'Computers and electric accessories'
}
    data['code'] = data['Category'].map(cat_code)
    data['Category'] = data['code'].map(code_to_cat)
    data['Customer ID'] = data['Customer ID'].str.strip().str.upper()
    price_id = {
        5.0: '1',   6.5: '2',   8.0: '3',   9.5: '4',   11.0: '5',
        12.5: '6',  14.0: '7',  15.5: '8',  17.0: '9',  18.5: '10',
        20.0: '11', 21.5: '12', 23.0: '13', 24.5: '14', 26.0: '15',
        27.5: '16', 29.0: '17', 30.5: '18', 32.0: '19', 33.5: '20',
        35.0: '21', 36.5: '22', 38.0: '23', 39.5: '24', 41.0: '25'

}
    
    q1=data['Quantity'].quantile(0.25)
    q3=data['Quantity'].quantile(0.75)
    IQR=q3-q1
    max=q3+(1.5*IQR)
   
    data=data[(data['Quantity'].isna())|((data['Quantity']>0)) &(data['Quantity']<=max)]
    data['Quantity']=data['Quantity'].fillna(data["Quantity"].median())

    
   
         
    item_num = data['Item'].str.replace('-', '_').str.split('_').str[1].astype(float)
    data['Price Per Unit'] = data['Price Per Unit'].where(data['Item'].isna(),5.0 + (item_num - 1) * 1.5)
    data['Price Per Unit']=data['Price Per Unit'].fillna(data['Total Spent']/data["Quantity"])

    
    calc_price = 5.0 + (item_num - 1) * 1.5
    data["Price Per Unit"] = calc_price.fillna(data["Price Per Unit"])

    # نشيل أي سعر سالب أو صفر عشان نجيبه من Total Spent / Quantity لو متاح
    data.loc[data["Price Per Unit"] <= 0, "Price Per Unit"] = None
    data["Price Per Unit"] = data["Price Per Unit"].fillna(data["Total Spent"] / data["Quantity"])

    # 3. لو Item فاضي، نركبه بس لو السعر ليه رقم في price_id والكود موجود
    p_code = data["Price Per Unit"].round(1).map(price_id)
    new_item = "Item_" + p_code + "_" + data["code"]
    new_item = new_item.where(p_code.notna() & data["code"].notna())
    data["Item"] = data["Item"].fillna(new_item)

    # 4. نحذف الصف اللي لسه ناقصه Item أو Price Per Unit، ونظبط Total Spent
    data = data.dropna(subset=["Item", "Price Per Unit"])
    data["Item"] = data["Item"].str.strip().str.replace("-", "_", regex=False)
    data["Total Spent"] = data["Price Per Unit"] * data["Quantity"]
     
   
    
    cols2=['Payment Method','Location']
    for b in cols2:
              data[b]=data[b].str.strip().str.title()
              data[b]=data[b].replace({"Creditcard":"Credit Card","Wallet":"Digital Wallet","On-Line":"Online","In-Store":"In Store"})
              
              
              data[b]=data[b].fillna(data[b].mode()[0])# نملا الفارغ بهذا العمودان بالاكثر تكرارا
     # 1. نوحّد الحروف لصغيرة ونشيل المسافات
    data["Discount Applied"] = data["Discount Applied"].astype(str).str.strip().str.lower()

    # 2. نحول كل الأشكال المتنوعة (بما فيها "nan" النصية) لـ 1 و 0 و NaN
    data["Discount Applied"] = data["Discount Applied"].map({
    "true": 1, "yes": 1, "1": 1,
    "false": 0, "no": 0, "0": 0}) 
    data["Discount Applied"] = data["Discount Applied"].fillna(data["Discount Applied"].mode()[0]).astype(int)

    data["Order Size"]=data["Order Size"].map({"Small Order":0,"Large Order":1})
    data["Order Size"]=data["Order Size"].fillna(data["Order Size"].mode()[0])
    
    data = data.drop(columns=['code'])
        # 1. توحيد كل أشكال التواريخ وتحويل التواريخ المستحيلة (زي 30 فبراير) لـ NaT
    data['Transaction Date'] = pd.to_datetime(data['Transaction Date'].str.strip(), format='mixed', errors='coerce')

    # 2. حذف التواريخ المستحيلة أو اللي في المستقبل (بعد تاريخ النهاردة) أو القديمة الوهمية (قبل 2022)
    today = pd.Timestamp.today()
    data = data[data['Transaction Date'].notna() & (data['Transaction Date'] >= '2022-01-01') & (data['Transaction Date'] <= today)]

    # 3. تحويل الشكل النهائي لنص موحد (YYYY-MM-DD) عشان يتخزن نضيف في SQLite من غير أصفار الساعة
    data['Transaction Date'] = data['Transaction Date'].dt.strftime('%Y-%m-%d')
    data=data.drop_duplicates()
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
    data.to_sql("clean_version",conn,if_exists="replace",index=False)
   
    return data
   

def main():
 try:
  df= read_save_unclean("data_dirty_v2.csv")# قبل التنضيف
  visualize_before(df)#نعملها رسم بياني
  describe(df)# نوصفها رياضيا
  df2=clean(df)# الداتا بعد التنضيف
  visualize_after(df2)#نعملها رسم بياني للمقارنه
  random_sample(df2)
  save_clean(df2)#حفظ الجدول للدتا بعد لتنضيف
  conn.close()
 finally:
      conn.close()
  
#تشغيل الكود
main()