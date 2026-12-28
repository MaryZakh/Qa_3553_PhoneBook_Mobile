"""Проверка окружения перед занятием 1. Запуск (из папки проекта, при запущенных эмуляторе и Appium):
    python tools/check_environment.py
Каждая строка OK/FAIL относится к одному компоненту; при FAIL смотрите docs/TROUBLESHOOTING.md."""
import os
import shutil
import subprocess
import sys

import requests
from dotenv import load_dotenv

load_dotenv()
failed = False


def check(title, ok, details=""):
    global failed
    failed = failed or not ok
    print(f"{'OK  ' if ok else 'FAIL'} {title} {details}")


def run(*command):
    try:
        done = subprocess.run(command, capture_output=True, text=True, timeout=60)
        return done.returncode == 0, (done.stdout + done.stderr).strip()
    except Exception as error:  # noqa: BLE001
        return False, str(error)


check("Python", sys.version_info >= (3, 10), sys.version.split()[0])
check("Файл .env с PB_EMAIL и PB_PASSWORD", bool(os.getenv("PB_EMAIL") and os.getenv("PB_PASSWORD")))
check("adb в PATH", shutil.which("adb") is not None)
ok, out = run("adb", "devices")
devices = [line.split()[0] for line in out.splitlines()[1:] if line.strip().endswith("device")]
check("Устройство или эмулятор подключены (adb devices)", bool(devices), ", ".join(devices))
ok, out = run("adb", "shell", "pm", "list", "packages", "com.sheygam.contactapp")
check("PhoneBook установлен", "com.sheygam.contactapp" in out, "(adb install apps\\contacts-android.apk)")
try:
    status = requests.get(os.getenv("APPIUM_URL", "http://127.0.0.1:4723") + "/status", timeout=5).json()
    check("Appium Server отвечает", status["value"]["ready"], "версия " + status["value"]["build"]["version"])
except Exception as error:  # noqa: BLE001
    check("Appium Server отвечает", False, f"({type(error).__name__}) запустите: appium")
try:
    api = os.getenv("API_URL", "https://contactapp-telran-backend.herokuapp.com/v1")
    answer = requests.post(api + "/user/login/usernamepassword", timeout=20,
                           json={"username": os.getenv("PB_EMAIL"), "password": os.getenv("PB_PASSWORD")})
    check("Backend доступен, логин вашего аккаунта по API", answer.status_code == 200, f"HTTP {answer.status_code}")
except Exception as error:  # noqa: BLE001
    check("Backend доступен", False, type(error).__name__)

if not failed:
    from appium import webdriver
    from appium.options.android import UiAutomator2Options

    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.device_name = os.getenv("DEVICE_NAME", "emulator-5554")
    options.app_package = "com.sheygam.contactapp"
    options.app_activity = ".SplashActivity"
    try:
        driver = webdriver.Remote(os.getenv("APPIUM_URL", "http://127.0.0.1:4723"), options=options)
        check("Appium session создаётся, приложение запускается", True, driver.current_activity)
        driver.quit()
    except Exception as error:  # noqa: BLE001
        check("Appium session создаётся", False, str(error).strip().splitlines()[0][:150])
print("\nИТОГ:", "все проверки пройдены" if not failed else "есть ошибки, см. FAIL выше")
sys.exit(1 if failed else 0)
