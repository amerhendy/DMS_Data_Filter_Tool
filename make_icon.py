from PIL import Image, ImageDraw

# إنشاء صورة بمقاس قياسي للأيقونات الذكية في الويندوز (256x256 بكسل)
size = (256, 256)
image = Image.new("RGBA", size, (255, 255, 255, 0))
draw = ImageDraw.Draw(image)

# 1. رسم خلفية المجلد (باللون الأخضر المريح المتناسق مع زر البرنامج)
# القاعدة الخلفية للمجلد
draw.rounded_rectangle(
    [20, 60, 236, 220], radius=20, fill="#4CAF50", outline="#388E3C", width=4
)
# اللسان العلوي للمجلد (Folder Tab)
draw.rounded_rectangle(
    [20, 30, 100, 80], radius=10, fill="#4CAF50", outline="#388E3C", width=4
)

# 2. رسم ورقة بيضاء تخرج من المجلد ترمز للبيانات والتقارير
draw.rectangle([60, 80, 196, 180], fill="#FFFFFF", outline="#BDBDBD", width=2)

# رسم أسطر وهمية داخل الورقة ترمز للنصوص والجداول
draw.line([80, 110, 176, 110], fill="#757575", width=4)
draw.line([80, 130, 176, 130], fill="#757575", width=4)
draw.line([80, 150, 140, 150], fill="#757575", width=4)

# 3. رسم رمز الفلترة والعدسة الذكية (باللون الأزرق الداكن ليعبر عن الفحص والبحث)
# حلقة العدسة/الفلتر
draw.ellipse([140, 140, 210, 210], fill=None, outline="#1976D2", width=8)
# يد العدسة
draw.line([195, 195, 230, 230], fill="#1976D2", width=10)

# 4. حفظ الصورة مباشرة بصيغة أيقونة ويندوز معتمدة وبأعلى جودة
image.save("app_icon.ico", format="ICO", sizes=[(256, 256), (64, 64), (32, 32)])
print("تم إنشاء ملف الأيقونة بنجاح تحت اسم: app_icon.ico")