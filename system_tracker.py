import sys
import os
import platform
import subprocess
import json
import datetime
import time
from collections import defaultdict
import psutil
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QComboBox, QTableWidget, QTableWidgetItem, QHeaderView,
    QTabWidget, QProgressBar, QGroupBox, QScrollArea, QFrame,
    QMenuBar, QStatusBar, QDialog, QFormLayout, QSpinBox,
    QMessageBox, QCheckBox, QColorDialog,
    QGraphicsDropShadowEffect
)
from PyQt6.QtCore import (
    Qt, QTimer, QThread, pyqtSignal,
    QPropertyAnimation, QEasingCurve, QRect, QEvent
)
from PyQt6.QtGui import (
    QIcon, QPalette, QColor, QFont,
    QFontDatabase, QShortcut, QKeySequence
)

# Multi-language translations
translations = {
    "en": {
        "title": "System Activity Tracker",
        "select_lang": "Select Language",
        "start_track": "Start Tracking",
        "stop_track": "Stop Tracking",
        "refresh": "Refresh Data",
        "uptime": "System Uptime",
        "active_apps": "Active Applications",
        "usage_time": "Usage Time (seconds)",
        "app_name": "Application Name",
        "pid": "PID",
        "cpu_percent": "CPU %",
        "memory_mb": "Memory (MB)",
        "theme": "Theme",
        "light": "Light",
        "dark": "Dark",
        "system": "System Default",
        "red": "Red Theme",
        "blue": "Blue Theme",
        "settings": "Settings",
        "about": "About",
        "export": "Export to JSON",
        "total_uptime": "Total Uptime: {} days, {} hours, {} minutes",
        "no_data": "No data available. Start tracking first.",
        "tracking": "Tracking active...",
        "stopped": "Tracking stopped.",
        "lang_english": "English",
        "lang_persian": "فارسی",
        "lang_chinese": "中文",
        "lang_russian": "Русский",
        "direction": "ltr",
        "font_family": "Segoe UI",
        "header_text_color": "#FFFFFF",
        "accent_light": "#0078D4",
        "accent_dark": "#00C0FF"
    },
    "fa": {
        "title": "ردیاب فعالیت سیستم",
        "select_lang": "انتخاب زبان",
        "start_track": "شروع ردیابی",
        "stop_track": "توقف ردیابی",
        "refresh": "به‌روزرسانی",
        "uptime": "زمان روشن بودن سیستم",
        "active_apps": "برنامه‌های فعال",
        "usage_time": "زمان استفاده (ثانیه)",
        "app_name": "نام برنامه",
        "pid": "شناسه فرآیند",
        "cpu_percent": "درصد CPU",
        "memory_mb": "حافظه (مگابایت)",
        "theme": "تم",
        "light": "روشن",
        "dark": "تاریک",
        "system": "پیش‌فرض سیستم",
        "red": "تم قرمز",
        "blue": "تم آبی",
        "settings": "تنظیمات",
        "about": "درباره",
        "export": "خروجی به JSON",
        "total_uptime": "کل زمان روشن: {} روز، {} ساعت، {} دقیقه",
        "no_data": "داده‌ای موجود نیست. ابتدا ردیابی را شروع کنید.",
        "tracking": "ردیابی فعال...",
        "stopped": "ردیابی متوقف شد.",
        "lang_english": "English",
        "lang_persian": "فارسی",
        "lang_chinese": "中文",
        "lang_russian": "Русский",
        "direction": "rtl",
        "font_family": "Tahoma",
        "header_text_color": "#FFFFFF",
        "accent_light": "#0078D4",
        "accent_dark": "#00C0FF"
    },
    "zh": {
        "title": "系统活动跟踪器",
        "select_lang": "选择语言",
        "start_track": "开始跟踪",
        "stop_track": "停止跟踪",
        "refresh": "刷新数据",
        "uptime": "系统运行时间",
        "active_apps": "活跃应用程序",
        "usage_time": "使用时间 (秒)",
        "app_name": "应用程序名称",
        "pid": "PID",
        "cpu_percent": "CPU %",
        "memory_mb": "内存 (MB)",
        "theme": "主题",
        "light": "亮模式",
        "dark": "暗模式",
        "system": "系统默认",
        "red": "红色主题",
        "blue": "蓝色主题",
        "settings": "设置",
        "about": "关于",
        "export": "导出到 JSON",
        "total_uptime": "总运行时间: {} 天, {} 小时, {} 分钟",
        "no_data": "无数据可用。先启动跟踪。",
        "tracking": "跟踪中...",
        "stopped": "跟踪已停止。",
        "lang_english": "English",
        "lang_persian": "فارسی",
        "lang_chinese": "中文",
        "lang_russian": "Русский",
        "direction": "ltr",
        "font_family": "Microsoft YaHei",
        "header_text_color": "#FFFFFF",
        "accent_light": "#0078D4",
        "accent_dark": "#00C0FF"
    },
    "ru": {
        "title": "Трекер активности системы",
        "select_lang": "Выбрать язык",
        "start_track": "Начать отслеживание",
        "stop_track": "Остановить отслеживание",
        "refresh": "Обновить данные",
        "uptime": "Время работы системы",
        "active_apps": "Активные приложения",
        "usage_time": "Время использования (сек)",
        "app_name": "Имя приложения",
        "pid": "PID",
        "cpu_percent": "CPU %",
        "memory_mb": "Память (МБ)",
        "theme": "Тема",
        "light": "Светлая",
        "dark": "Темная",
        "system": "Системная",
        "red": "Красная тема",
        "blue": "Синяя тема",
        "settings": "Настройки",
        "about": "О программе",
        "export": "Экспорт в JSON",
        "total_uptime": "Общее время работы: {} дней, {} часов, {} минут",
        "no_data": "Нет данных. Сначала запустите отслеживание.",
        "tracking": "Отслеживание активно...",
        "stopped": "Отслеживание остановлено.",
        "lang_english": "English",
        "lang_persian": "فارسی",
        "lang_chinese": "中文",
        "lang_russian": "Русский",
        "direction": "ltr",
        "font_family": "Segoe UI",
        "header_text_color": "#FFFFFF",
        "accent_light": "#0078D4",
        "accent_dark": "#00C0FF"
    }
}

class TrackingThread(QThread):
    update_signal = pyqtSignal(dict)
    uptime_signal = pyqtSignal(str)

    def __init__(self):
        super().__init__()
        self.running = False
        self.app_usage = defaultdict(float)
        self.start_time = None
        self.last_check = None
        self.active_pids = set()

    def run(self):
        self.running = True
        self.start_time = time.time()
        self.last_check = self.start_time
        self.active_pids.clear()
        self.app_usage.clear()

        while self.running:
            current_time = time.time()
            delta = current_time - self.last_check
            self.last_check = current_time

            # Uptime
            boot_time = psutil.boot_time()
            uptime_dt = datetime.datetime.fromtimestamp(boot_time)
            now = datetime.datetime.now()
            delta_up = now - uptime_dt
            days = delta_up.days
            hours, rem = divmod(delta_up.seconds, 3600)
            minutes, _ = divmod(rem, 60)
            uptime_str = translations[current_lang]["total_uptime"].format(days, hours, minutes)
            self.uptime_signal.emit(uptime_str)

            # Active PIDs
            active_pids = self.get_active_pids()
            for pid in active_pids:
                if pid in self.active_pids:
                    self.app_usage[pid] += delta
                else:
                    self.app_usage[pid] = delta
            self.active_pids = active_pids.copy()

            # Data
            data = {}
            for pid, usage in self.app_usage.items():
                try:
                    proc = psutil.Process(pid)
                    name = proc.name()
                    cpu = proc.cpu_percent(interval=0.01)
                    mem = proc.memory_info().rss / 1024 / 1024
                    data[pid] = {
                        "name": name,
                        "usage": round(usage),
                        "cpu": cpu,
                        "mem": mem
                    }
                except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                    continue

            self.update_signal.emit(data)
            time.sleep(1)

    def stop(self):
        self.running = False

    def get_active_pids(self):
        system = platform.system()
        active = set()
        if system == "Windows":
            try:
                import win32gui
                import win32process
                def callback(hwnd, pids):
                    if win32gui.IsWindowVisible(hwnd) or win32gui.IsWindowEnabled(hwnd):
                        try:
                            _, pid = win32process.GetWindowThreadProcessId(hwnd)
                            if pid:
                                pids.add(pid)
                        except:
                            pass
                    return True
                win32gui.EnumWindows(callback, active)
            except ImportError:
                pass
        elif system == "Linux":
            try:
                result = subprocess.run(["xdotool", "getactivewindow", "getwindowpid"], capture_output=True, text=True)
                if result.returncode == 0:
                    pid = int(result.stdout.strip())
                    active.add(pid)
            except:
                try:
                    result = subprocess.run(["xprop", "-root", "_NET_ACTIVE_WINDOW"], capture_output=True, text=True)
                    if "_NET_ACTIVE_WINDOW" in result.stdout:
                        wid = result.stdout.split()[-1]
                        pid_result = subprocess.run(["xprop", "-id", wid, "_NET_WM_PID"], capture_output=True, text=True)
                        if pid_result.returncode == 0:
                            pid = int(pid_result.stdout.split()[-1])
                            active.add(pid)
                except:
                    pass
        if not active:
            for proc in psutil.process_iter(['pid']):
                try:
                    if proc.status() == psutil.STATUS_RUNNING:
                        active.add(proc.info['pid'])
                except:
                    pass
        return active

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle(tr("title"))
        self.setWindowIcon(QIcon.fromTheme("applications-system"))
        self.resize(1280, 720)
        self.current_lang = "en"
        self.current_theme = "system"
        self.tracker = TrackingThread()
        self.tracker.update_signal.connect(self.update_table)
        self.tracker.uptime_signal.connect(self.update_uptime)
        self.data = {}
        self.uptime_str = ""
        self.init_ui()
        self.apply_language()
        self.apply_theme()
        self.detect_os()
        self.add_shadows()

    def init_ui(self):
        menubar = self.menuBar()
        file_menu = menubar.addMenu(tr("settings"))
        
        lang_menu = file_menu.addMenu(tr("select_lang"))
        lang_map = {"en": "English", "fa": "فارسی", "zh": "中文", "ru": "Русский"}
        for code, name in lang_map.items():
            act = lang_menu.addAction(name)
            act.setData(code)
            act.triggered.connect(self.change_language)

        theme_menu = file_menu.addMenu(tr("theme"))
        theme_map = {
            "light": tr("light"),
            "dark": tr("dark"),
            "system": tr("system"),
            "red": tr("red"),
            "blue": tr("blue")
        }
        for code, name in theme_map.items():
            act = theme_menu.addAction(name)
            act.setData(code)
            act.triggered.connect(self.change_theme)

        file_menu.addSeparator()
        file_menu.addAction(tr("export"), self.export_data)
        file_menu.addAction(tr("about"), self.show_about)

        central = QWidget()
        self.setCentralWidget(central)
        main_layout = QVBoxLayout(central)
        main_layout.setSpacing(15)
        main_layout.setContentsMargins(20, 20, 20, 20)

        # Header removed as requested - بنر آبی حذف شد

        # Controls
        control_box = QGroupBox("Control Panel")
        control_box.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 2px solid #0078D4;
                border-radius: 15px;
                margin-top: 10px;
                padding: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 20px;
                padding: 0 10px;
            }
        """)
        control_layout = QHBoxLayout(control_box)
        control_layout.setSpacing(20)

        # Language
        control_layout.addWidget(QLabel(tr("select_lang") + ":"))
        self.lang_combo = QComboBox()
        self.lang_combo.addItems(["English", "فارسی", "中文", "Русский"])
        self.lang_combo.currentIndexChanged.connect(self.change_language_combo)
        control_layout.addWidget(self.lang_combo)

        # Theme
        control_layout.addWidget(QLabel(tr("theme") + ":"))
        self.theme_combo = QComboBox()
        self.theme_combo.addItems([tr("light"), tr("dark"), tr("system"), tr("red"), tr("blue")])
        self.theme_combo.currentIndexChanged.connect(self.change_theme_combo)
        control_layout.addWidget(self.theme_combo)

        control_layout.addStretch()

        # Buttons
        self.start_btn = QPushButton(tr("start_track"))
        self.start_btn.setFixedHeight(50)
        self.start_btn.clicked.connect(self.start_tracking)
        self.setup_button_style(self.start_btn, "#28A745")
        control_layout.addWidget(self.start_btn)

        self.stop_btn = QPushButton(tr("stop_track"))
        self.stop_btn.setFixedHeight(50)
        self.stop_btn.setEnabled(False)
        self.stop_btn.clicked.connect(self.stop_tracking)
        self.setup_button_style(self.stop_btn, "#DC3545")
        control_layout.addWidget(self.stop_btn)

        self.refresh_btn = QPushButton(tr("refresh"))
        self.refresh_btn.setFixedHeight(50)
        self.refresh_btn.clicked.connect(self.refresh_data)
        self.setup_button_style(self.refresh_btn, "#FFC107", text_color="#000000")
        control_layout.addWidget(self.refresh_btn)

        main_layout.addWidget(control_box)

        # Uptime
        uptime_frame = QFrame()
        uptime_layout = QHBoxLayout(uptime_frame)
        uptime_layout.setContentsMargins(20, 10, 20, 10)
        self.uptime_label = QLabel(tr("uptime") + ": Calculating...")
        self.uptime_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #0078D4;")
        uptime_layout.addWidget(self.uptime_label)
        uptime_layout.addStretch()
        main_layout.addWidget(uptime_frame)

        # Tabs
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane { border: 1px solid #0078D4; border-radius: 10px; }
            QTabBar::tab {
                background: #F0F0F0;
                padding: 12px 24px;
                margin: 2px;
                border-top-left-radius: 10px;
                border-top-right-radius: 10px;
            }
            QTabBar::tab:selected { background: #0078D4; color: white; }
        """)

        # Table Tab
        table_tab = QWidget()
        table_layout = QVBoxLayout(table_tab)
        self.table = QTableWidget(0, 5)
        self.table.setHorizontalHeaderLabels([
            tr("app_name"), tr("pid"), tr("usage_time"), tr("cpu_percent"), tr("memory_mb")
        ])
        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.table.setAlternatingRowColors(True)
        self.table.setSortingEnabled(True)
        self.table.setStyleSheet("""
            QTableWidget {
                gridline-color: #0078D4;
                background-color: white;
                alternate-background-color: #F8F9FA;
                selection-background-color: #0078D4;
                color: #212529;
            }
            QHeaderView::section {
                background-color: #0078D4;
                color: white;
                padding: 10px;
                border: none;
            }
        """)
        table_layout.addWidget(self.table)
        self.tabs.addTab(table_tab, tr("active_apps"))

        # Charts Tab
        chart_tab = QWidget()
        chart_layout = QVBoxLayout(chart_tab)
        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_widget = QWidget()
        self.scroll_layout = QVBoxLayout(self.scroll_widget)
        self.scroll_layout.setSpacing(15)
        self.scroll_layout.setContentsMargins(15, 15, 15, 15)
        self.scroll_area.setWidget(self.scroll_widget)
        chart_layout.addWidget(self.scroll_area)
        self.tabs.addTab(chart_tab, "Usage Charts")

        main_layout.addWidget(self.tabs, 1)

        # Status Bar
        self.statusBar = QStatusBar()
        self.statusBar.setStyleSheet("QStatusBar { background: #F8F9FA; color: #0078D4; font-weight: bold; }")
        self.setStatusBar(self.statusBar)
        self.statusBar.showMessage("Ready • System detected")

        # Shortcuts
        QShortcut(QKeySequence("Ctrl+Q"), self, self.close)
        QShortcut(QKeySequence("Ctrl+R"), self, self.refresh_data)
        QShortcut(QKeySequence("F5"), self, self.refresh_data)

    def setup_button_style(self, btn, bg_color, text_color="white"):
        btn.setStyleSheet(f"""
            QPushButton {{
                background-color: {bg_color};
                color: {text_color};
                border: none;
                border-radius: 15px;
                padding: 15px 30px;
                font-size: 16px;
                font-weight: bold;
            }}
            QPushButton:hover {{
                background-color: {self.lighten_color(bg_color)};
            }}
            QPushButton:pressed {{
                background-color: {self.darken_color(bg_color)};
            }}
        """)
        btn.installEventFilter(self)

    def lighten_color(self, color):
        c = QColor(color)
        return QColor(min(c.red() + 30, 255), min(c.green() + 30, 255), min(c.blue() + 30, 255)).name()

    def darken_color(self, color):
        c = QColor(color)
        return QColor(max(c.red() - 30, 0), max(c.green() - 30, 0), max(c.blue() - 30, 0)).name()

    def eventFilter(self, obj, event):
        if event.type() == QEvent.Type.Enter:
            self.animate_button(obj, scale=1.05)
        elif event.type() == QEvent.Type.Leave:
            self.animate_button(obj, scale=1.0)
        return super().eventFilter(obj, event)

    def animate_button(self, btn, scale=1.0):
        geom = btn.geometry()
        center = geom.center()
        new_geom = QRect(
            center.x() - geom.width() * scale / 2,
            center.y() - geom.height() * scale / 2,
            geom.width() * scale,
            geom.height() * scale
        )
        anim = QPropertyAnimation(btn, b"geometry")
        anim.setDuration(200)
        anim.setStartValue(geom)
        anim.setEndValue(new_geom)
        anim.setEasingCurve(QEasingCurve.Type.OutCubic)
        anim.start()

    def add_shadows(self):
        shadow_widgets = [self.findChild(QGroupBox), self.tabs]
        for widget in shadow_widgets:
            if widget:
                shadow = QGraphicsDropShadowEffect()
                shadow.setBlurRadius(20)
                shadow.setXOffset(0)
                shadow.setYOffset(10)
                shadow.setColor(QColor(0, 0, 0, 60))
                widget.setGraphicsEffect(shadow)

    def detect_os(self):
        os_name = platform.system()
        self.statusBar.showMessage(f"Detected: {os_name} • Ready")

    def change_language(self):
        action = self.sender()
        if action:
            self.current_lang = action.data()
            self.apply_language()
            self.retranslate_ui()

    def change_language_combo(self, index):
        langs = ["en", "fa", "zh", "ru"]
        self.current_lang = langs[index]
        self.apply_language()
        self.retranslate_ui()

    def change_theme(self):
        action = self.sender()
        if action:
            self.current_theme = action.data()
            self.apply_theme()

    def change_theme_combo(self, index):
        themes = ["light", "dark", "system", "red", "blue"]
        self.current_theme = themes[index]
        self.apply_theme()

    def apply_language(self):
        global current_lang
        current_lang = self.current_lang
        direction = translations[current_lang]["direction"]
        self.setLayoutDirection(Qt.LayoutDirection.LeftToRight if direction == "ltr" else Qt.LayoutDirection.RightToLeft)
        font = QFont(translations[current_lang]["font_family"], 10)
        QApplication.instance().setFont(font)

    def apply_theme(self):
        app = QApplication.instance()
        palette = QPalette()
        text_color = "#212529"
        accent = translations[self.current_lang]["accent_light"]

        if self.current_theme == "dark":
            text_color = "#FFFFFF"
            accent = translations[self.current_lang]["accent_dark"]
            palette.setColor(QPalette.ColorRole.Window, QColor("#121212"))
            palette.setColor(QPalette.ColorRole.WindowText, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Base, QColor("#1E1E1E"))
            palette.setColor(QPalette.ColorRole.Text, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Button, QColor("#2D2D2D"))
            palette.setColor(QPalette.ColorRole.ButtonText, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Highlight, QColor(accent))
        elif self.current_theme == "light":
            text_color = "#212529"
            palette.setColor(QPalette.ColorRole.Window, QColor("#F8F9FA"))
            palette.setColor(QPalette.ColorRole.WindowText, QColor("#212529"))
            palette.setColor(QPalette.ColorRole.Base, QColor("#FFFFFF"))
            palette.setColor(QPalette.ColorRole.Text, QColor("#212529"))
            palette.setColor(QPalette.ColorRole.Highlight, QColor(accent))
        elif self.current_theme == "red":
            text_color = "#FFFFFF"
            accent = "#FF0000"
            palette.setColor(QPalette.ColorRole.Window, QColor("#2B0000"))
            palette.setColor(QPalette.ColorRole.WindowText, QColor("#FFC0CB"))
        elif self.current_theme == "blue":
            text_color = "#FFFFFF"
            accent = "#0000FF"
            palette.setColor(QPalette.ColorRole.Window, QColor("#000028"))
            palette.setColor(QPalette.ColorRole.WindowText, QColor("#ADD8E6"))
        else:
            palette = app.style().standardPalette()
            text_color = "#000000" if self.is_light_system() else "#FFFFFF"

        app.setPalette(palette)
        self.setStyleSheet(f"""
            QMainWindow {{ background-color: {palette.window().color().name()}; }}
            QLabel {{ color: {text_color}; }}
            QGroupBox {{ border-color: {accent}; color: {text_color}; }}
            QTableWidget {{ selection-background-color: {accent}; color: {text_color}; }}
            QTabBar::tab:selected {{ background: {accent}; }}
            QProgressBar {{ border: 2px solid {accent}; color: {text_color}; }}
            QProgressBar::chunk {{ background-color: {accent}; }}
            QStatusBar {{ color: {accent}; }}
        """)
        self.uptime_label.setStyleSheet(f"color: {accent}; font-size: 20px; font-weight: bold;")

    def is_light_system(self):
        return QApplication.palette().color(QPalette.ColorRole.WindowText).lightness() > 128

    def retranslate_ui(self):
        self.setWindowTitle(tr("title"))
        self.start_btn.setText(tr("start_track"))
        self.stop_btn.setText(tr("stop_track"))
        self.refresh_btn.setText(tr("refresh"))
        self.table.setHorizontalHeaderLabels([
            tr("app_name"), tr("pid"), tr("usage_time"), tr("cpu_percent"), tr("memory_mb")
        ])
        self.tabs.setTabText(0, tr("active_apps"))
        self.tabs.setTabText(1, "Usage Charts")
        self.statusBar.showMessage(f"Language: {self.current_lang} • Theme: {self.current_theme}")

    def start_tracking(self):
        if not self.tracker.isRunning():
            self.tracker.start()
            self.start_btn.setEnabled(False)
            self.stop_btn.setEnabled(True)
            self.statusBar.showMessage(tr("tracking"))
            self.data = {}
            self.update_charts()

    def stop_tracking(self):
        if self.tracker.isRunning():
            self.tracker.stop()
            self.tracker.wait()
        self.start_btn.setEnabled(True)
        self.stop_btn.setEnabled(False)
        self.statusBar.showMessage(tr("stopped"))

    def update_uptime(self, uptime_str):
        self.uptime_str = uptime_str
        self.uptime_label.setText(tr("uptime") + ": " + uptime_str)

    def update_table(self, data):
        self.data = data
        self.table.setRowCount(0)
        for pid, info in data.items():
            row = self.table.rowCount()
            self.table.insertRow(row)
            self.table.setItem(row, 0, QTableWidgetItem(info["name"]))
            self.table.setItem(row, 1, QTableWidgetItem(str(pid)))
            self.table.setItem(row, 2, QTableWidgetItem(str(info["usage"])))
            self.table.setItem(row, 3, QTableWidgetItem(f"{info['cpu']:.1f}"))
            self.table.setItem(row, 4, QTableWidgetItem(f"{info['mem']:.1f}"))
        self.update_charts()

    def update_charts(self):
        for i in reversed(range(self.scroll_layout.count())):
            widget = self.scroll_layout.itemAt(i).widget()
            if widget:
                widget.setParent(None)

        if not self.data:
            no_data = QLabel(tr("no_data"))
            no_data.setStyleSheet("font-size: 18px; color: #666; padding: 50px;")
            no_data.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self.scroll_layout.addWidget(no_data)
            return

        usages = [info["usage"] for info in self.data.values()]
        max_usage = max(usages) if usages else 1
        if max_usage == 0:
            max_usage = 1

        accent = translations[self.current_lang]["accent_dark"] if self.current_theme == "dark" else translations[self.current_lang]["accent_light"]

        for pid, info in self.data.items():
            frame = QFrame()
            frame.setStyleSheet(f"""
                QFrame {{
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #E3F2FD, stop:1 #BBDEFB);
                    border: 1px solid {accent};
                    border-radius: 15px;
                    padding: 15px;
                    margin: 5px;
                }}
            """)
            layout = QVBoxLayout(frame)

            title = QLabel(f"{info['name']} (PID: {pid})")
            title.setStyleSheet(f"font-weight: bold; font-size: 16px; color: {accent};")
            layout.addWidget(title)

            prog = QProgressBar()
            percentage = int(info["usage"] / max_usage * 100) if max_usage > 0 else 0
            prog.setValue(percentage)
            prog.setTextVisible(True)
            prog.setFormat(f"{info['usage']}s • CPU: {info['cpu']:.1f}% • RAM: {info['mem']:.1f} MB")
            prog.setStyleSheet(f"""
                QProgressBar {{
                    border: 2px solid {accent};
                    border-radius: 10px;
                    text-align: center;
                    height: 30px;
                    font-weight: bold;
                    color: #212529;
                }}
                QProgressBar::chunk {{
                    background-color: {accent};
                    border-radius: 8px;
                }}
            """)
            layout.addWidget(prog)

            self.scroll_layout.addWidget(frame)
        self.scroll_layout.addStretch()

    def refresh_data(self):
        self.update_table(self.data)
        self.update_uptime(self.uptime_str)

    def export_data(self):
        if not self.data:
            QMessageBox.information(self, "Export", tr("no_data"))
            return
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"system_activity_{timestamp}.json"
        try:
            with open(filename, "w", encoding="utf-8") as f:
                json.dump({
                    "export_time": datetime.datetime.now().isoformat(),
                    "system_uptime": self.uptime_str,
                    "active_applications": {
                        str(pid): info for pid, info in self.data.items()
                    }
                }, f, ensure_ascii=False, indent=4)
            QMessageBox.information(self, "Export", f"Exported successfully to {filename}")
        except Exception as e:
            QMessageBox.critical(self, "Error", f"Export failed: {str(e)}")

    def show_about(self):
        about_text = f"""
        <h2>{tr("title")} v2.3</h2>
        <p><b>Multi-Platform • Multi-Language • Modern UI</b></p>
        <p>Built with PyQt6 • Supports Windows & Linux</p>
        <p>Features:</p>
        <ul>
            <li>Real-time application tracking</li>
            <li>CPU & Memory usage monitoring</li>
            <li>4 Languages: English • فارسی • 中文 • Русский</li>
            <li>5 Themes with Dark/Light modes</li>
            <li>RTL/LTR layout support</li>
            <li>JSON export • Windows 11 style</li>
        </ul>
        <p>© 2025 • Blue banner removed</p>
        """
        QMessageBox.about(self, tr("about"), about_text)

    def closeEvent(self, event):
        if self.tracker.isRunning():
            self.stop_tracking()
        event.accept()

def tr(key, *args):
    text = translations.get(current_lang, translations["en"]).get(key, key)
    return text.format(*args) if args else text

current_lang = "en"

if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    app.setApplicationName("System Activity Tracker")
    app.setOrganizationName("xAI Tools")
    
    win = MainWindow()
    win.show()
    
    sys.exit(app.exec())