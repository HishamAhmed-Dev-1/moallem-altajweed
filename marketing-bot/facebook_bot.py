import os
import random
import requests

# قراءة بيانات الربط من إعدادات GitHub الآمنة
PAGE_ID = os.environ.get("FB_PAGE_ID")
ACCESS_TOKEN = os.environ.get("FB_ACCESS_TOKEN")
SITE_URL = "https://github.io"

# بنك المحتوى التعليمي والتسويقي
posts_bank = [
    {
        "verse": "﴿قُلْ هُوَ اللَّهُ أَحَدٌ * اللَّهُ الصَّمَدُ * لَمْ يَلِدْ وَلَمْ يُولَدْ * وَلَمْ يَكُن لَّهُ كُفُوًا أَحَدٌ﴾",
        "question": "اختبر معلوماتك في أحكام التجويد: ما حكم النون الساكنة في قوله تعالى (يَكُن لَّهُ)؟\n1️⃣ إظهار حلقي\n2️⃣ إدغام كامل بدون غنة\n3️⃣ إخفاء حقيقي",
    },
    {
        "verse": "﴿قُلْ أَعُوذُ بِرَبِّ الْفَلَقِ * مِن شَرِّ مَا خَلَقَ﴾",
        "question": "سؤال تجويدي سريع: ما حكم النون الساكنة في قوله تعالى (مِن شَرِّ)؟\n1️⃣ إخفاء حقيقي بغنة\n2️⃣ إدغام بغنة\n3️⃣ إقلاب",
    },
    {
        "verse": "﴿الْحَمْدُ لِلَّهِ رَبِّ الْعَالَمِينَ * الرَّحْمَٰنِ الرَّحِيمِ * مَالِكِ يَوْمِ الدِّينِ﴾",
        "question": "استمع للتلاوة برواية حفص عن عاصم بصوت الشيخ محمود خليل الحصري، واختبر حفظك وإتقانك لأحكام التلاوة الآن!",
    }
]

def publish_to_facebook():
    if not PAGE_ID or not ACCESS_TOKEN:
        print("خطأ: بيانات الربط FB_PAGE_ID أو FB_ACCESS_TOKEN غير موجودة.")
        return

    selected = random.choice(posts_bank)
    message = (
        f"📖 من منظومة هشام أحمد للتسويق التعليمي القرآني:\n\n"
        f"{selected['verse']}\n\n"
        f"💡 {selected['question']}\n\n"
        f"🎮 شارك في المسابقة الصوتية التفاعلية عبر موقعنا مباشرة:\n"
        f"👉 {SITE_URL}\n\n"
        f"#القرآن_الكريم #تجويد #منظومة_هشام_أحمد #مسابقة_قرآنية"
    )

    url = f"https://facebook.com{PAGE_ID}/feed"
    payload = {
        "message": message,
        "link": SITE_URL,
        "access_token": ACCESS_TOKEN
    }

    response = requests.post(url, data=payload)
    if response.status_code == 200:
        print("تم النشر على صفحة فيسبوك بنجاح!")
    else:
        print(f"فشل النشر: {response.text}")

if __name__ == "__main__":
    publish_to_facebook()
