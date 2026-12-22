# محفظة هلا عمي فهد — المرحلة الأولى

## أولاً: إعداد Firebase (مرة واحدة)

1. **تفعيل تسجيل الدخول بالبريد وكلمة المرور**
   Authentication ← Sign-in method ← Email/Password ← تفعيل.

2. **إضافة النطاقات المسموحة**
   Authentication ← Settings ← Authorized domains ← أضف `localhost` (مهم لتطبيق الجوال).

3. **إنشاء قاعدة البيانات**
   Firestore Database ← Create database ← اختر أقرب منطقة ← Production mode.

4. **إنشاء أول مدير يدويًا**
   - Authentication ← Users ← Add user
   - البريد: `fahd@wallet.app` (هذا هو اسم المستخدم داخل التطبيق: `fahd`)
   - كلمة المرور: اختر كلمة قوية.
   - انسخ الـ **User UID** للحساب.

5. **إنشاء مستند إدارة الصلاحيات**
   Firestore ← Start collection ← Collection ID: `config` ← Document ID: `admins`
   - الحقل: `uids` نوعه **array** وفيه قيمة واحدة: الـ UID الذي نسخته.

6. **نشر قواعد الحماية**
   انسخ محتوى `firestore.rules` إلى تبويب Rules في Firestore واضغط Publish.
   أو من الجهاز: `firebase deploy --only firestore:rules`

## ثانياً: التشغيل على الإنترنت (مجاني)

```
npm install -g firebase-tools
firebase login
firebase init hosting   (اختر المشروع wallet-d23b5، والمجلد الحالي، وارفض الكتابة فوق index.html)
firebase deploy --only hosting
```
يعطيك رابطًا مثل `https://wallet-d23b5.web.app` يفتح من الجوال والكمبيوتر.

## ثالثاً: تحويله إلى APK (Capacitor)

تحتاج Node.js و Android Studio على الكمبيوتر.

```
mkdir hala-app && cd hala-app
npm init -y
npm install @capacitor/core @capacitor/cli @capacitor/android
npx cap init "هلا عمي فهد" "com.fahd.wallet" --web-dir=www
mkdir www && copy index.html www\
npx cap add android
npx cap copy
npx cap open android
```
من Android Studio: Build ← Build APK(s). ثم انقل الملف إلى الجوال وثبّته.

## ملاحظات
- المرحلة الأولى تشمل: الدخول الدائم، الصفحات الأربع، الإضافة والحذف للسلة، الإيداع والسحب مع تحديث الرصيد، سجل العمليات، البحث، حجم الخط، الوضع الليلي، إدارة المديرين (حدٌ أقصى حسابان)، تغيير كلمة المرور، واستعادة المحذوفات.
- المرحلة الثانية: الديون، المواعيد، الإشعارات المحلية، الشخصي، والإعدادات الكاملة.
- المرحلة الثالثة: المشاركة برابط وQR، كشف PDF، النسخ الاحتياطي، سجل التعديلات.
- إعدادات Firebase في الملف ليست سرية؛ الحماية الحقيقية هي قواعد Firestore.

## الصور والمرفقات (ImgBB)
- الصور تُضغط تلقائيًا في المتصفح قبل الرفع (WebP أو JPEG، بحجم هدف حوالي 250 كيلوبايت).
- الرفع يتم على ImgBB، وإذا فشل مفتاح يُجرَّب المفتاح الثاني تلقائيًا.
- المرفقات تُحفظ كروابط داخل العملية (`attachments`) أو دفعة السداد.
- تنبيه: مفاتيح ImgBB ظاهرة داخل الصفحة، ويمكن لأي شخص نسخها، وروابط الصور عامة لمن يملك الرابط. إن أردت أكثر خصوصية، أنشئ مفاتيح جديدة من حسابك في ImgBB وضعها بدل القديمة.
