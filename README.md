Adaptive Brightness for Linux

Automatic screen brightness adjustment using camera-based ambient light detection.

تنظیم خودکار روشنایی صفحه‌نمایش لینوکس با استفاده از تشخیص نور محیط توسط دوربین لپ‌تاپ.

🌟 Overview | معرفی

English

Adaptive Brightness is a lightweight Python utility for Linux that automatically adjusts the screen brightness according to the surrounding environmental light.

The application uses the laptop camera to capture a low-resolution frame, analyzes the average brightness of the image, estimates the environmental light level, and calculates an appropriate screen brightness.

Instead of applying brightness changes instantly, the application smoothly transitions between brightness levels to provide a more comfortable visual experience.

فارسی

Adaptive Brightness یک ابزار سبک و نوشته‌شده با Python برای سیستم‌عامل لینوکس است که روشنایی صفحه‌نمایش را بر اساس میزان نور محیط به‌صورت خودکار تنظیم می‌کند.

برنامه با استفاده از دوربین لپ‌تاپ یک تصویر با وضوح پایین دریافت می‌کند، میانگین روشنایی تصویر را محاسبه کرده، میزان تقریبی نور محیط را تشخیص می‌دهد و بر اساس آن روشنایی مناسب صفحه‌نمایش را تعیین می‌کند.

برای جلوگیری از تغییر ناگهانی روشنایی، مقدار جدید به‌صورت تدریجی اعمال می‌شود تا تغییر روشنایی برای کاربر طبیعی و ملایم باشد.

✨ Features | امکانات
English
📷 Camera-based ambient light detection
💡 Automatic screen brightness adjustment
🌊 Smooth brightness transitions
⚡ Lightweight image processing
🖼️ Low-resolution frame processing
🧵 Background camera worker using Python threading
🔒 Thread-safe shared state management
🎯 Configurable brightness thresholds
⏱️ Periodic environment analysis
🐧 Linux-native brightness control using brightnessctl
🔇 Silent background execution
🛡️ Basic error handling for camera and brightness-control failures
فارسی
📷 تشخیص نور محیط با استفاده از دوربین
💡 تنظیم خودکار روشنایی صفحه‌نمایش
🌊 تغییر تدریجی و نرم روشنایی
⚡ پردازش سبک تصویر
🖼️ پردازش تصویر با وضوح پایین
🧵 اجرای پردازش دوربین در Thread جداگانه
🔒 مدیریت ایمن متغیرهای مشترک بین Threadها
🎯 آستانه‌های قابل تنظیم برای تغییر روشنایی
⏱️ بررسی دوره‌ای نور محیط
🐧 کنترل روشنایی لینوکس با brightnessctl
🔇 اجرای بدون خروجی در Terminal
🛡️ مدیریت خطاهای مربوط به دوربین و کنترل روشنایی
🧠 How It Works | نحوه عملکرد
                    Laptop Camera
                         │
                         ▼
                  Capture Frame
                         │
                         ▼
                  Resize to 96×72
                         │
                         ▼
                 Convert to Grayscale
                         │
                         ▼
              Calculate Average Brightness
                         │
                         ▼
                 Normalize to 0–100%
                         │
                         ▼
              Calculate Target Brightness
                         │
                         ▼
                Smooth Brightness Change
                         │
                         ▼
                    brightnessctl
                         │
                         ▼
                   Linux Display
1. Capture | دریافت تصویر

English

The camera captures a single frame during each environment-light check.

The frame is processed at a low resolution of:

96 × 72 pixels

This reduces image-processing overhead while providing enough information to estimate the overall brightness of the scene.

فارسی

در هر بار بررسی نور محیط، دوربین یک فریم دریافت می‌کند.

تصویر برای کاهش مصرف منابع با ابعاد:

96 × 72 پیکسل

پردازش می‌شود.

این کار باعث کاهش هزینه پردازش تصویر می‌شود، در حالی که اطلاعات کافی برای تخمین روشنایی کلی محیط حفظ می‌شود.

2. Grayscale Conversion | تبدیل به Grayscale

English

The captured frame is converted from BGR to grayscale.

This removes unnecessary color information and allows the application to focus on overall image luminance.

فارسی

فریم دریافت‌شده از حالت رنگی BGR به تصویر Grayscale تبدیل می‌شود.

در این مرحله اطلاعات رنگی غیرضروری حذف شده و تمرکز برنامه روی شدت روشنایی کلی تصویر قرار می‌گیرد.

3. Ambient Light Estimation | تخمین نور محیط

English

The average grayscale pixel value is used as an approximation of the environmental light level.

The result is normalized from the camera's grayscale range:

0 – 255

to:

0 – 100%

فارسی

میانگین مقدار پیکسل‌های تصویر Grayscale به‌عنوان تخمینی از میزان روشنایی محیط استفاده می‌شود.

مقدار خام تصویر که در محدوده:

0 – 255

قرار دارد، به بازه:

0 – 100%

تبدیل می‌شود.

4. Target Brightness | محاسبه روشنایی هدف

The detected environmental light is mapped to a target screen brightness.

میزان نور محیط به یک مقدار هدف برای روشنایی صفحه‌نمایش تبدیل می‌شود.

منطق فعلی پروژه از چند محدوده برای تعیین مقدار روشنایی استفاده می‌کند:

Ambient Light	Base Brightness
< 15%	25%
< 30%	40%
< 50%	60%
< 70%	75%
≥ 70%	90%

بعد از تعیین مقدار پایه، یک ضریب جبرانی روی آن اعمال شده و مقدار نهایی بین 10% تا 100% محدود می‌شود.

🌊 Smooth Brightness Transition | تغییر نرم روشنایی

English

The application does not immediately jump from the current brightness to the target brightness.

For example:

40% ──► 43% ──► 47% ──► 50% ──► 53% ──► ... ──► 80%

The transition is divided into multiple smaller steps.

Current configuration:

SMOOTHING_STEPS = 12
SMOOTHING_DELAY = 0.025

This makes brightness changes considerably smoother.

فارسی

برنامه مستقیماً از روشنایی فعلی به روشنایی هدف نمی‌پرد.

برای مثال:

40% → 43% → 47% → 50% → 53% → ... → 80%

اختلاف بین مقدار فعلی و مقدار هدف به چند مرحله کوچک تقسیم می‌شود.

تنظیمات فعلی:

SMOOTHING_STEPS = 12
SMOOTHING_DELAY = 0.025

باعث می‌شوند تغییرات روشنایی به‌صورت تدریجی انجام شوند.

⚡ Performance | عملکرد

English

Performance and low resource usage are important design goals of this project.

The current implementation reduces processing overhead through:

Low-resolution frame processing
Grayscale conversion
OpenCV image resizing
Periodic camera analysis
Background threading
Thread synchronization
Brightness update thresholding
Silent execution

The camera worker runs independently from the main thread:

camera_thread = threading.Thread(
    target=camera_worker,
    daemon=True
)

فارسی

کاهش مصرف منابع یکی از اهداف اصلی طراحی این پروژه است.

در نسخه فعلی برای کاهش پردازش‌های غیرضروری از موارد زیر استفاده شده است:

پردازش تصویر با رزولوشن پایین
تبدیل تصویر به Grayscale
Resize بهینه با OpenCV
بررسی دوره‌ای نور محیط
اجرای Worker دوربین در Thread مستقل
استفاده از Lock برای دسترسی ایمن به متغیرهای مشترک
جلوگیری از تغییرات غیرضروری روشنایی
اجرای بدون خروجی در Terminal
🎯 Intelligent Brightness Updates | به‌روزرسانی هوشمند

The application does not change the screen brightness for very small differences.

BRIGHTNESS_THRESHOLD = 2

If the difference between the current and target brightness is insignificant, the update is skipped.

این پروژه برای اختلاف‌های بسیار کوچک، دستور جدیدی به سیستم ارسال نمی‌کند.

مقدار فعلی:

BRIGHTNESS_THRESHOLD = 2

باعث می‌شود تغییرات بسیار جزئی نادیده گرفته شوند و از اجرای دستورات غیرضروری جلوگیری شود.

⚙️ Configuration | تنظیمات

The main configuration values are defined at the beginning of main.py.

مقادیر اصلی قابل تنظیم در ابتدای فایل main.py قرار دارند.

MIN_BRIGHTNESS = 10
MAX_BRIGHTNESS = 100

CHECK_INTERVAL = 5.0

FRAME_WIDTH = 96
FRAME_HEIGHT = 72

SMOOTHING_STEPS = 12
SMOOTHING_DELAY = 0.025

BRIGHTNESS_THRESHOLD = 2
Parameter	Description	توضیح
MIN_BRIGHTNESS	Minimum screen brightness	حداقل روشنایی
MAX_BRIGHTNESS	Maximum screen brightness	حداکثر روشنایی
CHECK_INTERVAL	Environment check interval	فاصله بررسی نور
FRAME_WIDTH	Camera processing width	عرض تصویر
FRAME_HEIGHT	Camera processing height	ارتفاع تصویر
SMOOTHING_STEPS	Number of transition steps	تعداد مراحل تغییر
SMOOTHING_DELAY	Delay between steps	تأخیر بین مراحل
BRIGHTNESS_THRESHOLD	Minimum change required	حداقل اختلاف برای تغییر
🐧 Requirements | پیش‌نیازها
English

The project currently requires:

Linux
Python 3
OpenCV
brightnessctl
A working camera
فارسی

برای اجرای پروژه نیاز است:

سیستم‌عامل Linux
Python 3
OpenCV
ابزار brightnessctl
دوربین قابل دسترسی
📦 Installation | نصب
Arch Linux / Manjaro
sudo pacman -S python python-pip brightnessctl

Install the Python dependency:

pip install opencv-python

Clone the repository:

git clone git@github.com:Japharzadeh/adaptive-brightness.git

Enter the project directory:

cd adaptive-brightness

Run:

python main.py
Ubuntu / Debian

Install the system dependencies:

sudo apt update
sudo apt install python3 python3-pip brightnessctl

Install OpenCV:

pip3 install opencv-python

Clone the repository:

git clone git@github.com:Japharzadeh/adaptive-brightness.git

Run:

cd adaptive-brightness
python3 main.py
▶️ Usage | استفاده

Start the application:

python main.py

The application runs continuously and checks the environmental light every:

5 seconds

The program intentionally produces no terminal output during normal operation.

To stop the application:

Ctrl + C
فارسی

برای اجرای برنامه:

python main.py

برنامه به‌صورت مداوم اجرا شده و هر:

5 ثانیه

نور محیط را بررسی می‌کند.

در حالت عادی هیچ خروجی‌ای در Terminal نمایش داده نمی‌شود.

برای توقف:

Ctrl + C
🔧 Project Structure | ساختار پروژه
adaptive-brightness/
│
├── main.py
├── .gitignore
└── README.md
⚠️ Limitations | محدودیت‌ها

English

This project estimates environmental brightness using a camera image rather than a dedicated calibrated ambient-light sensor.

Camera exposure, gain, white balance, scene composition, and other camera characteristics can affect the measured brightness.

Therefore, the calculated value should be considered an approximation rather than a calibrated measurement in lux.

فارسی

این پروژه میزان نور محیط را با استفاده از تصویر دوربین تخمین می‌زند و از یک سنسور نور محیط کالیبره‌شده استفاده نمی‌کند.

پارامترهایی مانند Exposure، Gain، White Balance و همچنین محتوای تصویر می‌توانند روی مقدار محاسبه‌شده تأثیر بگذارند.

بنابراین مقدار به‌دست‌آمده یک تخمین از روشنایی محیط است و نباید آن را یک اندازه‌گیری دقیق و کالیبره‌شده برحسب Lux در نظر گرفت.

🚀 Roadmap | نقشه راه

Future versions may include:

Multi-monitor detection

Independent brightness control for each monitor

Improved ambient-light estimation

Automatic calibration

Adaptive brightness curves

Temporal filtering

Moving-average smoothing

Real ambient-light sensor support

Wayland-specific improvements

System tray integration

Configuration file

Automatic startup

Systemd service

Arch Linux package

Improved power efficiency

فارسی

قابلیت‌های احتمالی نسخه‌های آینده:

شناسایی چند مانیتور

کنترل مستقل روشنایی هر مانیتور

الگوریتم دقیق‌تر تشخیص نور محیط

کالیبراسیون خودکار

منحنی تطبیقی روشنایی

فیلتر زمانی

Moving Average

پشتیبانی از سنسور واقعی نور محیط

بهینه‌سازی برای Wayland

System Tray

فایل تنظیمات

اجرای خودکار هنگام Startup

سرویس Systemd

پکیج Arch Linux

بهینه‌سازی بیشتر مصرف انرژی

🤝 Contributing | مشارکت

English

Contributions, improvements, bug reports, and feature suggestions are welcome.

If you find a bug or have an idea for improving the project, feel free to open an Issue or submit a Pull Request.

فارسی

مشارکت، رفع باگ، پیشنهاد قابلیت‌های جدید و بهبود پروژه استقبال می‌شود.

اگر مشکلی پیدا کردید یا ایده‌ای برای توسعه پروژه دارید، می‌توانید یک Issue ایجاد کرده یا Pull Request ارسال کنید.

📄 License | مجوز

This project is open-source.

The license will be defined in the LICENSE file.

این پروژه متن‌باز است.

نوع مجوز استفاده از پروژه در فایل LICENSE مشخص خواهد شد.

👨‍💻 Author

Japharzadeh

GitHub:

https://github.com/Japharzadeh

⭐ Support the Project

If you find this project useful, consider giving it a ⭐ on GitHub.

اگر این پروژه برای شما مفید بود، با دادن ⭐ در GitHub از پروژه حمایت کنید.

Adaptive Brightness for Linux

Light-aware. Smooth. Lightweight.
