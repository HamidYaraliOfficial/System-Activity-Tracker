# System Activity Tracker

## English

### Overview
**System Activity Tracker** is a powerful, cross-platform desktop application developed with Python and PyQt6. It provides real-time monitoring of active applications, tracking CPU and memory usage, application runtime, and system uptime. Designed with a modern Windows 11-inspired UI, it supports multiple themes, languages, and seamless integration on Windows and Linux systems.

### Key Features
- **Real-Time Tracking**: Monitors active applications with PID, name, usage time (seconds), CPU %, and memory (MB).
- **System Uptime**: Displays precise uptime in days, hours, and minutes.
- **Interactive Charts**: Visual progress bars in a scrollable panel showing relative usage with detailed stats.
- **Multi-Language Support**: English, فارسی (Persian with RTL), 中文 (Chinese), Русский (Russian).
- **Dynamic Themes**: Light, Dark, System Default, Red, and Blue themes with automatic palette adaptation.
- **Export Functionality**: Save tracking data to timestamped JSON files for analysis.
- **Modern UI Elements**: Rounded corners, shadows, hover animations, customizable fonts, and responsive layouts.
- **Keyboard Shortcuts**: Ctrl+R / F5 for refresh, Ctrl+Q to quit.
- **Cross-Platform**: Optimized for Windows (using Win32 API) and Linux (using xdotool/xprop fallbacks).

### Requirements
- Python 3.8+
- PyQt6
- psutil
- (Windows) pywin32 (optional for enhanced window detection)

### Installation
1. Ensure Python is installed.
2. Install dependencies:
   ```bash
   pip install PyQt6 psutil
   ```
   On Windows (optional):
   ```bash
   pip install pywin32
   ```
3. Run the application:
   ```bash
   python system_tracker.py
   ```

### Usage
- **Start/Stop Tracking**: Use buttons or menu to begin monitoring.
- **Language & Theme**: Select from dropdowns or menu for instant switching.
- **Data View**: Table shows live stats; Charts tab visualizes usage.
- **Export**: Save current session data via menu.
- **Refresh**: Manually update data with button or shortcut.

### Screenshots
- Clean control panel with language/theme selectors  
- Detailed table with sortable columns  
- Scrollable usage charts with progress bars  
- Dark mode and RTL layout (Persian) support  

### Contributing
Feel free to fork and submit pull requests. Issues and feature suggestions are welcome!

### License
MIT License – Free to use, modify, and distribute.

---

## فارسی

### بررسی اجمالی
**ردیاب فعالیت سیستم** یک برنامه دسکتاپ قدرتمند و چندپلتفرمی است که با پایتون و PyQt6 توسعه یافته. این برنامه نظارت لحظه‌ای بر برنامه‌های فعال را فراهم می‌کند و مصرف CPU، حافظه، زمان اجرا و زمان روشن بودن سیستم را ردیابی می‌نماید. با رابط کاربری مدرن الهام‌گرفته از ویندوز ۱۱، از چندین تم و زبان پشتیبانی می‌کند و روی ویندوز و لینوکس به‌خوبی کار می‌کند.

### ویژگی‌های کلیدی
- **ردیابی لحظه‌ای**: نمایش برنامه‌های فعال با PID، نام، زمان استفاده (ثانیه)، درصد CPU و حافظه (مگابایت).
- **زمان روشن سیستم**: نمایش دقیق به‌صورت روز، ساعت و دقیقه.
- **نمودارهای تعاملی**: نوارهای پیشرفت در پنل اسکرول‌شونده با آمار دقیق.
- **پشتیبانی چندزبانه**: انگلیسی، فارسی (با راست‌چین)، چینی، روسی.
- **تم‌های پویا**: روشن، تاریک، پیش‌فرض سیستم، قرمز و آبی با تطبیق خودکار پالت.
- **خروجی‌گیری**: ذخیره داده‌ها در فایل JSON با زمان‌بندی.
- **عناصر UI مدرن**: گوشه‌های گرد، سایه‌ها، انیمیشن‌های هاور، فونت‌های قابل تنظیم و چیدمان پاسخگو.
- **میانبرهای کیبورد**: Ctrl+R یا F5 برای به‌روزرسانی، Ctrl+Q برای خروج.
- **چندپلتفرمی**: بهینه‌شده برای ویندوز (با API Win32) و لینوکس (با فال‌بک xdotool/xprop).

### پیش‌نیازها
- پایتون ۳.۸ یا بالاتر
- PyQt6
- psutil
- (ویندوز) pywin32 (اختیاری برای تشخیص بهتر پنجره‌ها)

### نصب
۱. پایتون را نصب کنید.
۲. وابستگی‌ها را نصب نمایید:
   ```bash
   pip install PyQt6 psutil
   ```
   در ویندوز (اختیاری):
   ```bash
   pip install pywin32
   ```
۳. برنامه را اجرا کنید:
   ```bash
   python system_tracker.py
   ```

### نحوه استفاده
- **شروع/توقف ردیابی**: از دکمه‌ها یا منو استفاده کنید.
- **زبان و تم**: از منو یا کمبوباکس‌ها انتخاب نمایید.
- **نمایش داده‌ها**: جدول آمار زنده؛ تب نمودارها برای visualization.
- **خروجی‌گیری**: از منو داده‌های جلسه را ذخیره کنید.
- **به‌روزرسانی**: با دکمه یا میانبر دستی به‌روزرسانی کنید.

### تصاویر
- پنل کنترل تمیز با انتخاب‌گر زبان/تم  
- جدول دقیق با ستون‌های قابل مرتب‌سازی  
- نمودارهای استفاده اسکرول‌شونده با نوار پیشرفت  
- پشتیبانی از حالت تاریک و چیدمان راست‌چین (فارسی)  

### مشارکت
فورک کنید و pull request ارسال نمایید. گزارش مسائل و پیشنهاد ویژگی‌ها خوش‌آمد!

### مجوز
مجوز MIT – آزاد برای استفاده، تغییر و توزیع.

---

## 中文

### 概述
**系统活动跟踪器** 是一款功能强大、跨平台的桌面应用程序，使用 Python 和 PyQt6 开发。它提供对活跃应用程序的实时监控，跟踪 CPU 和内存使用情况、应用运行时间以及系统运行时间。采用现代 Windows 11 风格 UI，支持多种主题和语言，在 Windows 和 Linux 系统上无缝运行。

### 主要功能
- **实时跟踪**：显示活跃应用，包括 PID、名称、使用时间（秒）、CPU % 和内存（MB）。
- **系统运行时间**：精确显示天、小时和分钟。
- **交互式图表**：可滚动面板中的进度条，展示相对使用情况及详细统计。
- **多语言支持**：英语、波斯语（RTL）、中文、俄语。
- **动态主题**：亮模式、暗模式、系统默认、红色和蓝色主题，自动适配调色板。
- **导出功能**：将跟踪数据保存为带时间戳的 JSON 文件。
- **现代 UI 元素**：圆角、阴影、悬停动画、可定制字体和响应式布局。
- **键盘快捷键**：Ctrl+R / F5 刷新，Ctrl+Q 退出。
- **跨平台**：针对 Windows（使用 Win32 API）和 Linux（xdotool/xprop 后备）优化。

### 要求
- Python 3.8+
- PyQt6
- psutil
- （Windows）pywin32（可选，用于增强窗口检测）

### 安装
1. 确保已安装 Python。
2. 安装依赖项：
   ```bash
   pip install PyQt6 psutil
   ```
   Windows（可选）：
   ```bash
   pip install pywin32
   ```
3. 运行应用程序：
   ```bash
   python system_tracker.py
   ```

### 使用方法
- **启动/停止跟踪**：使用按钮或菜单开始监控。
- **语言与主题**：通过下拉菜单或菜单即时切换。
- **数据视图**：表格显示实时统计；图表标签可视化使用情况。
- **导出**：通过菜单保存当前会话数据。
- **刷新**：使用按钮或快捷键手动更新。

### 截图
- 简洁控制面板，带语言/主题选择器  
- 详细表格，支持可排序列  
- 可滚动使用情况图表，带进度条  
- 支持暗模式和 RTL 布局（波斯语）  

### 贡献
欢迎 fork 并提交 pull request。问题报告和功能建议均受欢迎！

### 许可证
MIT 许可证 – 免费使用、修改和分发。