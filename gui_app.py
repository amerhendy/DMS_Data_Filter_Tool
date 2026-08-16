import os
import tkinter as tk
from tkinter import filedialog, messagebox
import webbrowser  # مكتبة مدمجة لفتح الروابط والإيميل
import pandas as pd


def process_file():
    file_path = filedialog.askopenfilename(
        title="اختر ملف البيانات لفلترته",
        filetypes=[
            ("Excel Files", "*.xlsx *.xls"),
            ("CSV Files", "*.csv"),
            ("All Files", "*.*"),
        ],
    )

    if not file_path:
        return

    try:
        # 1. قراءة الملف حسب نوعه
        if file_path.endswith(".csv"):
            encodings = ["utf-8", "utf-8-sig", "cp1256", "latin1"]
            df = None
            for encoding in encodings:
                try:
                    df = pd.read_csv(file_path, encoding=encoding)
                    break
                except UnicodeDecodeError:
                    continue
            if df is None:
                raise Exception(
                    "لم يتمكن البرنامج من قراءة ترميز الملف، يرجى حفظه بصيغة Excel أو CSV UTF-8"
                )
        else:
            df = pd.read_excel(file_path)

        # تنظيف أسماء الأعمدة من أي مسافات زائدة
        df.columns = df.columns.str.strip()

        # 2. البحث الذكي عن عمود التاريخ في رؤوس الأعمدة
        date_column = None
        for col in df.columns:
            if "تاريخ" in str(col) or "date" in str(col).lower():
                date_column = col
                break

        if date_column:
            # تحويل عمود التاريخ إلى صيغة تاريخ صالحة معالجة للأخطاء
            parsed_date = pd.to_datetime(df[date_column], errors="coerce")

            df["التاريخ_المعدل"] = parsed_date.dt.date

            # استخراج اليوم والشهر والسنة في أعمدة منفصلة
            df["اليوم"] = parsed_date.dt.day.astype("Int64")
            df["الشهر"] = parsed_date.dt.month.astype("Int64")
            df["السنة_المستخرجة"] = parsed_date.dt.year.astype("Int64")
        else:
            df["التاريخ_المعدل"] = "لم يتم تحديد عمود التاريخ الأصلي"
            df["اليوم"] = None
            df["الشهر"] = None
            df["السنة_المستخرجة"] = None

        # 3. حذف الصفوف المكررة تماماً من البيانات
        df = df.drop_duplicates()

        # 4. الفلترة بالكلمات المفتاحية في باقي الصفوف
        def filter_keywords(row):
            row_text = " ".join(map(str, row))
            has_board = (
                "مجلس الإدارة" in row_text
                or "مجلس الادارة" in row_text
                or "مجلس اداره" in row_text
            )
            has_followup = "المتابعة" in row_text or "المتابعه" in row_text
            return has_board or has_followup

        mask = df.apply(filter_keywords, axis=1)
        df_cleaned = df[mask]

        # 5. تحديد مسار حفظ الملف الجديد
        folder = os.path.dirname(file_path)
        output_file = os.path.join(folder, "ملف_معدل_وجاهز.xlsx")

        # 6. حفظ الملف وتعديل الـ Layout الخاص بورقة الإكسيل لتصبح Right-to-Left
        with pd.ExcelWriter(output_file, engine="openpyxl") as writer:
            df_cleaned.to_excel(writer, index=False, sheet_name="البيانات المفلترة")

            workbook = writer.book
            worksheet = writer.sheets["البيانات المفلترة"]
            worksheet.views.sheetView[0].showGridLines = True
            worksheet.sheet_properties.pageSetUpPr.fitToPage = True
            worksheet.sheet_view.rightToLeft = True

        status_msg = (
            f"تم التعرف على عمود التاريخ الأصلي بمسمى: ({date_column})\nوتم استخراج اليوم والشهر والسنة بنجاح."
            if date_column
            else "⚠️ لم يتم العثور على عمود باسم 'التاريخ'."
        )

        messagebox.showinfo(
            "تمت العملية بنجاح",
            f"تمت الفلترة وتعديل اتجاه الملف بنجاح!\n{status_msg}\nعدد الصفوف المطابقة: {len(df_cleaned)}\nتم حفظ الملف باسم:\nملف_معدل_وجاهز.xlsx",
        )

    except Exception as e:
        messagebox.showerror(
            "خطأ في المعالجة", f"حدث خطأ أثناء تشغيل الملف.\n\nتفاصيل الخطأ:\n{str(e)}"
        )


# دالة لفتح برنامج البريد الإلكتروني فور الضغط على اللينك
def open_email(event):
    webbrowser.open("mailto:amer.hendy@yahoo.com")


# --- بناء النافذة الرسومية الرئيسية ---
root = tk.Tk()
root.title("برنامج فلترة وتعديل الملفات")
root.geometry("450x260")  # تم زيادة الارتفاع قليلاً ليتسع للتوقيع المنسق
root.configure(bg="#f0f0f0")

# تحويل اتجاه واجهة البرنامج الرسومية لليمين
try:
    root.tk.call("tk", "windowingsystem")
    root.wm_attributes("-rtl", True)
except:
    pass

# عنوان داخل النافذة
label = tk.Label(
    root,
    text="برنامج معالجة ملفات تقارير المتابعة ومجلس الإدارة",
    font=("Arial", 12, "bold"),
    bg="#f0f0f0",
    fg="#333333",
    justify="right",
)
label.pack(pady=15, anchor="e", padx=20)

# زر الـ Browse لتشغيل الفلترة
browse_btn = tk.Button(
    root,
    text="📁 اختر الملف وابدأ التعديل (Browse)",
    font=("Arial", 11, "bold"),
    bg="#4CAF50",
    fg="white",
    padx=10,
    pady=10,
    command=process_file,
    cursor="hand2",
)
browse_btn.pack(pady=10)

# إضافة سطر الحقوق والبريد الإلكتروني كـ Link
credit_text = "تصميم: عامر هندى  |  amer.hendy@yahoo.com"
link_label = tk.Label(
    root,
    text=credit_text,
    font=("Arial", 10, "underline"),
    bg="#f0f0f0",
    fg="#1976D2",  # لون أزرق ليعبر عن رابط قابل للضغط
    cursor="hand2",  # تحويل الماوس لشكل يد عند الوقوف فوقه
)
link_label.pack(side="bottom", pady=15)

# ربط الضغط بالماوس (Click) مع دالة فتح الإيميل
link_label.bind("<Button-1>", open_email)

root.mainloop()