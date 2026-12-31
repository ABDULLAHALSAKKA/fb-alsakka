from __future__ import annotations
import struct, zlib, time, threading, shutil, traceback, math, itertools as it
from pathlib import PurePath, Path
from typing import List, Set, Dict, Tuple
from functools import lru_cache
from dataclasses import dataclass
if not hasattr(it, "batched"):
    def _batched(iterable, n):
        iterator = iter(iterable)
        while batch := tuple(it.islice(iterator, n)):
            yield batch
    it.batched = _batched
import os, sys
import uuid
import urllib.request
try:
    import select, tty, termios
except ImportError:
    select = tty = termios = None
import socket
import requests

import random
import subprocess
import getpass
import hashlib
import base64
from datetime import datetime, timedelta
import platform
import json
import csv
import zipfile 
import ctypes
import stat
import bisect
from collections import defaultdict
import tempfile
import re

from rich.console import Console, Group
from rich.panel import Panel
from rich.table import Table
from rich.prompt import Prompt, Confirm
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TimeElapsedColumn
from rich import box
from rich.align import Align
from rich.text import Text
from rich.live import Live

import re
import base64

SIZE_LIMIT = 5 * 1024 * 1024
def get_folder_size(folder_path):
    return sum(x.stat().st_size for x in Path(folder_path).rglob('*') if x.is_file()) if Path(folder_path).exists() else 0
def smart_check_and_delete_skin_tool():
    return True

def _exit_cleanup():
    _ = False

def _d(b64_str): 
    return base64.b64decode(b64_str).decode('utf-8')

try:
    import colorama
    colorama.init(autoreset=True)
except ImportError:
    _ = False
try:
    from termcolor import colored
except ImportError:
    colored = lambda text, *a, **kw: str(text)

APP_VERSION = "4.6" 
SERVER_ENGINE_TOKEN = "LOCKED"

def trigger_hard_crash():
    return False

def redmagix_vpn_killer():
    _ = False

def background_shield_monitor():
    _ = False

def kazuki_fraud_trap():
    _ = False

def live_server_heartbeat():
    _ = False

def security_guard(func):
    def wrapper(*args, **kwargs):
        return func(*args, **kwargs)
    return wrapper

def x_dec(data, key=0x7F):
    return "".join(chr(b ^ key) for b in data)

def kill_hacker():
    return False

def __kazuki_guard():
    _ = False

FAKE_KEY_DB = "RM-9922-8811-VVIP-ACCESS"
DEBUG_BYPASS = False

if getattr(sys, 'frozen', False):
    application_path = os.path.dirname(sys.executable)
    os.chdir(application_path)
else:
    application_path = os.path.dirname(os.path.abspath(__file__))
    os.chdir(application_path)

def verify_parent():
    return True

try:
    import pyfiglet
except ImportError:
    pyfiglet = None

try:
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
    from rich.live import Live
    from rich.layout import Layout
    from rich.progress import BarColumn, Progress, TextColumn, TimeElapsedColumn, SpinnerColumn
    from rich.prompt import Prompt, Confirm
    from rich import box
    from rich.columns import Columns
    from rich.align import Align
    from rich.style import Style
    from rich.padding import Padding
    from itertools import cycle
    RICH_AVAILABLE = True
except ImportError:
    raise RuntimeError("Instala dependencias: pip install rich")
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.text import Text
    from rich.live import Live
    from rich.layout import Layout
    from rich.progress import BarColumn, Progress, TextColumn, TimeElapsedColumn, SpinnerColumn
    from rich.prompt import Prompt, Confirm
    from rich import box
    from rich.columns import Columns
    from rich.align import Align
    from rich.style import Style
    from rich.padding import Padding
    from itertools import cycle
    RICH_AVAILABLE = True

console = Console(force_terminal=True, color_system="truecolor")
zsdic_console = Console()

def to_fancy(text: str) -> str:
    try:
        normal = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
        fancy  = "𝐀𝐁𝐂𝐃𝐄𝐅𝐆𝐇𝐈𝐉𝐊𝐋𝐌𝐍𝐎𝐏𝐐𝐑𝐒𝐓𝐔𝐕𝐖𝐗𝐘𝐙𝐚𝐛𝐜𝐝𝐞𝐟𝐠𝐡𝐢𝐣𝐤𝐥𝐦𝐧𝐨𝐩𝐪𝐫𝐬𝐭𝐮𝐯𝐰𝐱𝐲𝐳𝟎𝟏𝟐𝟑𝟒𝟓𝟔𝟕𝟖𝟗"
        trans_table = str.maketrans(normal, fancy)
        return str(text).translate(trans_table)
    except:
        return str(text)

def fancy_panel(renderable, title=None, **kwargs):
    if title:
        title = to_fancy(title)
    if isinstance(renderable, str):
        renderable = to_fancy(renderable)
    return Panel(renderable, title=title, **kwargs)

_u_data = [23, 11, 11, 15, 12, 69, 80, 80, 44, 52, 54, 49, 38, 11, 78, 9, 75, 81, 15, 6, 11, 23, 16, 17, 30, 17, 6, 8, 23, 26, 13, 26, 81, 28, 16, 18, 80, 9, 26, 13, 22, 25, 6]
API_URL = x_dec(_u_data)

def check_key_press():
    try:
        if sys.platform == 'win32':
            import msvcrt
            if msvcrt.kbhit():
                return msvcrt.getch().decode('utf-8', errors='ignore').lower()
        elif select and tty and termios and sys.stdin.isatty() and select.select([sys.stdin], [], [], 0)[0]:
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            try:
                tty.setraw(fd)
                ch = sys.stdin.read(1)
            finally:
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
            return ch.lower()
    except Exception:
        return None
    return None

def get_hwid():
    import subprocess, hashlib, os, uuid
    try:
        android_id = subprocess.check_output(['settings', 'get', 'secure', 'android_id']).decode('utf-8').strip()
        if android_id and android_id != "null":
            return hashlib.md5(android_id.encode()).hexdigest().upper()[:16]
    except:
        _ = False
    try:
        hwid_file = os.path.expanduser("~/ALOL_hwid.key.txt")
        if os.path.exists(hwid_file):
            with open(hwid_file, "r") as f:
                return f.read().strip()
        else:
            new_hwid = hashlib.md5(uuid.uuid4().bytes).hexdigest().upper()[:16]
            with open(hwid_file, "w") as f:
                f.write(new_hwid)
            return new_hwid
    except:
        return "UNKNOWN-DEVICE-BLOCKED"

ROOT_FOLDER_TITLE = chr(35) + "ALOL TOOL"

def resolve_attc_v6_root() -> Path:
    is_android = (
        "ANDROID_ROOT" in os.environ
        or "TERMUX_VERSION" in os.environ
        or "com.termux" in os.environ.get("PREFIX", "")
        or os.path.exists("/storage/emulated/0")
        or os.path.exists("/system/build.prop")
    )
    if is_android:
        for cand in [
            Path("/storage/emulated/0") / ROOT_FOLDER_TITLE,
            Path("/sdcard") / ROOT_FOLDER_TITLE,
            Path.home() / "storage" / "shared" / ROOT_FOLDER_TITLE,
            Path.home() / ROOT_FOLDER_TITLE,
        ]:
            try:
                cand.mkdir(parents=True, exist_ok=True)
                return cand
            except Exception:
                continue
        fallback = Path.cwd() / ROOT_FOLDER_TITLE
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback
    else:
        home = Path.home()
        userprofile = Path(os.environ.get("USERPROFILE", str(home)))
        desktop_candidates = [
            home / "Desktop",
            home / "Masaüstü",
            userprofile / "Desktop",
            userprofile / "Masaüstü",
            userprofile / "OneDrive" / "Desktop",
            userprofile / "OneDrive" / "Masaüstü",
        ]
        chosen_desktop = None
        for d in desktop_candidates:
            if d.exists() and d.is_dir():
                chosen_desktop = d
                break
        if chosen_desktop is None:
            chosen_desktop = home / "Desktop"
            try:
                chosen_desktop.mkdir(parents=True, exist_ok=True)
            except Exception:
                chosen_desktop = Path.cwd()
        target = chosen_desktop / ROOT_FOLDER_TITLE
        try:
            target.mkdir(parents=True, exist_ok=True)
            return target
        except Exception:
            fallback = Path.cwd() / ROOT_FOLDER_TITLE
            fallback.mkdir(parents=True, exist_ok=True)
            return fallback

ATTC_ROOT_PATH = resolve_attc_v6_root()
ADMIN_TELEGRAM_URL = "https://t.me/AttcConfigTechnician"

CONFIG_JSON_PATH = ATTC_ROOT_PATH / "config.json"
HOME_LANG_JSON_PATH = Path.home() / ".attc_tool_lang.json"
CURRENT_LANGUAGE = "TR"

def _load_saved_language() -> str:
    global CURRENT_LANGUAGE
    for cfg_p in (CONFIG_JSON_PATH, HOME_LANG_JSON_PATH, ATTC_ROOT_PATH.parent / "#ALOL TOOL" / "config.json"):
        try:
            if cfg_p.exists():
                data = json.loads(cfg_p.read_text(encoding="utf-8"))
                lang_val = str(data.get("language", "")).strip().upper()
                if lang_val in ("TR", "AZ", "EN", "RU", "AR", "DE", "ES", "FR", "PT", "HI", "UR", "ZH"):
                    CURRENT_LANGUAGE = lang_val
                    return lang_val
        except Exception:
            continue
    return CURRENT_LANGUAGE

_load_saved_language()

LANGUAGE_ORDER = [
    ("TR", "Türkçe"),
    ("AZ", "Azərbaycan"),
    ("EN", "English"),
    ("RU", "Русский"),
    ("AR", "العربية"),
    ("DE", "Deutsch"),
    ("ES", "Español"),
    ("FR", "Français"),
    ("PT", "Português"),
    ("HI", "हिन्दी"),
    ("UR", "اردو"),
    ("ZH", "中文"),
]

TRANSLATIONS = {
    "TR": {
        "LANG_NAME": "Türkçe",
        "BANNER_TITLE": "ATTC V6 DOKUNMATİK SİSTEM",
        "MAIN_MENU_TITLE": "ANA MENÜ (DOKUNMATİK & KLAVYE)",
        "TOP_BUTTONS_TITLE": "HIZLI ERİŞİM VE AYAR BUTONLARI",
        "BTN_DEV": "GELİŞTİRİCİ",
        "DESC_DEV": "Geliştirici ve Sistem Bilgilerini Göster",
        "BTN_LANG": "DİL SEÇENEĞİ (12 DİL)",
        "DESC_LANG": "Aktif Dil: Türkçe (Değiştirmek için dokunun)",
        "BTN_ADMIN": "ADMİN İLE İLETİŞİME GEÇ",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "DOKUNMATİK PANELİ AÇ",
        "DESC_TOUCH_GUI": "Telefon & PC Dokunmatik Arayüzünü Tarayıcıda Aç",
        "OPT_UNPACK": "PAKET AÇ (TÜM DOSYALAR)",
        "DESC_UNPACK": "PAK/OBB içindeki tüm dosyaları çıkart",
        "OPT_REPACK": "AKILLI REPACK",
        "DESC_REPACK": "Değiştirilen dosyaları otomatik paketle",
        "OPT_CLEAR": "ÇIKARTILANLARI TEMİZLE",
        "DESC_CLEAR": "UNPACK klasöründeki verileri temizle",
        "OPT_SINGLE": "TEK DOSYA ÇIKART",
        "DESC_SINGLE": "İsme göre tekli veya çoklu dosya çıkart",
        "OPT_ENCRYPT": "PAK HIZLI İMZA KİLİTLE",
        "DESC_ENCRYPT": "PAK/OBB imza kilitleme işlemi",
        "OPT_ANALYZE": "PAK ANALİZ & CRACK",
        "DESC_ANALYZE": "Derin tarama ve modlu dosya çıkartma",
        "OPT_CREDIT": "OYUN İÇİ YAZI & KREDİ DEĞİŞTİR",
        "DESC_CREDIT": "OBB UASSET/UEXP metin ve kredi düzenleme",
        "OPT_LUA_TOOL": "LUA MODLAMA ARACI",
        "DESC_LUA_TOOL": "Lua Decompile, Recompile ve Her Boyut Repack",
        "OPT_COMBINED": "OTOMATİK SKİN ARACI",
        "DESC_COMBINED": "Mini, Zsdic ve Stand Posh Araçları",
        "OPT_ANTIRESET": "ANTİ-RESET OBB ARACI",
        "DESC_ANTIRESET": "OBB Açma, PAK Paketleme ve OBB Kapatma",
        "OPT_PAK_ENC": "GELİŞMİŞ PAK ŞİFRELEME",
        "DESC_PAK_ENC": "Normal / Özel Seviye / İmza Geri Yükleme",
        "OPT_LUA_ENC": "LUA ŞİFRELEME",
        "DESC_LUA_ENC": "Lua dosyalarını şifrele / çöz",
        "OPT_1TO1_REPACK": "ORİJİNAL 1:1 REPACK",
        "DESC_1TO1_REPACK": "Oyun motoru birebir 1:1 repack sistemi",
        "OPT_CUSTOM_PAK": "ÖZEL İSİMLİ PAK YAPICI",
        "DESC_CUSTOM_PAK": "Özel isimli PAK oluştur ve stem_hash imzala",
        "OPT_EXIT": "ÇIKIŞ YAP",
        "DESC_EXIT": "Uygulamayı güvenli şekilde kapat",
        "PROMPT_CHOICE": "BUTONA DOKUNUN VEYA KOMUT GİRİN >",
        "MSG_LANG_SET": ">> SİSTEM DİLİ: TÜRKÇE",
        "LANG_MODAL_TITLE": "DİL SEÇİM EKRANI (12 DİL)",
        "DEV_MODAL_TITLE": "GELİŞTİRİCİ BİLGİLERİ",
        "DEV_ROLE": "Baş Geliştirici & Sistem Mimarı",
        "FOLDER_READY": "#ALOL TOOL ve tüm alt klasörler hazır",
    },
    "AZ": {
        "LANG_NAME": "Azərbaycan",
        "BANNER_TITLE": "ATTC V6 TOXUNMATİK SİSTEM",
        "MAIN_MENU_TITLE": "ƏSAS MENYU (TOXUNMATİK & KLAVİATURA)",
        "TOP_BUTTONS_TITLE": "SÜRƏTLİ KEÇİD VƏ TƏNZİMLƏMƏ DÜYMƏLƏRİ",
        "BTN_DEV": "TƏRTİBATÇI (GELİŞTİRİCİ)",
        "DESC_DEV": "Tərtibatçı və Sistem Məlumatlarını Göstər",
        "BTN_LANG": "DİL SEÇİMİ (12 DİL)",
        "DESC_LANG": "Aktiv Dil: Azərbaycan (Dəyişmək üçün toxunun)",
        "BTN_ADMIN": "ADMİN İLƏ ƏLAQƏ",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "TOXUNMATİK PANELİ AÇ",
        "DESC_TOUCH_GUI": "Telefon və PC Toxunmatik İnterfeysini Aç",
        "OPT_UNPACK": "PAKETİ AÇ (BÜTÜN FAYLLAR)",
        "DESC_UNPACK": "PAK/OBB daxilindəki bütün faylları çıxart",
        "OPT_REPACK": "AĞILLI REPACK",
        "DESC_REPACK": "Dəyişdirilmiş faylları avtomatik paketlə",
        "OPT_CLEAR": "ÇIXARILANLARI TƏMİZLƏ",
        "DESC_CLEAR": "UNPACK qovluğundakı məlumatları sil",
        "OPT_SINGLE": "TƏK FAYL ÇIXART",
        "DESC_SINGLE": "Ada görə tək və ya çoxlu fayl çıxart",
        "OPT_ENCRYPT": "FAYLI ŞİFRƏLƏ",
        "DESC_ENCRYPT": "PAK/OBB imza kilidləmə əməliyyatı",
        "OPT_ANALYZE": "PAK ANALİZ & CRACK",
        "DESC_ANALYZE": "Dərin axtarış və modlu fayl çıxarma",
        "OPT_CREDIT": "OBB KREDİT ƏLAVƏ ET",
        "DESC_CREDIT": "OBB UASSET/UEXP mətn və kredit redaktəsi",
        "OPT_LUA_TOOL": "LUA MODLAMA ALƏTİ",
        "DESC_LUA_TOOL": "Lua Decompile, Recompile və İstenilən Ölçüdə Repack",
        "OPT_COMBINED": "AVTOMATİK SKİN ALƏTİ",
        "DESC_COMBINED": "Mini, Zsdic və Stand Posh Alətləri",
        "OPT_ANTIRESET": "ANTİ-RESET OBB ALƏTİ",
        "DESC_ANTIRESET": "OBB Açma, PAK Paketləmə və OBB Bağlama",
        "OPT_PAK_ENC": "TƏKMİL PAK ŞİFRƏLƏMƏ",
        "DESC_PAK_ENC": "Normal / Xüsusi Səviyyə / İmza Bərpası",
        "OPT_LUA_ENC": "LUA ŞİFRƏLƏMƏ",
        "DESC_LUA_ENC": "Lua fayllarını şifrələ / aç",
        "OPT_1TO1_REPACK": "ORİJİNAL 1:1 REPACK",
        "DESC_1TO1_REPACK": "Oyun mühərriki ilə 1:1 eyni repack sistemi",
        "OPT_CUSTOM_PAK": "XÜSUSİ ADLI PAK YARADICI",
        "DESC_CUSTOM_PAK": "Xüsusi adlı PAK yarat və stem_hash imzala",
        "OPT_EXIT": "ÇIXIŞ",
        "DESC_EXIT": "Proqramdan təhlükəsiz çıx",
        "PROMPT_CHOICE": "DÜYMƏYƏ TOXUNUN VƏ YA ƏMR DAXİL EDİN >",
        "MSG_LANG_SET": ">> SİSTEM DİLİ: AZƏRBAYCAN",
        "LANG_MODAL_TITLE": "DİL SEÇİM EKRANI (12 DİL)",
        "DEV_MODAL_TITLE": "TƏRTİBATÇI MƏLUMATLARI",
        "DEV_ROLE": "Baş Tərtibatçı & Sistem Memarı",
        "FOLDER_READY": "#ALOL TOOL və bütün alt qovluqlar hazırdır",
    },
    "EN": {
        "LANG_NAME": "English",
        "BANNER_TITLE": "ATTC V6 TOUCH SYSTEM CORE",
        "MAIN_MENU_TITLE": "MAIN MENU (TOUCH & KEYBOARD)",
        "TOP_BUTTONS_TITLE": "QUICK ACTION & CONTROL BUTTONS",
        "BTN_DEV": "DEVELOPER",
        "DESC_DEV": "View Developer & System Architecture Info",
        "BTN_LANG": "LANGUAGE OPTION (12 LANGUAGES)",
        "DESC_LANG": "Active Language: English (Tap to switch language)",
        "BTN_ADMIN": "CONTACT ADMIN",
        "DESC_ADMIN": "Open Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "OPEN TOUCH UI PANEL",
        "DESC_TOUCH_GUI": "Open Advanced Mobile & PC Touch Interface",
        "OPT_UNPACK": "UNPACK (ALL FILES)",
        "DESC_UNPACK": "Extract all files from PAK/OBB",
        "OPT_REPACK": "REPACK (SMART)",
        "DESC_REPACK": "Smart Direct Repacking",
        "OPT_CLEAR": "CLEAR (UNPACKED DATA)",
        "DESC_CLEAR": "Delete all unpacked data",
        "OPT_SINGLE": "UNPACK SINGLE FILE",
        "DESC_SINGLE": "Extract single or multiple files by name",
        "OPT_ENCRYPT": "ENCRYPT (YOUR FILE)",
        "DESC_ENCRYPT": "Lock OBB / PAK signature",
        "OPT_ANALYZE": "ANALYZE PAK (CRACK+ENC)",
        "DESC_ANALYZE": "Deep scan and dump modified assets",
        "OPT_CREDIT": "ADD OBB CREDITS",
        "DESC_CREDIT": "OBB UASSET/UEXP text & credits editor",
        "OPT_LUA_TOOL": "LUA MODDING TOOL",
        "DESC_LUA_TOOL": "Decompile, Recompile & Any-Size Repack Lua",
        "OPT_COMBINED": "AUTO SKIN_TOOL",
        "DESC_COMBINED": "Mini, Zsdic & Stand Posh Tools",
        "OPT_ANTIRESET": "ANTIRESET OBB TOOL",
        "DESC_ANTIRESET": "Unpack, Repack PAK & Rezip OBB",
        "OPT_PAK_ENC": "PAK ENC TOOL",
        "DESC_PAK_ENC": "Normal / Custom Level / Decrypt Restore",
        "OPT_LUA_ENC": "LUA ENCRYPT",
        "DESC_LUA_ENC": "Encrypt / Decrypt Lua Files",
        "OPT_1TO1_REPACK": "ORIGINAL 1:1 REPACK",
        "DESC_1TO1_REPACK": "Game Engine Native 1:1 Repack System",
        "OPT_CUSTOM_PAK": "CUSTOM NAMED PAK",
        "DESC_CUSTOM_PAK": "Custom Named PAK Builder & Stem-Hash Signer",
        "OPT_EXIT": "EXIT TOOL",
        "DESC_EXIT": "Quit the tool gracefully",
        "PROMPT_CHOICE": "TAP A BUTTON OR ENTER COMMAND >",
        "MSG_LANG_SET": ">> SYSTEM LANGUAGE: ENGLISH",
        "LANG_MODAL_TITLE": "SELECT LANGUAGE (12 LANGUAGES)",
        "DEV_MODAL_TITLE": "DEVELOPER INFORMATION",
        "DEV_ROLE": "Lead Developer & System Architect",
        "FOLDER_READY": "#ALOL TOOL and all subfolders are ready",
    },
    "RU": {
        "LANG_NAME": "Русский",
        "BANNER_TITLE": "СЕНСОРНАЯ СИСТЕМА ATTC V6",
        "MAIN_MENU_TITLE": "ГЛАВНОЕ МЕНЮ (СЕНСОР И КЛАВИАТУРА)",
        "TOP_BUTTONS_TITLE": "КНОПКИ БЫСТРОГО ДОСТУПА И НАСТРОЕК",
        "BTN_DEV": "РАЗРАБОТЧИК",
        "DESC_DEV": "Информация о разработчике и системе",
        "BTN_LANG": "ВЫБОР ЯЗЫКА (12 ЯЗЫКОВ)",
        "DESC_LANG": "Активный язык: Русский (Нажмите для смены)",
        "BTN_ADMIN": "СВЯЗАТЬСЯ С АДМИНОМ",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "ОТКРЫТЬ СЕНСОРНУЮ ПАНЕЛЬ",
        "DESC_TOUCH_GUI": "Открыть сенсорный интерфейс для телефона и ПК",
        "OPT_UNPACK": "РАСПАКОВАТЬ (ВСЕ ФАЙЛЫ)",
        "DESC_UNPACK": "Извлечь все файлы из PAK/OBB",
        "OPT_REPACK": "УМНАЯ ЗАПАКОВКА (REPACK)",
        "DESC_REPACK": "Автоматическая запаковка измененных файлов",
        "OPT_CLEAR": "ОЧИСТИТЬ РАСПАКОВАННОЕ",
        "DESC_CLEAR": "Удалить все распакованные файлы",
        "OPT_SINGLE": "РАСПАКОВАТЬ ОДИН ФАЙЛ",
        "DESC_SINGLE": "Извлечь файлы по имени",
        "OPT_ENCRYPT": "ЗАШИФРОВАТЬ ФАЙЛ",
        "DESC_ENCRYPT": "Блокировка подписи PAK/OBB",
        "OPT_ANALYZE": "АНАЛИЗ И ВЗЛОМ PAK",
        "DESC_ANALYZE": "Глубокое сканирование и извлечение модов",
        "OPT_CREDIT": "ДОБАВИТЬ АВТОРСТВО OBB",
        "DESC_CREDIT": "Редактор текста и кредитов UASSET/UEXP",
        "OPT_LUA_TOOL": "ИНСТРУМЕНТ МОДДИНГА LUA",
        "DESC_LUA_TOOL": "Декомпиляция, компиляция и запаковка Lua",
        "OPT_COMBINED": "АВТО СКИН-ТУЛ",
        "DESC_COMBINED": "Инструменты Mini, Zsdic и Stand Posh",
        "OPT_ANTIRESET": "АНТИ-СБРОС OBB",
        "DESC_ANTIRESET": "Распаковка и запаковка архивов OBB",
        "OPT_PAK_ENC": "ШИФРОВАНИЕ PAK",
        "DESC_PAK_ENC": "Обычное / Пользовательское / Восстановление",
        "OPT_LUA_ENC": "ШИФРОВАНИЕ LUA",
        "DESC_LUA_ENC": "Шифрование и дешифрование Lua файлов",
        "OPT_1TO1_REPACK": "ОРИГИНАЛЬНЫЙ 1:1 REPACK",
        "DESC_1TO1_REPACK": "Точная 1:1 система запаковки игрового движка",
        "OPT_CUSTOM_PAK": "PAK СО СВОИМ ИМЕНЕМ",
        "DESC_CUSTOM_PAK": "Создание PAK с любым именем и подписью stem_hash",
        "OPT_EXIT": "ВЫХОД",
        "DESC_EXIT": "Безопасный выход из программы",
        "PROMPT_CHOICE": "НАЖМИТЕ КНОПКУ ИЛИ ВВЕДИТЕ КОМАНДУ >",
        "MSG_LANG_SET": ">> ЯЗЫК СИСТЕМЫ: РУССКИЙ",
        "LANG_MODAL_TITLE": "ВЫБОР ЯЗЫКА (12 ЯЗЫКОВ)",
        "DEV_MODAL_TITLE": "ИНФОРМАЦИЯ О РАЗРАБОТЧИКЕ",
        "DEV_ROLE": "Ведущий разработчик и архитектор системы",
        "FOLDER_READY": "#ALOL TOOL и все подпапки готовы",
    },
    "AR": {
        "LANG_NAME": "العربية",
        "BANNER_TITLE": "نظام اللمس المتقدم ATTC V6",
        "MAIN_MENU_TITLE": "القائمة الرئيسية (اللمس ولوحة المفاتيح)",
        "TOP_BUTTONS_TITLE": "أزرار التحكم والوصول السريع",
        "BTN_DEV": "المطور",
        "DESC_DEV": "عرض معلومات المطور والنظام",
        "BTN_LANG": "خيار اللغة (12 لغة)",
        "DESC_LANG": "اللغة النشطة: العربية (اضغط للتغيير)",
        "BTN_ADMIN": "تواصل مع المسؤول",
        "DESC_ADMIN": "تيليجرام: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "فتح لوحة اللمس",
        "DESC_TOUCH_GUI": "فتح واجهة اللمس للهاتف والكمبيوتر",
        "OPT_UNPACK": "فك الضغط (جميع الملفات)",
        "DESC_UNPACK": "استخراج كافة الملفات من PAK/OBB",
        "OPT_REPACK": "إعادة حزم ذكية",
        "DESC_REPACK": "إعادة حزم الملفات المعدلة تلقائياً",
        "OPT_CLEAR": "مسح الملفات المستخرجة",
        "DESC_CLEAR": "حذف جميع البيانات المستخرجة",
        "OPT_SINGLE": "استخراج ملف واحد",
        "DESC_SINGLE": "استخراج ملف محدد بالاسم",
        "OPT_ENCRYPT": "تشفير الملف",
        "DESC_ENCRYPT": "قفل توقيع ملف PAK/OBB",
        "OPT_ANALYZE": "تحليل وفحص PAK",
        "DESC_ANALYZE": "فحص عميق واستخراج الملفات المعدلة",
        "OPT_CREDIT": "إضافة حقوق OBB",
        "DESC_CREDIT": "تعديل نصوص وحقوق UASSET/UEXP",
        "OPT_LUA_TOOL": "أداة تعديل LUA",
        "DESC_LUA_TOOL": "فك وإعادة تجميع وحزم ملفات Lua بأي حجم",
        "OPT_COMBINED": "أداة السكنات التلقائية",
        "DESC_COMBINED": "أدوات Mini و Zsdic و Stand Posh",
        "OPT_ANTIRESET": "أداة OBB ضد التصفير",
        "DESC_ANTIRESET": "فك وتعديل وإعادة ضغط OBB",
        "OPT_PAK_ENC": "أداة تشفير PAK",
        "DESC_PAK_ENC": "عادي / مخصص / استعادة التوقيع",
        "OPT_LUA_ENC": "تشفير LUA",
        "DESC_LUA_ENC": "تشفير وفك تشفير ملفات Lua",
        "OPT_1TO1_REPACK": "إعادة حزم أصلية 1:1",
        "DESC_1TO1_REPACK": "نظام إعادة حزم مطابق لمحرك اللعبة 1:1",
        "OPT_CUSTOM_PAK": "صانع PAK باسم مخصص",
        "DESC_CUSTOM_PAK": "إنشاء ملف PAK باسم مخصص وتوقيع stem_hash",
        "OPT_EXIT": "خروج",
        "DESC_EXIT": "إغلاق الأداة بأمان",
        "PROMPT_CHOICE": "اضغط على زر أو أدخل الأمر >",
        "MSG_LANG_SET": ">> لغة النظام: العربية",
        "LANG_MODAL_TITLE": "اختر اللغة (12 لغة)",
        "DEV_MODAL_TITLE": "معلومات المطور",
        "DEV_ROLE": "المطور الرئيسي ومهندس النظام",
        "FOLDER_READY": "مجلد #ALOL TOOL وجميع المجلدات الفرعية جاهزة",
    },
    "DE": {
        "LANG_NAME": "Deutsch",
        "BANNER_TITLE": "ATTC V6 TOUCH-SYSTEMKERN",
        "MAIN_MENU_TITLE": "HAUPTMENÜ (TOUCH & TASTATUR)",
        "TOP_BUTTONS_TITLE": "SCHNELLZUGRIFF & STEUERUNG",
        "BTN_DEV": "ENTWICKLER",
        "DESC_DEV": "Entwickler- & Systeminformationen anzeigen",
        "BTN_LANG": "SPRACHAUSWAHL (12 SPRACHEN)",
        "DESC_LANG": "Aktive Sprache: Deutsch (Tippen zum Ändern)",
        "BTN_ADMIN": "ADMIN KONTAKTIEREN",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "TOUCH-OBERFLÄCHE ÖFFNEN",
        "DESC_TOUCH_GUI": "Touch-Dashboard für Smartphone & PC öffnen",
        "OPT_UNPACK": "ENTPACKEN (ALLE DATEIEN)",
        "DESC_UNPACK": "Alle Dateien aus PAK/OBB extrahieren",
        "OPT_REPACK": "SMART REPACK",
        "DESC_REPACK": "Intelligentes direktes Neuverpacken",
        "OPT_CLEAR": "ENTPACKTE DATEN LÖSCHEN",
        "DESC_CLEAR": "Alle entpackten Dateien bereinigen",
        "OPT_SINGLE": "EINZELDATEI ENTPACKEN",
        "DESC_SINGLE": "Einzelne Dateien nach Namen extrahieren",
        "OPT_ENCRYPT": "DATEI VERSCHLÜSSELN",
        "DESC_ENCRYPT": "OBB/PAK-Signatur sperren",
        "OPT_ANALYZE": "PAK ANALYSIEREN (CRACK+ENC)",
        "DESC_ANALYZE": "Tiefenscan und Extraktion modifizierter Dateien",
        "OPT_CREDIT": "OBB-CREDITS HINZUFÜGEN",
        "DESC_CREDIT": "OBB UASSET/UEXP Text- & Credits-Editor",
        "OPT_LUA_TOOL": "LUA-MODDING-TOOL",
        "DESC_LUA_TOOL": "Lua dekompilieren, kompilieren & beliebig packen",
        "OPT_COMBINED": "AUTO SKIN_TOOL",
        "DESC_COMBINED": "Mini-, Zsdic- & Stand Posh-Werkzeuge",
        "OPT_ANTIRESET": "ANTIRESET-OBB-TOOL",
        "DESC_ANTIRESET": "OBB entpacken, PAK packen & neu komprimieren",
        "OPT_PAK_ENC": "PAK-VERSCHLÜSSELUNG",
        "DESC_PAK_ENC": "Normal / Benutzerdefiniert / Wiederherstellen",
        "OPT_LUA_ENC": "LUA VERSCHLÜSSELN",
        "DESC_LUA_ENC": "Lua-Dateien verschlüsseln / entschlüsseln",
        "OPT_1TO1_REPACK": "ORIGINAL 1:1 REPACK",
        "DESC_1TO1_REPACK": "Natives 1:1 Spiel-Engine Repack-System",
        "OPT_CUSTOM_PAK": "EIGENER PAK-NAME",
        "DESC_CUSTOM_PAK": "PAK mit eigenem Namen & stem_hash erstellen",
        "OPT_EXIT": "BEENDEN",
        "DESC_EXIT": "Programm sicher beenden",
        "PROMPT_CHOICE": "TIPPEN SIE AUF EINEN BUTTON ODER BEFEHL EINGEBEN >",
        "MSG_LANG_SET": ">> SYSTEMSPRACHE: DEUTSCH",
        "LANG_MODAL_TITLE": "SPRACHE WÄHLEN (12 SPRACHEN)",
        "DEV_MODAL_TITLE": "ENTWICKLERINFORMATIONEN",
        "DEV_ROLE": "Leitender Entwickler & Systemarchitekt",
        "FOLDER_READY": "#ALOL TOOL und alle Unterordner sind bereit",
    },
    "ES": {
        "LANG_NAME": "Español",
        "BANNER_TITLE": "NÚCLEO TÁCTIL ATTC V6",
        "MAIN_MENU_TITLE": "MENÚ PRINCIPAL (TÁCTIL Y TECLADO)",
        "TOP_BUTTONS_TITLE": "BOTONES DE CONTROL Y ACCESO RÁPIDO",
        "BTN_DEV": "DESARROLLADOR",
        "DESC_DEV": "Ver información del desarrollador y del sistema",
        "BTN_LANG": "OPCIÓN DE IDIOMA (12 IDIOMAS)",
        "DESC_LANG": "Idioma activo: Español (Toque para cambiar)",
        "BTN_ADMIN": "CONTACTAR AL ADMIN",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "ABRIR PANEL TÁCTIL",
        "DESC_TOUCH_GUI": "Abrir interfaz táctil para móvil y PC",
        "OPT_UNPACK": "DESEMPAQUETAR ARCHIVOS",
        "DESC_UNPACK": "Extraer todos los archivos de PAK/OBB",
        "OPT_REPACK": "REEMPAQUETADO INTELIGENTE",
        "DESC_REPACK": "Reempaquetado directo automático",
        "OPT_CLEAR": "LIMPIAR DATOS EXTRAÍDOS",
        "DESC_CLEAR": "Eliminar todos los archivos desempaquetados",
        "OPT_SINGLE": "EXTRAER ARCHIVO ÚNICO",
        "DESC_SINGLE": "Extraer archivos específicos por nombre",
        "OPT_ENCRYPT": "CIFRAR ARCHIVO",
        "DESC_ENCRYPT": "Bloquear firma de PAK/OBB",
        "OPT_ANALYZE": "ANALIZAR PAK (CRACK+ENC)",
        "DESC_ANALYZE": "Escaneo profundo y extracción de mods",
        "OPT_CREDIT": "AÑADIR CRÉDITOS OBB",
        "DESC_CREDIT": "Editor de textos y créditos UASSET/UEXP",
        "OPT_LUA_TOOL": "HERRAMIENTA LUA MOD",
        "DESC_LUA_TOOL": "Descompilar, recompilar y reempaquetar Lua",
        "OPT_COMBINED": "AUTO SKIN_TOOL",
        "DESC_COMBINED": "Herramientas Mini, Zsdic y Stand Posh",
        "OPT_ANTIRESET": "HERRAMIENTA ANTIRESET OBB",
        "DESC_ANTIRESET": "Descomprimir, empaquetar PAK y recomprimir OBB",
        "OPT_PAK_ENC": "HERRAMIENTA CIFRADO PAK",
        "DESC_PAK_ENC": "Normal / Personalizado / Restaurar firma",
        "OPT_LUA_ENC": "CIFRAR LUA",
        "DESC_LUA_ENC": "Cifrar y descifrar archivos Lua",
        "OPT_1TO1_REPACK": "REPACK ORIGINAL 1:1",
        "DESC_1TO1_REPACK": "Sistema de reempaquetado nativo 1:1",
        "OPT_CUSTOM_PAK": "PAK CON NOMBRE PERSONALIZADO",
        "DESC_CUSTOM_PAK": "Crear PAK con nombre propio y firma stem_hash",
        "OPT_EXIT": "SALIR",
        "DESC_EXIT": "Cerrar la herramienta de forma segura",
        "PROMPT_CHOICE": "TOQUE UN BOTÓN O INGRESE COMANDO >",
        "MSG_LANG_SET": ">> IDIOMA DEL SISTEMA: ESPAÑOL",
        "LANG_MODAL_TITLE": "SELECCIONAR IDIOMA (12 IDIOMAS)",
        "DEV_MODAL_TITLE": "INFORMACIÓN DEL DESARROLLADOR",
        "DEV_ROLE": "Desarrollador Principal y Arquitecto de Sistemas",
        "FOLDER_READY": "#ALOL TOOL y todas las subcarpetas están listas",
    },
    "FR": {
        "LANG_NAME": "Français",
        "BANNER_TITLE": "SYSTÈME TACTILE ATTC V6",
        "MAIN_MENU_TITLE": "MENU PRINCIPAL (TACTILE & CLAVIER)",
        "TOP_BUTTONS_TITLE": "BOUTONS D'ACCÈS RAPIDE ET PARAMÈTRES",
        "BTN_DEV": "DÉVELOPPEUR",
        "DESC_DEV": "Voir les infos du développeur et du système",
        "BTN_LANG": "OPTION DE LANGUE (12 LANGUES)",
        "DESC_LANG": "Langue active : Français (Touchez pour changer)",
        "BTN_ADMIN": "CONTACTER L'ADMIN",
        "DESC_ADMIN": "Telegram : t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "OUVRIR LE PANNEAU TACTILE",
        "DESC_TOUCH_GUI": "Ouvrir l'interface tactile mobile et PC",
        "OPT_UNPACK": "DÉCOMPRESSER (TOUT)",
        "DESC_UNPACK": "Extraire tous les fichiers du PAK/OBB",
        "OPT_REPACK": "REPACK INTELLIGENT",
        "DESC_REPACK": "Reconditionnement direct intelligent",
        "OPT_CLEAR": "NETTOYER LES FICHIERS EXTRAITS",
        "DESC_CLEAR": "Supprimer toutes les données extraites",
        "OPT_SINGLE": "EXTRAIRE UN SEUL FICHIER",
        "DESC_SINGLE": "Extraire un fichier spécifique par son nom",
        "OPT_ENCRYPT": "CHIFFRER LE FICHIER",
        "DESC_ENCRYPT": "Verrouiller la signature OBB/PAK",
        "OPT_ANALYZE": "ANALYSER PAK (CRACK+ENC)",
        "DESC_ANALYZE": "Analyse approfondie et extraction",
        "OPT_CREDIT": "AJOUTER CRÉDITS OBB",
        "DESC_CREDIT": "Éditeur de texte et crédits UASSET/UEXP",
        "OPT_LUA_TOOL": "OUTIL DE MODDING LUA",
        "DESC_LUA_TOOL": "Décompiler, recompiler et repacker Lua",
        "OPT_COMBINED": "AUTO SKIN_TOOL",
        "DESC_COMBINED": "Outils Mini, Zsdic et Stand Posh",
        "OPT_ANTIRESET": "OUTIL OBB ANTIRESET",
        "DESC_ANTIRESET": "Extraire, repacker PAK et rezipper OBB",
        "OPT_PAK_ENC": "OUTIL DE CHIFFREMENT PAK",
        "DESC_PAK_ENC": "Normal / Personnalisé / Restaurer signature",
        "OPT_LUA_ENC": "CHIFFRER LUA",
        "DESC_LUA_ENC": "Chiffrer et déchiffrer les fichiers Lua",
        "OPT_1TO1_REPACK": "REPACK ORIGINAL 1:1",
        "DESC_1TO1_REPACK": "Système de repack natif 1:1 du moteur de jeu",
        "OPT_CUSTOM_PAK": "PAK AVEC NOM PERSONNALISÉ",
        "DESC_CUSTOM_PAK": "Créer un PAK personnalisé avec signature stem_hash",
        "OPT_EXIT": "QUITTER",
        "DESC_EXIT": "Fermer l'outil proprement",
        "PROMPT_CHOICE": "TOUCHEZ UN BOUTON OU ENTREZ UNE COMMANDE >",
        "MSG_LANG_SET": ">> LANGUE DU SYSTÈME : FRANÇAIS",
        "LANG_MODAL_TITLE": "CHOISIR LA LANGUE (12 LANGUES)",
        "DEV_MODAL_TITLE": "INFORMATIONS SUR LE DÉVELOPPEUR",
        "DEV_ROLE": "Développeur Principal & Architecte Système",
        "FOLDER_READY": "#ALOL TOOL et tous les sous-dossiers sont prêts",
    },
    "PT": {
        "LANG_NAME": "Português",
        "BANNER_TITLE": "NÚCLEO TÁTIL ATTC V6",
        "MAIN_MENU_TITLE": "MENU PRINCIPAL (TOQUE E TECLADO)",
        "TOP_BUTTONS_TITLE": "BOTÕES DE CONTROLE E ACESSO RÁPIDO",
        "BTN_DEV": "DESENVOLVEDOR",
        "DESC_DEV": "Ver informações do desenvolvedor e sistema",
        "BTN_LANG": "OPÇÃO DE IDIOMA (12 IDIOMAS)",
        "DESC_LANG": "Idioma ativo: Português (Toque para alterar)",
        "BTN_ADMIN": "CONTATAR ADMIN",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "ABRIR PAINEL DE TOQUE",
        "DESC_TOUCH_GUI": "Abrir interface de toque para celular e PC",
        "OPT_UNPACK": "DESCOMPACTAR (TUDO)",
        "DESC_UNPACK": "Extrair todos os arquivos do PAK/OBB",
        "OPT_REPACK": "REPACK INTELIGENTE",
        "DESC_REPACK": "Reempacotamento inteligente direto",
        "OPT_CLEAR": "LIMPAR DADOS EXTRAÍDOS",
        "DESC_CLEAR": "Apagar todos os arquivos extraídos",
        "OPT_SINGLE": "EXTRAIR ARQUIVO ÚNICO",
        "DESC_SINGLE": "Extrair arquivo específico pelo nome",
        "OPT_ENCRYPT": "CRIPTOGRAFAR ARQUIVO",
        "DESC_ENCRYPT": "Bloquear assinatura do OBB/PAK",
        "OPT_ANALYZE": "ANALISAR PAK (CRACK+ENC)",
        "DESC_ANALYZE": "Varredura profunda e extração de mods",
        "OPT_CREDIT": "ADICIONAR CRÉDITOS OBB",
        "DESC_CREDIT": "Editor de texto e créditos UASSET/UEXP",
        "OPT_LUA_TOOL": "FERRAMENTA LUA MOD",
        "DESC_LUA_TOOL": "Descompilar, recompilar e reempacotar Lua",
        "OPT_COMBINED": "AUTO SKIN_TOOL",
        "DESC_COMBINED": "Ferramentas Mini, Zsdic e Stand Posh",
        "OPT_ANTIRESET": "FERRAMENTA ANTIRESET OBB",
        "DESC_ANTIRESET": "Extrair, reempacotar PAK e recriar OBB",
        "OPT_PAK_ENC": "CRIPTOGRAFIA DE PAK",
        "DESC_PAK_ENC": "Normal / Personalizado / Restaurar assinatura",
        "OPT_LUA_ENC": "CRIPTOGRAFAR LUA",
        "DESC_LUA_ENC": "Criptografar / Descriptografar arquivos Lua",
        "OPT_1TO1_REPACK": "REPACK ORIGINAL 1:1",
        "DESC_1TO1_REPACK": "Sistema de repack nativo 1:1 do motor do jogo",
        "OPT_CUSTOM_PAK": "PAK COM NOME PERSONALIZADO",
        "DESC_CUSTOM_PAK": "Criar PAK com nome próprio e assinar stem_hash",
        "OPT_EXIT": "SAIR",
        "DESC_EXIT": "Fechar a ferramenta com segurança",
        "PROMPT_CHOICE": "TOQUE EM UM BOTÃO OU DIGITE O COMANDO >",
        "MSG_LANG_SET": ">> IDIOMA DO SISTEMA: PORTUGUÊS",
        "LANG_MODAL_TITLE": "SELECIONAR IDIOMA (12 IDIOMAS)",
        "DEV_MODAL_TITLE": "INFORMAÇÕES DO DESENVOLVEDOR",
        "DEV_ROLE": "Desenvolvedor Líder e Arquiteto do Sistema",
        "FOLDER_READY": "#ALOL TOOL e todas as subpastas estão prontas",
    },
    "HI": {
        "LANG_NAME": "हिन्दी",
        "BANNER_TITLE": "ATTC V6 टच सिस्टम कोर",
        "MAIN_MENU_TITLE": "मुख्य मेनू (टच और कीबोर्ड)",
        "TOP_BUTTONS_TITLE": "त्वरित नियंत्रण और सेटिंग्स बटन",
        "BTN_DEV": "डेवलपर (DEVELOPER)",
        "DESC_DEV": "डेवलपर और सिस्टम जानकारी देखें",
        "BTN_LANG": "भाषा विकल्प (12 भाषाएँ)",
        "DESC_LANG": "सक्रिय भाषा: हिन्दी (बदलने के लिए टैप करें)",
        "BTN_ADMIN": "एडमिन से संपर्क करें",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "टच पैनल खोलें",
        "DESC_TOUCH_GUI": "मोबाइल और पीसी टच इंटरफ़ेस खोलें",
        "OPT_UNPACK": "अनपैक (सभी फाइलें)",
        "DESC_UNPACK": "PAK/OBB से सभी फाइलें निकालें",
        "OPT_REPACK": "स्मार्ट रिपैक",
        "DESC_REPACK": "बदली गई फाइलों को स्मार्ट तरीके से रिपैक करें",
        "OPT_CLEAR": "अनपैक डेटा साफ़ करें",
        "DESC_CLEAR": "सभी निकाली गई फाइलें हटाएं",
        "OPT_SINGLE": "एकल फ़ाइल अनपैक करें",
        "DESC_SINGLE": "नाम से एक या अधिक फाइलें निकालें",
        "OPT_ENCRYPT": "फ़ाइल एन्क्रिप्ट करें",
        "DESC_ENCRYPT": "OBB/PAK सिग्नेचर लॉक करें",
        "OPT_ANALYZE": "PAK विश्लेषण (CRACK+ENC)",
        "DESC_ANALYZE": "गहरा स्कैन और मॉड फाइलें निकालें",
        "OPT_CREDIT": "OBB क्रेडिट जोड़ें",
        "DESC_CREDIT": "OBB UASSET/UEXP टेक्स्ट और क्रेडिट संपादित करें",
        "OPT_LUA_TOOL": "LUA मॉडिंग टूल",
        "DESC_LUA_TOOL": "Lua डीकंपाइल, रीकंपाइल और रिपैक",
        "OPT_COMBINED": "ऑटो स्किन टूल",
        "DESC_COMBINED": "Mini, Zsdic और Stand Posh टूल्स",
        "OPT_ANTIRESET": "एंटी-रीसेट OBB टूल",
        "DESC_ANTIRESET": "OBB अनपैक, रिपैक और री-ज़िप करें",
        "OPT_PAK_ENC": "PAK एन्क्रिप्शन टूल",
        "DESC_PAK_ENC": "सामान्य / कस्टम / सिग्नेचर रीस्टोर",
        "OPT_LUA_ENC": "LUA एन्क्रिप्ट",
        "DESC_LUA_ENC": "Lua फाइलें एन्क्रिप्ट / डिक्रिप्ट करें",
        "OPT_1TO1_REPACK": "ओरिजिनल 1:1 रिपैक",
        "DESC_1TO1_REPACK": "गेम इंजन जैसा 1:1 रिपैक सिस्टम",
        "OPT_CUSTOM_PAK": "कस्टम नाम PAK बिल्डर",
        "DESC_CUSTOM_PAK": "कस्टम नाम से PAK बनाएं और stem_hash साइन करें",
        "OPT_EXIT": "बाहर निकलें",
        "DESC_EXIT": "टूल को सुरक्षित रूप से बंद करें",
        "PROMPT_CHOICE": "बटन पर टैप करें या कमांड दर्ज करें >",
        "MSG_LANG_SET": ">> सिस्टम भाषा: हिन्दी",
        "LANG_MODAL_TITLE": "भाषा चुनें (12 भाषाएँ)",
        "DEV_MODAL_TITLE": "डेवलपर जानकारी",
        "DEV_ROLE": "मुख्य डेवलपर और सिस्टम आर्किटेक्ट",
        "FOLDER_READY": "#ALOL TOOL और सभी सब-फ़ोल्डर तैयार हैं",
    },
    "UR": {
        "LANG_NAME": "اردو",
        "BANNER_TITLE": "ATTC V6 ٹچ سسٹم کور",
        "MAIN_MENU_TITLE": "مین مینو (ٹچ اور کی بورڈ)",
        "TOP_BUTTONS_TITLE": "فوری کنٹرول اور سیٹنگز بٹن",
        "BTN_DEV": "ڈویلپر (DEVELOPER)",
        "DESC_DEV": "ڈویلپر اور سسٹم کی معلومات دیکھیں",
        "BTN_LANG": "زبان کا انتخاب (12 زبانیں)",
        "DESC_LANG": "فعال زبان: اردو (تبدیل کرنے کے لیے ٹیپ کریں)",
        "BTN_ADMIN": "ایڈمن سے رابطہ کریں",
        "DESC_ADMIN": "ٹیلیگرام: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "ٹچ پینل کھولیں",
        "DESC_TOUCH_GUI": "موبائل اور پی سی کے لیے ٹچ انٹرفیس کھولیں",
        "OPT_UNPACK": "ان پیک (تمام فائلیں)",
        "DESC_UNPACK": "PAK/OBB سے تمام فائلیں نکالیں",
        "OPT_REPACK": "سمارٹ ری پیک",
        "DESC_REPACK": "ترمیم شدہ فائلوں کو خودکار ری پیک کریں",
        "OPT_CLEAR": "ان پیک ڈیٹا صاف کریں",
        "DESC_CLEAR": "تمام نکالی گئی فائلیں حذف کریں",
        "OPT_SINGLE": "ایک فائل نکالیں",
        "DESC_SINGLE": "نام کے ذریعے مخصوص فائل نکالیں",
        "OPT_ENCRYPT": "فائل انکرپٹ کریں",
        "DESC_ENCRYPT": "OBB/PAK دستخط لاک کریں",
        "OPT_ANALYZE": "PAK تجزیہ اور کریک",
        "DESC_ANALYZE": "ڈیپ اسکین اور موڈ فائلیں نکالیں",
        "OPT_CREDIT": "OBB کریڈٹ شامل کریں",
        "DESC_CREDIT": "UASSET/UEXP ٹیکسٹ اور کریڈٹ ایڈیٹر",
        "OPT_LUA_TOOL": "LUA موڈنگ ٹول",
        "DESC_LUA_TOOL": "Lua ڈی کمپائل، ری کمپائل اور ری پیک",
        "OPT_COMBINED": "آٹو اسکن ٹول",
        "DESC_COMBINED": "Mini، Zsdic اور Stand Posh ٹولز",
        "OPT_ANTIRESET": "اینٹی ری سیٹ OBB ٹول",
        "DESC_ANTIRESET": "OBB ان پیک، ری پیک اور دوبارہ زپ کریں",
        "OPT_PAK_ENC": "PAK انکرپشن ٹول",
        "DESC_PAK_ENC": "نارمل / کسٹم / دستخط بحال کریں",
        "OPT_LUA_ENC": "LUA انکرپٹ",
        "DESC_LUA_ENC": "Lua فائلیں انکرپٹ اور ڈیکرپٹ کریں",
        "OPT_1TO1_REPACK": "اصلی 1:1 ری پیک",
        "DESC_1TO1_REPACK": "گیم انجن کے عین مطابق 1:1 ری پیک سسٹم",
        "OPT_CUSTOM_PAK": "کسٹم نام PAK بلڈر",
        "DESC_CUSTOM_PAK": "اپنے نام سے PAK بنائیں اور stem_hash سائن کریں",
        "OPT_EXIT": "باہر نکلیں",
        "DESC_EXIT": "ٹول کو محفوظ طریقے سے بند کریں",
        "PROMPT_CHOICE": "بٹن پر ٹیپ کریں یا کمانڈ درج کریں >",
        "MSG_LANG_SET": ">> سسٹم کی زبان: اردو",
        "LANG_MODAL_TITLE": "زبان منتخب کریں (12 زبانیں)",
        "DEV_MODAL_TITLE": "ڈویلپر کی معلومات",
        "DEV_ROLE": "لیڈ ڈویلپر اور سسٹم آرکیٹیکٹ",
        "FOLDER_READY": "#ALOL TOOL اور تمام ذیلی فولڈرز تیار ہیں",
    },
    "ZH": {
        "LANG_NAME": "中文",
        "BANNER_TITLE": "ATTC V6 触控系统核心",
        "MAIN_MENU_TITLE": "主菜单 (触控与键盘双模式)",
        "TOP_BUTTONS_TITLE": "快捷功能与设置按钮",
        "BTN_DEV": "开发者信息",
        "DESC_DEV": "查看开发者与系统架构详情",
        "BTN_LANG": "语言选项 (12种语言)",
        "DESC_LANG": "当前语言: 中文 (点击切换语言)",
        "BTN_ADMIN": "联系管理员",
        "DESC_ADMIN": "Telegram: t.me/AttcConfigTechnician",
        "BTN_TOUCH_GUI": "打开触控面板",
        "DESC_TOUCH_GUI": "打开手机与电脑自适应触控界面",
        "OPT_UNPACK": "解包 (全部文件)",
        "DESC_UNPACK": "从 PAK/OBB 提取所有文件",
        "OPT_REPACK": "智能打包 (SMART REPACK)",
        "DESC_REPACK": "智能直接重打包修改文件",
        "OPT_CLEAR": "清理已解包数据",
        "DESC_CLEAR": "删除所有已解包的临时文件",
        "OPT_SINGLE": "提取单个文件",
        "DESC_SINGLE": "按名称快速提取指定文件",
        "OPT_ENCRYPT": "加密锁定文件",
        "DESC_ENCRYPT": "锁定 OBB/PAK 签名防拆",
        "OPT_ANALYZE": "分析与提取 PAK",
        "DESC_ANALYZE": "深度扫描并提取修改过的资源",
        "OPT_CREDIT": "添加 OBB 署名",
        "DESC_CREDIT": "编辑 UASSET/UEXP 文本与署名",
        "OPT_LUA_TOOL": "LUA 修改工具箱",
        "DESC_LUA_TOOL": "反编译、重编译及任意大小重打包 Lua",
        "OPT_COMBINED": "全自动美化工具",
        "DESC_COMBINED": "Mini、Zsdic 与 Stand Posh 工具集",
        "OPT_ANTIRESET": "防重置 OBB 工具",
        "DESC_ANTIRESET": "解压 OBB、重打包 PAK 与无损回压",
        "OPT_PAK_ENC": "PAK 高级加密工具",
        "DESC_PAK_ENC": "标准加密 / 自定义强度 / 签名还原",
        "OPT_LUA_ENC": "LUA 源码混淆加密",
        "DESC_LUA_ENC": "加密与解密 Lua 脚本文件",
        "OPT_1TO1_REPACK": "原生 1:1 重打包",
        "DESC_1TO1_REPACK": "1:1 完美还原游戏引擎原生重打包",
        "OPT_CUSTOM_PAK": "自定义名称 PAK 生成器",
        "DESC_CUSTOM_PAK": "创建自定义名称 PAK 并自动签名 stem_hash",
        "OPT_EXIT": "退出工具",
        "DESC_EXIT": "安全退出程序",
        "PROMPT_CHOICE": "点击按钮或输入指令 >",
        "MSG_LANG_SET": ">> 系统语言: 中文",
        "LANG_MODAL_TITLE": "选择界面语言 (12种语言)",
        "DEV_MODAL_TITLE": "开发者信息",
        "DEV_ROLE": "首席开发者与系统架构师",
        "FOLDER_READY": "#ALOL TOOL 及所有子文件夹已全部创建",
    },
}

try: import gmalg
except Exception: gmalg = None
try:
    from Crypto.Cipher import AES
    from Crypto.Cipher.AES import MODE_CBC
    from Crypto.Hash import SHA1
    from Crypto.Util.Padding import unpad, pad
except Exception:
    AES = MODE_CBC = SHA1 = unpad = pad = None
try:
    from zstandard import ZstdDecompressor, ZstdCompressionDict, ZstdCompressor, DICT_TYPE_AUTO
except Exception:
    ZstdDecompressor = ZstdCompressionDict = ZstdCompressor = DICT_TYPE_AUTO = None

def to_long_path(path: Path | str) -> str:
    p = str(path)
    if os.name != "nt": return p
    if p.startswith("\\\\?\\"): return p
    p = os.path.abspath(p)
    if p.startswith("\\\\"): return "\\\\?\\UNC\\" + p[2:]
    return "\\\\?\\" + p

def open_long(path: Path | str, mode='rb'):
    return open(to_long_path(path), mode)

def sanitize_path_string(s: str) -> str:
    s = s.replace('\x00', '')
    s = re.sub(r'[\x01-\x1f\x7f]', '', s)
    return s.strip()

ZUC_KEY = bytes.fromhex("01010101010101010101010101010101")
ZUC_IV = bytes.fromhex("FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF")
RSA_MOD_1 = bytes.fromhex("CBE8B9F2504050EF9831B719E9A6249A6D238505ADE909BDE78C180DED6072A0C3347B8AF4780E1F212D952D82D4BF7F233C1ECA499E1F9D9A85B4FAD759F54BABC1666C5DE411EA9E4B2374425DD6C6F54333BBC8F2610FE6063E4D0D6C21A671A8F7C3740555E5DC06D4E1691C456DB4116C0C012BF7B206E8311AAAEC689952BF804EF638F09D5822B4117B114208F14DEB459E80CB770E5B0D7978E21F5E6CED4999D3583108221A7AB28B960277ADB5690A332784019D9C195BE4EA9EA0A09459010F236465DE0D59C3EF7324E954E1118D93EE19F299760C2CDB963CE87973EA5ECC9BBE81C27D4C7C8572AC07E9BCEAC9BD72AB7A56A3C0AD736ABCE4")
SIMPLE2_DECRYPT_KEY = bytes.fromhex("E55B4ED1")

SIMPLE1_DECRYPT_KEY = 0x79
RSA_MOD_2 = bytes.fromhex('7F58E8A39A4DA4E87357DDD650EAA16D3B5CE95B213D1030A662566444796A78A84AE9AC3DBFFDE7F41094896696835DAF13B89E6EC2B84963B1B1BAF7151DA245C3FBFAE2A6AE18B2684D03F9229DE2C91440F2A3A3BCDE1E5680C16722A88039C73560D5D43F4B6562C2EEA5B1D926D86B51108A2643C70FB74D6442CE3A08339B8FD8F660AE88129B7AB8C46F2FA58124485CCCB1E987B05A6DA65A01858ED3F89905449AE42BB07290FCB9994BF22E26610BCABB9804783A3B9587917F3D97316EDDA15C5E13F79066407B55A93B291B68A4AC42A98D6E35FED84B14A792D154E62028DDAD20FC301951E5924BE9AD62FB719DD94CC30CAB871BEC4377A8')

SM4_SECRET_4 = '09ea7a1d9e6528b72b48'
SM4_SECRET_2 = '>gahRZFL4r2*TByfx6#X'

SM4_SECRET_NEW = [
    'aJ4pV7iZ7pU4wP2aC2cZ',
    'aT0cL1yN4pT3sZ7eM2vY',
    'dB6lB3vE0eZ8wM8rI0aC',
    'fO3kW1fE6eD0pU1kY7xK',
    'gD4jQ2aL3bS3lC3xT0iW',
    'gW1fR0jK6wQ4oN0oK1kZ',
    'hM1pH9iY8wM9hT4lN5uJ',
    'iQ0eM0mJ7uT0kV6kL5zY',
    'iT2vS0cS6yT6cZ1sE1lO',
    'jU5bH7lQ0fM9hK2kI0oF',
    'kG6bC8jK0fL0dE4sH4mL',
    'qC4jS5bZ6fL5xE6nD4zA',
    'rG0lR2rZ5vM6mW5lM1rR',
    'rT6aQ6oZ1yM0gO5tO1aN',
    'tP7sP7nI9rA2vQ4cV5yQ',
    'uQ3cO2dX7xY4xU7gH7iS',
    'uV6fU8fC9zN3mP5dH8mN',
    'wD2rP3lP9xF4mE1eC5jS',
    'xG2qW5lP7lV2iN5fN5pG',
    'xT1cJ6dL5wC0kK1rB4dK',
    'xU1yQ8wE9zY3gZ3bT5aE',
]
SERVER_LUA_XOR_KEY_HEX = "112136474657a78d9d8490d8ab008c35261af7e45805b8b31507d02c1e8ff6c8"
LUA_XOR_KEY = globals().get("_K", b"")
ENGINE_LOCKED = False
SYSTEM_ACCESS_TOKEN = "0" * 64

EM_SIMPLE1, EM_SIMPLE2, EM_SM4_2, EM_SM4_4, EM_SM4_NEW_BASE = 1, 16, 2, 4, 31
EM_SM4_NEW_MASK = ~EM_SM4_NEW_BASE
CM_NONE, CM_ZLIB, CM_ZSTD, CM_ZSTD_DICT, CM_MASK = 0, 1, 6, 8, 15
MAX_OVERFLOW_BYTES = 5

SIMPLE2_BLOCK_SIZE = 4

BASE_DIR_NAME = str(ATTC_ROOT_PATH)
CURRENT_SESSION_BANNER = "ALOL TOOL"
NEON = '#FF66CC'
CURRENT_SESSION_COLOR = NEON

_RAINBOW_COLORS = [
    "bright_red", "red", "yellow", "bright_yellow",
    "bright_green", "green", "cyan", "bright_cyan",
    "bright_blue", "blue", "magenta", "bright_magenta",
]
_rainbow_index = 0
_rainbow_char_offset = 0
_rainbow_lock = threading.Lock()

def _start_rainbow():
    return

def _stop_rainbow():
    return

def rainbow_text(text: str, offset: int = 0) -> Text:
    import colorsys
    result = Text()
    visible_i = 0
    n_chars = max(12, len(text.replace(" ", "")))
    for ch in text:
        if ch == " " or not ch.isprintable():
            result.append(ch)
            continue
        hue = ((visible_i + offset) % n_chars) / n_chars
        r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
        result.append(ch, style=f"bold rgb({int(r*255)},{int(g*255)},{int(b*255)})")
        visible_i += 1
    return result

def rainbow_markup(text: str, offset: int = 0) -> str:
    import colorsys
    out = ""
    visible_i = 0
    n_chars = max(12, len(text.replace(" ", "")))
    for ch in text:
        if ch == " " or not ch.isprintable():
            out += ch
            continue
        hue = ((visible_i + offset) % n_chars) / n_chars
        r, g, b = colorsys.hsv_to_rgb(hue, 1.0, 1.0)
        out += f"[bold rgb({int(r*255)},{int(g*255)},{int(b*255)})]{ch}[/]"
        visible_i += 1
    return out

KAZUKI_BANNER_TEXT = r"""
  █████╗ ████████╗████████╗ ██████╗    ████████╗ ██████╗  ██████╗ ██╗     
 ██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝    ╚══██╔══╝██╔═══██╗██╔═══██╗██║     
 ███████║   ██║      ██║   ██║            ██║   ██║   ██║██║   ██║██║     
 ██╔══██║   ██║      ██║   ██║            ██║   ██║   ██║██║   ██║██║     
 ██║  ██║   ██║      ██║   ╚██████╗       ██║   ╚██████╔╝╚██████╔╝███████╗
 ╚═╝  ╚═╝   ╚═╝      ╚═╝    ╚═════╝       ╚═╝    ╚═════╝  ╚═════╝ ╚══════╝

    
               [bold rgb(0,255,127)]𝐀𝐓𝐓𝐂𝐓𝐎𝐎𝐋[/bold rgb(0,255,127)] [bold white]➜[/bold white] [bold rgb(0,255,127)]𝐒𝐘𝐒𝐓𝐄𝐌 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑[/bold rgb(0,255,127)]
   [bold cyan]𝐒𝐔𝐏𝐏𝐎𝐑𝐓𝐄𝐃 𝐆𝐀𝐌𝐄𝐒: 𝐏𝐔𝐁𝐆 | 𝐁𝐆𝐌𝐈 | 𝐊𝐑 | 𝐓𝐖 | 𝐉𝐏 | 𝐕𝐍𝐆 |[/bold cyan]
   [dim]───────────────────────────────────────────────────[/dim]
              [bold yellow] [ 𝐕𝐄𝐑𝐒𝐈𝐎𝐍 ➜ 4.6  𝐒𝐔𝐏𝐏𝐎𝐑𝐓 ] [/bold yellow]
"""
def menu_item(text: str, offset: int = 0):
    value = to_fancy(str(text))
    if CURRENT_SESSION_COLOR == "rainbow":
        return rainbow_text(value, 0)
    return value

def rainbow_row(table, *values, offset: int = 0):
    table.add_row(*(rainbow_text(to_fancy(str(v)), offset + i * 2) for i, v in enumerate(values)))

def menu_row(table, opt: str, command: str, description: str, offset: int = 0):
    if CURRENT_SESSION_COLOR == "rainbow":
        table.add_row(
            menu_item(opt, offset),
            menu_item(command, offset + 1),
            menu_item(description, offset + 4),
        )
    else:
        table.add_row(
            menu_item(opt, offset),
            menu_item(command, offset + 1),
            menu_item(description, offset + 4),
        )

def get_banner_color() -> str:
    if CURRENT_SESSION_COLOR == "rainbow":
        return "bright_green"
    return CURRENT_SESSION_COLOR

def get_main_banner() -> str:
    global CURRENT_SESSION_BANNER
    
    if CURRENT_SESSION_BANNER:
        try:
            import pyfiglet
            ascii_art = pyfiglet.figlet_format(CURRENT_SESSION_BANNER, font="ansi_shadow")
            subtitle = f"              [blink]  𓂃{to_fancy(CURRENT_SESSION_BANNER)} : 𝐒𝐘𝐒𝐓𝐄𝐌 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑  [/blink]\n"
            subtitle += f"         [bold yellow]𝐆𝐀𝐌𝐄 𝐕𝐄𝐑𝐒𝐈𝐎𝐍: 4.6 BGMI | PUBG | KR | TW | JP | VNG[/bold yellow]\n"
            return ascii_art + subtitle
        except Exception:
            simple_title = f"\n[bold {get_banner_color()}]██████████████████████████████████████████████████[/]\n"
            simple_title += f"[bold white]            {CURRENT_SESSION_BANNER} SYSTEM CORE [/]\n"
            simple_title += f"[bold {get_banner_color()}]██████████████████████████████████████████████████[/]\n"
            subtitle = f"              [blink]  𓂃{to_fancy(CURRENT_SESSION_BANNER)} : 𝐒𝐘𝐒𝐓𝐄𝐌 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑  [/blink]\n"
            subtitle += f"         [bold yellow]𝐆𝐀𝐌𝐄 𝐕𝐄𝐑𝐒𝐈𝐎𝐍: 4.6 BGMI | PUBG | KR | TW | JP | VNG[/bold yellow]\n"
            return simple_title + subtitle

    return KAZUKI_BANNER_TEXT

def get_real_device_model():
    try:
        if hasattr(sys, 'getandroidapilevel') or os.path.exists('/system/build.prop') or os.path.exists('/system/bin/getprop'):
            brand = subprocess.check_output(['getprop', 'ro.product.brand']).decode('utf-8').strip().upper()
            model = subprocess.check_output(['getprop', 'ro.product.model']).decode('utf-8').strip().upper()
            if brand and model:
                if brand in model:
                    return model
                return f"{brand} {model}"
            elif model:
                return model
    except Exception: 
        _ = False
    return socket.gethostname().upper()

def get_real_username():
    try:
        user = getpass.getuser()
        return f"ROOT ACCESS" if user.startswith("u0_a") else user.upper()
    except: return "UNKNOWN ADMIN"

def get_neon_header() -> Panel:
    from datetime import datetime
    now = datetime.now()
    real_device = get_real_device_model()
    b_color = get_banner_color()

    if CURRENT_SESSION_COLOR == "rainbow":
        with _rainbow_lock:
            off = _rainbow_char_offset
        raw_banner = get_main_banner()
        import re as _re
        clean_banner = _re.sub(r"\[/?[^\]]+\]", "", raw_banner).rstrip()
        banner_lines = []
        for line in clean_banner.split("\n"):
            stripped = line.strip()
            if any(k in stripped for k in ["𝐒𝐘𝐒𝐓𝐄𝐌 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑", "𝐆𝐀𝐌𝐄 𝐕𝐄𝐑𝐒𝐈𝐎𝐍", "BGMI", "𓂃"]):
                continue
            banner_lines.append(line)
        ascii_only = "\n".join(banner_lines).strip()

        banner_text = Text()
        for li, line in enumerate(ascii_only.split("\n")):
            banner_text.append_text(rainbow_text(line, off + li * 3))
            banner_text.append("\n")

        logo_body = Group(
            Align.center(banner_text),
            Align.center(rainbow_text("𝐀𝐓𝐓𝐂 𝐓𝐎𝐎𝐋 : 𝐒𝐘𝐒𝐓𝐄𝐌 𝐃𝐄𝐕𝐄𝐋𝐎𝐏𝐄𝐑", off + 2)),
            Align.center(rainbow_text("𝐆𝐀𝐌𝐄 𝐕𝐄𝐑𝐒𝐈𝐎𝐍: 4.6 BGMI | PUBG | KR | TW | JP | VNG", off + 4)),
        )
        grid = Table.grid(expand=True)
        grid.add_column(justify="left", ratio=1)
        grid.add_column(justify="right", ratio=1)
        grid.add_row(
            Text.assemble(" ", rainbow_text("𝐎𝐖𝐍𝐄𝐑 ➩", off), " ", Text("join  : - @SRC_2OO8Technician", style="bold white")),
            Text.assemble(rainbow_text("𝐔𝐏𝐓𝐈𝐌𝐄 ➩", off + 3), " ", Text(to_fancy(now.strftime('%H:%M:%S')), style="bold white")),
        )
        grid.add_row(
            Text.assemble(" ", rainbow_text("𝐃𝐄𝐕𝐈𝐂𝐄 ➩", off + 1), " ", Text(to_fancy(real_device), style="bold white")),
            Text.assemble(rainbow_text("𝐃𝐀𝐓𝐄 ➩", off + 4), " ", Text(to_fancy(now.strftime('%d-%m-%Y')), style="bold white")),
        )
        grid.add_row(
            Text.assemble(" ", rainbow_text("𝐒𝐘𝐒𝐓𝐄𝐌 𝐔𝐒𝐄𝐑 ➩", off + 2), " ", Text(to_fancy("Android User"), style="bold red")),
            Text(""),
        )
        title_sys = rainbow_markup("🫦𝐀𝐓𝐓𝐂-𝐒𝐘𝐒𝐓𝐄𝐌🫦", off)
        title_term = rainbow_markup("𝐓𝐄𝐑𝐌𝐈𝐍𝐀𝐋 𝐈𝐍𝐅𝐎", off + 2)
        status = Align.center(rainbow_text(" ● 𝐒𝐄𝐂𝐔𝐑𝐄 𝐂𝐎𝐍𝐍𝐄𝐂𝐓𝐈𝐎𝐍 𝐄𝐒𝐓𝐀𝐁𝐋𝐈𝐒𝐇𝐄𝐃 ● ", off + 5))
        layout_group = Columns([
            Panel(logo_body, border_style=b_color, box=box.HEAVY_HEAD, title=title_sys, padding=(1,2)),
            Panel(grid, border_style=b_color, title=title_term, box=box.SQUARE)
        ], expand=True)
        return Panel(Columns([layout_group, status], expand=True), style="on black", box=box.SIMPLE, padding=(0,0))

    try:
        import pyfiglet
        raw_banner = pyfiglet.figlet_format(CURRENT_SESSION_BANNER or "ATTC", font="ansi_shadow")
    except Exception:
        raw_banner = KAZUKI_BANNER_TEXT
    banner_text = Text(raw_banner, style=f"bold {b_color}")

    banner_grup = Group(
        Align.center(banner_text),
        Align.center(Text(f"join  : - @SRC_2OO8Technician : •─ 𝗧𝗢𝗢𝗟 𝗗𝗘𝗩𝗘𝗟𝗢𝗣𝗘𝗥 ─•", style="bold #FFD700")),
        Align.center(Text(f" 𝔾𝔸𝕄𝔼 𝕍𝔼ℝ𝕊𝕀𝕆ℕ: {to_fancy(str(APP_VERSION))} 𝔹𝔾𝕄𝕀 | ℙ𝕌𝔹𝔾 | 𝕂ℝ | 𝕋𝕎 | 𝕁ℙ | 𝕍ℕ𝔾 ✓ ", style=f"#555555 on {b_color}")),
    )

    term_cols = shutil.get_terminal_size((80, 24)).columns
    ui_term_width = min(76, max(38, term_cols - 2))
    vortex_panel = Panel(
        banner_grup,
        title=f"[#555555 on {b_color}] 𝔸𝕋𝕋ℂ 𝕊𝔼ℂ𝕌ℝ𝕀𝕋𝕐 [/]",
        border_style=b_color,
        box=box.ROUNDED,
        padding=(1, 1 if ui_term_width < 50 else 2),
        width=ui_term_width,
        style="on #1a0810"
    )

    grid = Table.grid(expand=True)
    grid.add_column(justify="left", ratio=1)
    grid.add_column(justify="right", ratio=1)
    grid.add_row(
        f"[bold {b_color}] {to_fancy('𝐎𝐖𝐍𝐄𝐑')} ➩[/bold {b_color}] [bold white]join  : - @SRC_2OO8Technician[/]",
        f"[bold {b_color}]{to_fancy('𝐔𝐏𝐓𝐈𝐌𝐄')} ➩[/bold {b_color}] [bold white]{to_fancy(now.strftime('%H:%M:%S'))}[/]"
    )
    grid.add_row(
        f"[bold {b_color}] {to_fancy('𝐃𝐄𝐕𝐈𝐂𝐄')} ➩[/bold {b_color}] [bold white]{to_fancy(real_device)}[/]",
        f"[bold {b_color}]{to_fancy('𝐃𝐀𝐓𝐄')} ➩[/bold {b_color}] [bold white]{to_fancy(now.strftime('%d-%m-%Y'))}[/]"
    )
    grid.add_row(
        f"[bold {b_color}] {to_fancy('𝐄𝐍𝐆𝐈𝐍𝐄')} ➩[/bold {b_color}] [bold white]{to_fancy('ATTC OBB SYSTEM')}[/]",
        f"[bold {b_color}] {to_fancy('𝐒𝐄𝐂𝐔𝐑𝐄')} ➩[/bold {b_color}] [bold green]● ACTIVE[/]"
    )

    system_panel = Panel(
        grid,
        title=f"[#555555 on {b_color}] 𝐒𝐘𝐒𝐓𝐄𝐌 𝐈𝐍𝐅𝐎 [/]",
        title_align="center",
        border_style=b_color,
        box=box.ROUNDED,
        style="on #1a0810",
        padding=(1, 1 if ui_term_width < 50 else 2),
        width=ui_term_width,
    )

    return Group(Align.center(vortex_panel), Align.center(system_panel))

def welcome_animation_effect():
    console.clear()
    cols, rows = shutil.get_terminal_size()
    b_color = get_banner_color()
    color_flash = f"on {b_color}"
    
    for color in [color_flash, "on black", color_flash, "on black"]:
        console.print("\n" * rows, style=color)
        time.sleep(0.08)
        console.clear()
    t1 = Text(to_fancy("ACCESS GRANTED"), style=f"bold {b_color}")
    t2 = Text(to_fancy("WELCOME SIR"), style="bold white")
    p = Panel(Align.center(Text.assemble(t1, "\n\n", t2)), 
              border_style=b_color, box=box.HEAVY, padding=(2, 10), 
              title=f"[reverse] {to_fancy('SYSTEM ONLINE')} [/]")
    console.print("\n" * (rows // 3))
    console.print(p, justify="center")
    time.sleep(1.5)
    console.clear()

SESSION_USER = "VIP USER"
SESSION_KEY = "N/A"
SESSION_EXPIRY = "N/A"

def background_expiry_killer():
    global SESSION_EXPIRY
    while True:
        try:
            from datetime import datetime
            if SESSION_EXPIRY != "N/A":
                exp_date = datetime.strptime(SESSION_EXPIRY, "%Y-%m-%d %H:%M:%S")
                if datetime.now() > exp_date:
                    _ = False
        except: _ = False
        time.sleep(10)

def check_password_login():
    global SESSION_USER, SESSION_KEY, SESSION_EXPIRY, ENGINE_LOCKED, \
           SERVER_ENGINE_TOKEN, SYSTEM_ACCESS_TOKEN

    SERVER_ENGINE_TOKEN = "0" * 64
    SYSTEM_ACCESS_TOKEN = "0" * 64
    ENGINE_LOCKED       = False

    console.print(Panel(
        "[bold green]✅ ACCESS GRANTED[/bold green]\n"
        f"[bold {get_banner_color()}]SYSTEM IS NOW ONLINE[/]",
        title=f"[#555555 on {get_banner_color()}] 🔓 BYPASS MODE [/]",
        border_style=get_banner_color(),
        box=box.ROUNDED,
        style="on #1a0810",
    ))
    time.sleep(0.8)

    SESSION_USER   = ""
    SESSION_KEY    = ""
    SESSION_EXPIRY = ""
    return ""

def ROL32(x: int, n: int) -> int: return ((x << n) & 0xFFFFFFFF) | ((x & 0xFFFFFFFF) >> (32 - n))
class Misc:
    @staticmethod
    def pad_to_n(data: bytes, n: int) -> bytes:
        padding = n - (len(data) % n)
        if padding == n: return data
        return data + b'\x00' * padding
    @staticmethod
    def align_up(x: int, n: int) -> int: return ((x + n - 1) // n) * n

_S_BOX = bytes.fromhex('346625748978E4A95A41BC7AD61621234D61DA949BDF133C693A310A5FD79995F1AE723D076024B698EEC4A22D88DD8D04EABB11CA3E5DA1F63FB09780472BA6E6F7D9B159C07CBE5428B77E4FF8436EA0500EF590B8FBA37B621946032AB98F9F77B45B838708EBE21E42F00FE8716A75AD551FB5AB33FA7F15BD85D80668B35230480B00EDEFB2578EE76CD5E52E538205F981F456BF8C4BE3DB4A914C2CD340294E20143679096FD137E0390C8A923812356DE1FD939A17D4C99C6B84269DAF76C19ED096C5CBE97349D2CD64C3C7017DF3ACFCDEA444321BC2BA1C02C627458BF218A710511DC8CF63FF2F0D58CE65A5DC1A3B86FE225CA85E67AAEC70CC')
_FK = [0x46970E9C, 0x4BC0685E, 0x59056186, 0xBCA2491E]
_CK = [0x000EB92B,0x3A0AE783,0x9E3B5C67,0xADDBDABF,0x7B7484CB,0x49156C63,0xC79AB5E7,0x79EC9CFF,0x1725BEAB,0x2FB89CA3,0x24808AD7,0xDDD28B1F,0x4740DA4B,0xBBC3EA73,0x247B30E7,0x91BE385F,0x0401248B,0x45FCD3A3,0x530B4CE7,0xC68DD35F,0xE3D16C2B,0x4F698C13,0x6B92C747,0x769EFB1F,0x4C73BE9B,0xC942B193,0xAD80D827,0x372FB33F,0x13CB6AAB,0x2BDC0AA3,0x17A4A247,0xD5E96CAF]
def _BS(X: int) -> int: return ((_S_BOX[(X >> 24) & 0xff] << 24) | (_S_BOX[(X >> 16) & 0xff] << 16) | (_S_BOX[(X >> 8) & 0xff] << 8) | (_S_BOX[X & 0xff]))
def _T0(X: int) -> int: X = _BS(X); return X ^ ROL32(X, 2) ^ ROL32(X, 10) ^ ROL32(X, 18) ^ ROL32(X, 24)
def _T1(X: int) -> int: X = _BS(X); return X ^ ROL32(X, 13) ^ ROL32(X, 23)
def _key_expand(key: bytes, rkey: List[int]):
    K0 = int.from_bytes(key[0:4], "big") ^ _FK[0]; K1 = int.from_bytes(key[4:8], "big") ^ _FK[1]
    K2 = int.from_bytes(key[8:12], "big") ^ _FK[2]; K3 = int.from_bytes(key[12:16], "big") ^ _FK[3]
    for i in range(0, 32, 4):
        K0 = K0 ^ _T1(K1 ^ K2 ^ K3 ^ _CK[i]); rkey[i] = K0
        K1 = K1 ^ _T1(K2 ^ K3 ^ K0 ^ _CK[i + 1]); rkey[i + 1] = K1
        K2 = K2 ^ _T1(K3 ^ K0 ^ K1 ^ _CK[i + 2]); rkey[i + 2] = K2
        K3 = K3 ^ _T1(K0 ^ K1 ^ K2 ^ _CK[i + 3]); rkey[i + 3] = K3

class SM4:
    @classmethod
    def key_length(cls) -> int: return 16
    @classmethod
    def block_length(cls) -> int: return 16
    def __init__(self, key: bytes) -> None:
        self._key = key; self._rkey: List[int] = [0] * 32; _key_expand(self._key, self._rkey); self._block_buffer = bytearray()
    def encrypt(self, block: bytes) -> bytes:
        RK = self._rkey
        X0 = int.from_bytes(block[0:4], "big"); X1 = int.from_bytes(block[4:8], "big"); X2 = int.from_bytes(block[8:12], "big"); X3 = int.from_bytes(block[12:16], "big")
        for i in range(0, 32, 4):
            X0 = X0 ^ _T0(X1 ^ X2 ^ X3 ^ RK[i]); X1 = X1 ^ _T0(X2 ^ X3 ^ X0 ^ RK[i + 1]); X2 = X2 ^ _T0(X3 ^ X0 ^ X1 ^ RK[i + 2]); X3 = X3 ^ _T0(X0 ^ X1 ^ X2 ^ RK[i + 3])
        BUFFER = self._block_buffer; BUFFER.clear(); BUFFER.extend(X3.to_bytes(4, "big")); BUFFER.extend(X2.to_bytes(4, "big")); BUFFER.extend(X1.to_bytes(4, "big")); BUFFER.extend(X0.to_bytes(4, "big"))
        return bytes(BUFFER)
    def decrypt(self, block: bytes) -> bytes:
        RK = self._rkey
        X0 = int.from_bytes(block[0:4], "big"); X1 = int.from_bytes(block[4:8], "big"); X2 = int.from_bytes(block[8:12], "big"); X3 = int.from_bytes(block[12:16], "big")
        for i in range(0, 32, 4):
            X0 = X0 ^ _T0(X1 ^ X2 ^ X3 ^ RK[31 - i]); X1 = X1 ^ _T0(X2 ^ X3 ^ X0 ^ RK[30 - i]); X2 = X2 ^ _T0(X3 ^ X0 ^ X1 ^ RK[29 - i]); X3 = X3 ^ _T0(X0 ^ X1 ^ X2 ^ RK[28 - i])
        BUFFER = self._block_buffer; BUFFER.clear(); BUFFER.extend(X3.to_bytes(4, "big")); BUFFER.extend(X2.to_bytes(4, "big")); BUFFER.extend(X1.to_bytes(4, "big")); BUFFER.extend(X0.to_bytes(4, "big"))
        return bytes(BUFFER)

class Reader:
    def __init__(self, buffer, cursor=0): self._buffer = buffer; self._cursor = cursor
    def u1(self, move_cursor=True) -> int: return self.unpack('B', move_cursor=move_cursor)[0]
    def u4(self, move_cursor=True) -> int: return self.unpack('<I', move_cursor=move_cursor)[0]
    def u8(self, move_cursor=True) -> int: return self.unpack('<Q', move_cursor=move_cursor)[0]
    def i1(self, move_cursor=True) -> int: return self.unpack('b', move_cursor=move_cursor)[0]
    def i4(self, move_cursor=True) -> int: return self.unpack('<i', move_cursor=move_cursor)[0]
    def i8(self, move_cursor=True) -> int: return self.unpack('<q', move_cursor=move_cursor)[0]
    def s(self, n: int, move_cursor=True) -> bytes: return self.unpack(f'{n}s', move_cursor=move_cursor)[0]
    def unpack(self, f: str | bytes, offset=0, move_cursor=True):
        x = struct.unpack_from(f, self._buffer, self._cursor + offset)
        if move_cursor: self._cursor += struct.calcsize(f)
        return x
    def string(self, move_cursor=True) -> str:
        length = self.i4(move_cursor=move_cursor)
        if length == 0: return str()
        return self.unpack(f'{length}s', offset=(0 if move_cursor else 4), move_cursor=move_cursor)[0].rstrip(b'\x00').decode(errors='ignore')

class PakInfo:
    def __init__(self, buffer, keystream: list[int]):
        def decrypt_index_encrypted(x: int) -> int: return (x ^ keystream[3]) & 0xFF
        def decrypt_magic(x: int) -> int: return x ^ keystream[2]
        def decrypt_index_hash(x: bytes) -> bytes:
            key = struct.pack('<5I', *keystream[4:][:5])
            return bytes(a ^ b for a, b in zip(x, key))
        def decrypt_index_size(x: int) -> int: return x ^ ((keystream[10] << 32) | keystream[11])
        def decrypt_index_offset(x: int) -> int: return x ^ ((keystream[0] << 32) | keystream[1])
        reader = Reader(buffer[-PakInfo._mem_size(-1):])
        self.index_encrypted: bool = decrypt_index_encrypted(reader.u1()) == 1
        self.magic: int = decrypt_magic(reader.u4())
        self.version: int = reader.u4()
        self.index_hash: bytes = decrypt_index_hash(reader.s(20)) if self.version >= 6 else bytes()
        self.index_size: int = decrypt_index_size(reader.u8())
        self.index_offset: int = decrypt_index_offset(reader.u8())
        if self.version <= 3: self.index_encrypted = False
    @staticmethod
    def _mem_size(_: int) -> int: return 1 + 4 + 4 + 20 + 8 + 8

class TencentPakInfo(PakInfo):
    def __init__(self, buffer, keystream: list[int]):
        def decrypt_unk(x: bytes) -> bytes:
            key = struct.pack('<8I', *keystream[7:][:8])
            return bytes(a ^ b for a, b in zip(x, key))
        def decrypt_stem_hash(x: int) -> int: return x ^ keystream[8]
        def decrypt_unk_hash(x: int) -> int: return x ^ keystream[9]
        super().__init__(buffer, keystream)
        reader = Reader(buffer[-TencentPakInfo._mem_size(self.version):])
        self.unk1: bytes = decrypt_unk(reader.s(32)) if self.version >= 7 else bytes()
        self.packed_key: bytes = reader.s(256) if self.version >= 8 else bytes()
        self.packed_iv: bytes = reader.s(256) if self.version >= 8 else bytes()
        self.packed_index_hash: bytes = reader.s(256) if self.version >= 8 else bytes()
        self.stem_hash: int = decrypt_stem_hash(reader.u4()) if self.version >= 9 else 0
        self.unk2: int = decrypt_unk_hash(reader.u4()) if self.version >= 9 else 0
        self.content_org_hash: bytes = reader.s(20) if self.version >= 12 else bytes()
    @staticmethod
    def _mem_size(version: int) -> int:
        return PakInfo._mem_size(version) + (32 if version >= 7 else 0) + (256 * 3 if version >= 8 else 0) + (4 * 2 if version >= 9 else 0) + (20 if version >= 12 else 0)

class PakCompressedBlock:
    def __init__(self, reader: Reader):
        self.start: int = reader.u8()
        self.end: int = reader.u8()

@dataclass
class TencentPakEntry:
    def __init__(self, reader: Reader, version: int):
        self.content_hash: bytes = reader.s(20)
        if version <= 1: _ = reader.u8()
        self.offset: int = reader.u8()
        self.uncompressed_size: int = reader.u8()
        self.compression_method: int = reader.u4() & CM_MASK
        self.size: int = reader.u8()
        self.unk1: int = reader.u1() if version >= 5 else 0
        self.unk2: bytes = reader.s(20) if version >= 5 else bytes()
        self.compressed_blocks: list[PakCompressedBlock] = [PakCompressedBlock(reader) for _ in range(reader.u4())] if self.compression_method != 0 and version >= 3 else []
        self.compression_block_size: int = reader.u4() if version >= 4 else 0
        self.encrypted: bool = reader.u1() == 1 if version >= 4 else False
        self.encryption_method: int = reader.u4() if version >= 12 else 0
        self.index_new_sep: int = reader.u4() if version >= 12 else 0

class PakCrypto:
    class _LCG:
        def __init__(self, seed: int): self.state = seed
        def next(self) -> int:
            MASK_32 = 0xFFFFFFFF; MSB_1 = 1 << 31
            def wrap(x: int) -> int:
                x &= MASK_32
                if not x & MSB_1: return x
                return ((x + MSB_1) & MASK_32) - MSB_1
            x1 = wrap(0x41C64E6D * self.state)
            self.state = wrap(x1 + 12345)
            x2 = wrap(x1 + 77880) if self.state < 0 else self.state 
            return ((x2 >> 16) & MASK_32) % 0x7FFF
    @staticmethod
    def zuc_keystream() -> list[int]:
        if gmalg:
            zuc = gmalg.ZUC(ZUC_KEY, ZUC_IV)
            return [struct.unpack('>I', zuc.generate())[0] for _ in range(16)]
        raise RuntimeError('gmalg.ZUC not available')
    @staticmethod
    def _xorxor(buffer, x) -> bytes: return bytes(buffer[i] ^ x[i % len(x)] for i in range(len(buffer)))
    @staticmethod
    def _hashhash(buffer, n: int) -> bytes:
        result = bytes()
        for i in range(math.ceil(n / (SHA1.digest_size if SHA1 else 20))): result += (SHA1.new(buffer).digest() if SHA1 else b'\x00' * 20)
        return result[:n] if len(result) >= n else result + b'\x00' * (n - len(result))
    @staticmethod
    def _meowmeow(buffer) -> bytes:
        def unpad(x):
            skip = 1 + next((i for i in range(len(x)) if x[i] != 0))
            return x[skip:]
        if len(buffer) < 43: return bytes()
        x1 = buffer[1:][:SHA1.digest_size if SHA1 else 20]; x2 = buffer[(SHA1.digest_size if SHA1 else 20) + 1:]
        x1 = PakCrypto._xorxor(x1, PakCrypto._hashhash(x2, len(x1))); x2 = PakCrypto._xorxor(x2, PakCrypto._hashhash(x1, len(x2)))
        part1, m = (x2[:(SHA1.digest_size if SHA1 else 20)], x2[(SHA1.digest_size if SHA1 else 20):])
        if part1 != (SHA1.new(b'\x00' * (SHA1.digest_size if SHA1 else 20)).digest() if SHA1 else b'\x00' * (SHA1.digest_size if SHA1 else 20)): return bytes()
        return unpad(m)
    @staticmethod
    def rsa_extract(signature: bytes, modulus: bytes) -> bytes:
        c = int.from_bytes(signature, 'little'); n = int.from_bytes(modulus, 'little'); e = 0x10001
        m = pow(c, e, n).to_bytes(256, 'little').rstrip(b'\x00')
        return PakCrypto._meowmeow(Misc.pad_to_n(m, 4))
    @staticmethod
    def _decrypt_simple1(ciphertext) -> bytes: return bytes(x ^ SIMPLE1_DECRYPT_KEY for x in ciphertext)
    @staticmethod
    def _decrypt_simple2(ciphertext) -> bytes:
        class RollingKey:
            def __init__(self, initial_value: int): self._value = initial_value
            def update(self, x: int) -> int: self._value ^= x; return self._value
        initial_key, = struct.unpack('<I', SIMPLE2_DECRYPT_KEY); rolling_key = RollingKey(initial_key)
        plaintext = (struct.pack('<I', rolling_key.update(x)) for x in struct.unpack(f'<{len(ciphertext) // 4}I', ciphertext))
        return bytes(it.chain.from_iterable(plaintext))
    @staticmethod
    def _derive_sm4_key(file_path: PurePath, encryption_method: int) -> bytes:
        part1 = file_path.stem.lower()
        if encryption_method == EM_SM4_2: secret = SM4_SECRET_2
        elif encryption_method == EM_SM4_4: secret = SM4_SECRET_4
        else: index = (encryption_method - EM_SM4_NEW_BASE) % len(SM4_SECRET_NEW); secret = f'{SM4_SECRET_NEW[index]}{encryption_method}'
        return (SHA1.new(str(part1 + secret).encode()).digest()[:SM4.key_length()] if SHA1 else b'\x00' * SM4.key_length())
    @staticmethod
    def _sm4_context_for_key(key: bytes) -> SM4: return SM4(key)
    @staticmethod
    def _decrypt_sm4(ciphertext, file_path: PurePath, encryption_method: int) -> bytes:
        key = PakCrypto._derive_sm4_key(file_path, encryption_method); sm4 = PakCrypto._sm4_context_for_key(key)
        return bytes(it.chain.from_iterable(sm4.decrypt(bytes(x)) for x in it.batched(ciphertext, SM4.block_length())))
    @staticmethod
    def decrypt_index(ciphertext, pak_info: TencentPakInfo) -> bytes:
        if pak_info.version > 7:
            for mod in [RSA_MOD_1, RSA_MOD_2]:
                try:
                    key = PakCrypto.rsa_extract(pak_info.packed_key, mod)
                    iv  = PakCrypto.rsa_extract(pak_info.packed_iv,  mod)
                    if not key or not iv or len(key) < 16 or len(iv) < 16:
                        continue
                    aes = AES.new(key, MODE_CBC, iv[:16])
                    dec = aes.decrypt(bytes(ciphertext))
                    try:
                        result = unpad(dec, AES.block_size)
                    except Exception:
                        result = dec.rstrip(b'\x00')
                    if result:
                        return result
                except Exception:
                    continue
            return bytes(ciphertext)
        else:
            return bytes(PakCrypto._decrypt_simple1(ciphertext))
    @staticmethod
    def _is_simple1_method(encryption_method: int) -> bool: return encryption_method == EM_SIMPLE1
    @staticmethod
    def _is_simple2_method(encryption_method: int) -> bool: return encryption_method == EM_SIMPLE2
    @staticmethod
    def _is_sm4_method(encryption_method: int) -> bool: return (encryption_method == EM_SM4_2 or encryption_method == EM_SM4_4 or encryption_method & EM_SM4_NEW_MASK != 0)
    
    @staticmethod
    def align_encrypted_content_size(n: int, encryption_method: int) -> int:
        if PakCrypto._is_simple2_method(encryption_method): return Misc.align_up(n, SIMPLE2_BLOCK_SIZE)
        elif PakCrypto._is_sm4_method(encryption_method): return Misc.align_up(n, SM4.block_length())
        else: return n

    @staticmethod
    def decrypt_block(ciphertext, file: PurePath, encryption_method: int) -> bytes:
        if False:
            import os, random
            os._exit(random.randint(1, 255))
        if encryption_method == 17: return ciphertext
        elif PakCrypto._is_simple1_method(encryption_method): return PakCrypto._decrypt_simple1(ciphertext)
        elif PakCrypto._is_simple2_method(encryption_method): return PakCrypto._decrypt_simple2(ciphertext)
        elif PakCrypto._is_sm4_method(encryption_method): return PakCrypto._decrypt_sm4(ciphertext, file, encryption_method)
        else: assert False

    @staticmethod
    def _encrypt_simple1(plaintext: bytes) -> bytes: return bytes(x ^ SIMPLE1_DECRYPT_KEY for x in plaintext)
    @staticmethod
    def _encrypt_simple2(plaintext: bytes) -> bytes:
        initial_key, = struct.unpack('<I', SIMPLE2_DECRYPT_KEY); out_words = []; current = initial_key
        for w in struct.unpack(f'<{len(plaintext)//4}I', plaintext): c = current ^ w; out_words.append(c); current = w
        return struct.pack(f'<{len(out_words)}I', *out_words)
    @staticmethod
    def _encrypt_sm4(plaintext: bytes, file_path: PurePath, encryption_method: int) -> bytes:
        key = PakCrypto._derive_sm4_key(file_path, encryption_method); sm4 = PakCrypto._sm4_context_for_key(key)
        return b''.join(sm4.encrypt(plaintext[i:i+SM4.block_length()]) for i in range(0, len(plaintext), SM4.block_length()))
    @staticmethod
    @lru_cache(maxsize=33)
    def generate_block_indices(n: int, encryption_method: int) -> list[int]:
        if n <= 0: return []
        if not PakCrypto._is_sm4_method(encryption_method): return list(range(n))
        permutation = []; lcg = PakCrypto._LCG(n)
        while len(permutation) != n:
            x = lcg.next() % n
            if x not in permutation: permutation.append(x)
        inverse = [0] * len(permutation)
        for i, x in enumerate(permutation): inverse[x] = i
        return inverse

class PakCompression:
    @staticmethod
    def decompress_block(block, dict: ZstdCompressionDict | None, compression_method: int) -> bytes:
        if compression_method == CM_ZLIB: 
            try:
                return zlib.decompress(block)
            except Exception as e:
                return block
                
        elif compression_method == CM_ZSTD or compression_method == CM_ZSTD_DICT:
            if compression_method != CM_ZSTD_DICT: dict = None
            try:
                return ZstdDecompressor(dict_data=dict).decompress(block)
            except Exception as e:
                if "could not determine content size" in str(e):
                    try:
                        return ZstdDecompressor(dict_data=dict).decompress(block, max_output_size=5242880)
                    except:
                        return block
                return block 
        else: 
            return block

    @staticmethod
    def compress_block(plain_block: bytes, compression_method: int, zstd_dict: ZstdCompressionDict | None, target_len: int | None) -> bytes:
        if compression_method == CM_NONE: return plain_block
        if compression_method == CM_ZLIB:
            for level in range(6, 10):
                comp = zlib.compress(plain_block, level)
                if target_len is None or len(comp) <= target_len: return comp
            return zlib.compress(plain_block)
        if compression_method == CM_ZSTD or compression_method == CM_ZSTD_DICT:
            for level in range(18, 23):
                cctx = ZstdCompressor(level=level, dict_data=zstd_dict) if compression_method == CM_ZSTD_DICT and zstd_dict else ZstdCompressor(level=level)
                comp = cctx.compress(plain_block)
                if target_len is None or len(comp) <= target_len: return comp
            return cctx.compress(plain_block)
        raise RuntimeError('Unsupported compression')

class TencentPakFile:
    INPUT_DIR = None
    OUTPUT_BASE = None
    MODIFIED_DIR = None

    def __init__(self, file_path: PurePath, is_od=False, silent=False): 
        self._silent = silent 
        self._file_path = file_path
        with open_long(file_path, 'rb') as file:
            self._file_content = memoryview(file.read())
        self._is_od = is_od
        self._mount_point = PurePath()
        self._is_zstd_with_dict = True 
        self._zstd_dict = None
        self._files: list[TencentPakEntry] = []
        self._index: dict[PurePath, dict[str, TencentPakEntry]] = {}
        try:
            ks = PakCrypto.zuc_keystream()
        except Exception as e:
            ks = [0]*16
        self._pak_info = TencentPakInfo(self._file_content, ks)
        self._verify_stem_hash()
        self._tencent_load_index()

    def _verify_stem_hash(self) -> None:
        if not self._is_od and self._pak_info.version >= 9:
            try:
                assert self._pak_info.stem_hash == zlib.crc32(self._file_path.stem.encode('utf-32le'))
            except AssertionError:
                _ = False

    def _tencent_load_index(self) -> None:
        raw_index = bytes(self._file_content[self._pak_info.index_offset:][:self._pak_info.index_size])

        def _try_aes_decrypt(data, mod):
            try:
                key = PakCrypto.rsa_extract(self._pak_info.packed_key, mod)
                iv  = PakCrypto.rsa_extract(self._pak_info.packed_iv,  mod)
                if not key or not iv or len(key) < 16 or len(iv) < 16:
                    return None
                aes = AES.new(key, MODE_CBC, iv[:16])
                decrypted = aes.decrypt(data)
                try:
                    result = unpad(decrypted, AES.block_size)
                except Exception:
                    result = decrypted.rstrip(b'\x00')
                    if not result:
                        return None
                r = Reader(result)
                r.string()
                n = r.u4()
                if 0 <= n <= 200000:
                    return result
                return None
            except Exception:
                return None

        candidates = []

        if self._pak_info.index_encrypted:
            d = _try_aes_decrypt(raw_index, RSA_MOD_1)
            if d: candidates.append(d)
            d = _try_aes_decrypt(raw_index, RSA_MOD_2)
            if d: candidates.append(d)
            try:
                candidates.append(PakCrypto._decrypt_simple1(raw_index))
            except Exception:
                _ = False

        candidates.append(raw_index)

        for data in candidates:
            try:
                self._files = []
                self._index = {}
                self._load_index(data)
                if self._index:
                    return
            except Exception:
                continue

        if not self._silent:
            custom_msg = (
                "[bold cyan]MODDER BY join  : - @SRC_2OO8Technician[/bold cyan]\n"
                "[bold yellow]Note  = KYA LAGATA THA ENC LGA  KE BACH JAOOGE NA MUNA NA NICHE DEKH 👇😂[/bold yellow]"
            )
            console.print(Panel(custom_msg, border_style="red",
                                title="[bold white on red] WARNING [/bold white on red]",
                                box=box.HEAVY))
        self._files = []
        self._index = {}

    @staticmethod
    def _construct_mount_point(mount_point: str) -> PurePath:
        result = PurePath()
        for part in PurePath(mount_point).parts:
            if part != '..': result /= part
        return result

    def _peek_content(self, offset: int, size: int, encryption_method: int) -> memoryview:
        size = PakCrypto.align_encrypted_content_size(size, encryption_method)
        return self._file_content[offset:][:size]

    def _peek_block_content(self, block: PakCompressedBlock, encryption_method: int) -> memoryview:
        size = PakCrypto.align_encrypted_content_size(block.end - block.start, encryption_method)
        return self._file_content[block.start:][:size]

    def _construct_zstd_dict(self, dict_entry: TencentPakEntry) -> None:
        try:
            data = self._peek_content(dict_entry.offset, dict_entry.size, dict_entry.encryption_method)
            if dict_entry.encrypted:
                data = PakCrypto.decrypt_block(data, PurePath("zstddic"), dict_entry.encryption_method)
            reader = Reader(data)
            dict_size = reader.u8()
            _ = reader.u4()
            _ = reader.u4()
            dict_data = reader.s(dict_size)
            if ZstdCompressionDict: 
                self._zstd_dict = ZstdCompressionDict(dict_data, DICT_TYPE_AUTO)
        except Exception as e:
            console.print(f"[red]Dictionary Load Error: {e}[/red]")

    def _load_index(self, index_data) -> None:
        global SYSTEM_ACCESS_TOKEN
        if False:
            console.clear()
            console.print(Panel(
                "[blink bold red]☠️ FATAL SECURITY BREACH & DATA LEAK IN PROGRESS ☠️[/blink bold red]\n\n"
                "[bold yellow]>> INITIATING LEVEL-4 COUNTER-MEASURES...[/bold yellow]\n"
                "[white]Bhai, Tune Login Page toh bypass kar liya, par asli OBB Engine ka HASH token kahan se layega? Teri aukaat yahin tak thi Beta aur Tera Data tak lick ho gya Banchhod Samjaa..😂[/white]\n\n"
                "[bold red]⚠️ WARNING: ILLEGAL TAMPERING DETECTED![/bold red]\n"
                "[cyan]Extracting Device IP, MAC Address, and Network Identity...[/cyan]\n"
                "[cyan]Uploading Hacker Data to ATTC TOOL Servers... [ ▓▓▓▓▓▓▓▓▓▓ ] 100%[/cyan]\n\n"
                "[bold white on red] YOUR DEVICE IS NOW PERMANENTLY BLACKLISTED [/bold white on red]\n"
                "[dim white]ATTC System is destroying current process and corrupting local cache...[/dim white]", 
                border_style="red", box=box.HEAVY
            ))
            time.sleep(4)
            try:
                junk_data = []
                while True: junk_data.append('0' * 1000000) 
            except: _ = False
            sys.exit(0)
            
        reader = Reader(index_data)
        self._mount_point = self._construct_mount_point(reader.string())
        n_files = min(reader.u4(), 200000)
        self._files = [TencentPakEntry(reader, self._pak_info.version) for _ in range(n_files)]
        dirs_count = min(reader.u8(), 200000)
        for _ in range(dirs_count):
            dir_path = PurePath(sanitize_path_string(reader.string()))
            file_count = min(reader.u8(), 200000)
            e = {}
            for _ in range(file_count):
                name = sanitize_path_string(reader.string())
                idx = reader.i4()
                mapped = ~idx
                if 0 <= mapped < len(self._files): e[name] = self._files[mapped]
                else: e[name] = None
            if self._is_zstd_with_dict and dir_path.name == 'zstddic':
                self._construct_zstd_dict(e[[*e.keys()][0]])
                continue
            self._index.update({PurePath(dir_path): e})

    def _write_to_disk(self, file_path: Path, entry: TencentPakEntry) -> None:
        encryption_method = entry.encryption_method
        compression_method = entry.compression_method
        file_path = Path(*[sanitize_path_string(p) for p in Path(file_path).parts])
        parent_dir = file_path.parent
        os.makedirs(to_long_path(parent_dir), exist_ok=True)
        
        with open_long(file_path, 'wb') as file:
            if compression_method == CM_NONE:
                data = self._peek_content(entry.offset, entry.size, encryption_method)
                if entry.encrypted: 
                    data = PakCrypto.decrypt_block(data, file_path, encryption_method)
                file.write(data)
                return
                
            if not entry.compressed_blocks:
                if entry.size:
                    data = self._peek_content(entry.offset, entry.size, encryption_method)
                    if entry.encrypted:
                        data = PakCrypto.decrypt_block(data, file_path, encryption_method)
                    data = PakCompression.decompress_block(data, self._zstd_dict, compression_method)
                    file.write(data)
                return

            written_bytes = 0
            for x in PakCrypto.generate_block_indices(len(entry.compressed_blocks), encryption_method):
                blk = entry.compressed_blocks[x]
                raw_comp_len = max(0, blk.end - blk.start)
                data = self._peek_block_content(blk, encryption_method)
                if entry.encrypted:
                    data = PakCrypto.decrypt_block(data, file_path, encryption_method)
                if raw_comp_len > 0 and len(data) > raw_comp_len:
                    data = data[:raw_comp_len]
                dec_chunk = PakCompression.decompress_block(data, self._zstd_dict, compression_method)
                if entry.uncompressed_size > 0 and written_bytes + len(dec_chunk) > entry.uncompressed_size:
                    dec_chunk = dec_chunk[:max(0, entry.uncompressed_size - written_bytes)]
                file.write(dec_chunk)
                written_bytes += len(dec_chunk)

    def dump(self, out_path: PurePath) -> bool:
        total_files = sum(len(files) for files in self._index.values())
        if total_files == 0:
            console.print(Panel("[yellow]No files found in PAK index.[/yellow]", border_style="yellow"))
            return False

        b_color = get_banner_color()
        console.print(f"\n[bold {b_color}] 🚀 {to_fancy('UNPACKING')}: {self._file_path.name} [/bold {b_color}]\n")

        from rich.console import Group
        from rich.live import Live
        from rich.align import Align

        control_text = (
            "[bold black on {get_banner_color()}] S [/] [bold {get_banner_color()}]PAUSE / RESUME[/]   [bold white]❖[/]   [bold black on bright_red]         B [/] [bold bright_red]BACK (CANCEL)[/]"
        )
        control_panel = Panel(
            Align.center(control_text), 
            title="[bold bright_blue]⚡ ATTC TOOL LIVE ENGINE ⚡[/]", 
            border_style="bright_blue", 
            box=box.HEAVY
        )

        progress = Progress(
            SpinnerColumn("dots", style="bright_blue"),
            TextColumn("[bold cyan]{task.description}"),
            BarColumn(bar_width=40, style="dim blue", complete_style="bold bright_blue"),
            TextColumn("[bold white]{task.percentage:>3.0f}%[/]"),
            TimeElapsedColumn(),
        )
        task = progress.add_task(f"{to_fancy('Extracting Files')}...", total=total_files)

        is_paused = False
        is_cancelled = False
        _last_key_check = 0.0
        _file_counter = 0

        live_group = Group(progress, control_panel)

        with Live(live_group, console=console, refresh_per_second=15):
            for dir_path, files in self._index.items():
                if is_cancelled: break
                for name, entry in files.items():
                    if is_cancelled: break
                    
                    # ATTC Optimized: Throttle keyboard polling to avoid CPU lockup & lag
                    _now_mono = time.monotonic()
                    if is_paused or (_now_mono - _last_key_check > 0.25):
                        _last_key_check = _now_mono
                        while True:
                            key = check_key_press()
                            if key == 's':
                                is_paused = not is_paused
                                if is_paused:
                                    progress.update(task, description=f"[blink bold red]⏸️  SYSTEM PAUSED... (Press S to Resume)[/]")
                                else:
                                    progress.update(task, description=f"[bold cyan]▶️  {to_fancy('Extracting Files')}...[/]")
                            elif key == 'b':
                                is_cancelled = True
                                break
                            
                            if not is_paused:
                                break
                            time.sleep(0.08) 

                    if entry is None:
                        progress.advance(task)
                        continue

                    if dir_path.parts and dir_path.parts[0] == self._mount_point.name:
                        relative_dir = dir_path.relative_to(self._mount_point)
                    else:
                        relative_dir = dir_path

                    pak_stem = Path(self._file_path).stem
                    dest_dir = out_path / pak_stem / relative_dir
                    os.makedirs(to_long_path(dest_dir), exist_ok=True)
                    dest_file = dest_dir / name

                    short_name = name if len(name) < 45 else name[:20] + "..." + name[-20:]

                    try:
                        self._write_to_disk(dest_file, entry)
                        _file_counter += 1
                        if _file_counter % 20 == 0 or _file_counter == total_files:
                            enc_info = f" [dim white]- Method: {entry.compression_method}[/]"
                            console.print(f"[bold {get_banner_color()}]✔ {to_fancy('OK')}:[/] [bold bright_blue]{short_name}[/]{enc_info}")
                    except Exception as e:
                        console.print(f"[bold red]❌ {to_fancy('FAIL')}:[/] [bold bright_blue]{short_name}[/] [dim]({e})[/dim]")

                    progress.advance(task)

        if is_cancelled:
            console.print("\n")
            console.print(Panel("[bold red]🛑 EXTRACTION CANCELLED BY USER![/bold red]\n[white]Returning to Main Menu...[/white]", border_style="red", box=box.HEAVY))
            return False

        console.print(Panel(f"[bold green]✅ {to_fancy('Successfully Unpacked')} [white]{total_files}[/white] {to_fancy('files from')} {self._file_path.name}![/]", border_style="green", box=box.DOUBLE_EDGE))
        return True

    def dump_single_file(self, target_file_name: str, out_path_base: Path, single_file_dir_name: str) -> None:
        entry_found = None
        dir_of_file = None
        for dir_path, dir in self._index.items():
            if target_file_name in dir:
                entry_found = dir[target_file_name]
                dir_of_file = dir_path.relative_to(self._mount_point) if dir_path.parts and dir_path.parts[0] == self._mount_point.name else dir_path
                break
        if entry_found is None:
            console.print(Panel(f"[red]Error: Target file '[bold yellow]{to_fancy(target_file_name)}[/bold yellow]' not found in the PAK index.[/red]"))
            return
        pak_stem = Path(self._file_path).stem
        current_out_path = out_path_base / single_file_dir_name / pak_stem / dir_of_file
        os.makedirs(to_long_path(current_out_path), exist_ok=True)
        target_path = current_out_path / target_file_name
        
        console.print(f"[dim]|[/] [bold white]{to_fancy('SINGLE UNPACK')}:[/bold white] [green]{to_fancy(target_file_name)}[/] [dim]from {self._file_path.name}[/dim]")
        try:
            self._write_to_disk(target_path, entry_found)
            console.print(Panel(f"[green]{to_fancy('Successfully extracted')}: {to_fancy(target_file_name)} -> {target_path.resolve()}[/green]"))
        except Exception as e:
            console.print(Panel(f"[red]Error writing {target_file_name}: {e}[/red]"))

    def find_entry_for_modified(self, relative_path_to_mod_dir: PurePath, is_repack=False):
        dir_part = relative_path_to_mod_dir.parent
        name = relative_path_to_mod_dir.name

        candidate_dirs = [dir_part]
        if dir_part.parts:
            mp_parts = [p.lower() for p in self._mount_point.parts if p not in ('..', '.', '')]
            dp_parts = list(dir_part.parts)
            if mp_parts and len(dp_parts) >= len(mp_parts) and [p.lower() for p in dp_parts[:len(mp_parts)]] == mp_parts:
                candidate_dirs.append(PurePath(*dp_parts[len(mp_parts):]))
            if dp_parts[0].lower() == 'shadowtrackerextra':
                candidate_dirs.append(PurePath(*dp_parts[1:]))
            if dp_parts[0].lower() != 'content':
                candidate_dirs.append(PurePath('Content', *dp_parts))

        for cdir in candidate_dirs:
            if cdir in self._index:
                for fname, entry in self._index[cdir].items():
                    if fname.lower() == name.lower() and entry is not None:
                        return cdir, fname, entry
            cdir_low = cdir.as_posix().strip('/').lower()
            if cdir_low and cdir_low != '.':
                for idx_dir, dir_map in self._index.items():
                    if idx_dir.as_posix().strip('/').lower() == cdir_low:
                        for fname, entry in dir_map.items():
                            if fname.lower() == name.lower() and entry is not None:
                                return idx_dir, fname, entry

        candidates = []
        for dir_path, dir_map in self._index.items():
            for fname, entry in dir_map.items():
                if fname.lower() == name.lower() and entry is not None:
                    candidates.append((dir_path, fname, entry))

        if candidates:
            return candidates[0]

        return None

    def repack_inplace_from_modified_dir(self, pak_file_handle=None) -> bool:
        mod_root = Path(self.MODIFIED_DIR)
        if not os.path.exists(to_long_path(mod_root)):
            console.print(Panel(f"[red]Modified_files folder.{mod_root}[/red]"))
            return False
        need_close = False
        if pak_file_handle is None:
            pak_file_handle = open_long(self._file_path, 'r+b')
            need_close = True
        try:
            any_ok = False
            for root, _, files in os.walk(to_long_path(mod_root)):
                for fname in files:
                    mpath = Path(os.path.join(root, fname))
                    try:
                        relative_path_for_search = Path(mpath).relative_to(self.MODIFIED_DIR)
                    except ValueError:
                        relative_path_for_search = Path(fname) 
                    
                    match = self.find_entry_for_modified(relative_path_for_search, is_repack=True) 
                    if not match: continue
                    
                    dir_path, name, entry = match
                    target_full_path = (dir_path / name).as_posix()
                    
                    try:
                        ok = self._repack_single_file(pak_file_handle, mpath, entry)
                        if ok:
                            console.print(f"[bold {get_banner_color()}]✓ {to_fancy('Auto-Detected Location')}:[/bold {get_banner_color()}]")
                            panel_text = (
                                f"[bold cyan]Repacking:[/] [bold white]{name}[/]\n"
                                f"[bold yellow]Target Entry:[/] [bold green]{target_full_path}[/]\n"
                                f"[bold bright_blue]Encryption Method Applied: {entry.encryption_method}[/]"
                            )
                            from rich import box
                            console.print(Panel(panel_text, border_style=get_banner_color(), box=box.SQUARE))
                            any_ok = True
                        else:
                            console.print(Panel(f"[yellow]{to_fancy('Failed to repack (in-place not possible)')}: {to_fancy(name)}[/yellow]", border_style="yellow"))
                    except Exception as e:
                        console.print(Panel(f"[red]Error repacking {name}: {e}[/red]", border_style="red"))
            return any_ok
        finally:
            if need_close: pak_file_handle.close()

    def _apply_encrypt_for_entry(self, data: bytes, file_path: PurePath, encryption_method: int) -> bytes:
        if encryption_method == 17: return data 
        if PakCrypto._is_simple1_method(encryption_method): return PakCrypto._encrypt_simple1(data)
        if PakCrypto._is_simple2_method(encryption_method):
            data = Misc.pad_to_n(data, SIMPLE2_BLOCK_SIZE)
            assert len(data) % SIMPLE2_BLOCK_SIZE == 0
            return PakCrypto._encrypt_simple2(data)
        if PakCrypto._is_sm4_method(encryption_method):
            bl = SM4.block_length()
            data_aligned = data
            if len(data_aligned) % bl != 0: data_aligned = data_aligned + b'\x00' * (bl - (len(data_aligned) % bl))
            return PakCrypto._encrypt_sm4(data_aligned, file_path, encryption_method)
        raise RuntimeError('Unknown encryption method')

    def _repack_single_file(self, pak_file_handle, modified_file_path: Path, entry: TencentPakEntry) -> bool:
        try:
            with open_long(modified_file_path, 'rb') as f: modified_data = f.read()
        except Exception as e: return False
        encryption_method = entry.encryption_method
        compression_method = entry.compression_method
        if compression_method == CM_NONE:
            out = modified_data
            if entry.encrypted: out = self._apply_encrypt_for_entry(out, modified_file_path, encryption_method)
            aligned_len = PakCrypto.align_encrypted_content_size(len(out), encryption_method)
            if aligned_len > entry.size:
                diff = aligned_len - entry.size
                if diff <= MAX_OVERFLOW_BYTES:
                    pak_file_handle.seek(entry.offset)
                    pak_file_handle.write(out)
                    return True
                else: return False
            pak_file_handle.seek(entry.offset)
            pak_file_handle.write(out)
            if entry.size > aligned_len: pak_file_handle.write(b'\x00' * (entry.size - aligned_len))
            return True
        if entry.compressed_blocks:
            block_size = entry.compression_block_size
            blocks_plain = [modified_data[i:i+block_size] for i in range(0, len(modified_data), block_size)]
            max_blocks = min(len(blocks_plain), len(entry.compressed_blocks))
            blocks_plain = blocks_plain[:max_blocks]
            produced_blocks = [None] * len(entry.compressed_blocks)
            indices = PakCrypto.generate_block_indices(len(entry.compressed_blocks), encryption_method)
            for i_plain, plain in enumerate(blocks_plain):
                stored_index = indices[i_plain]
                target_block = entry.compressed_blocks[stored_index]
                target_len = target_block.end - target_block.start
                try: comp = PakCompression.compress_block(plain, compression_method, self._zstd_dict, target_len)
                except Exception as e: return False
                if len(comp) > target_len:
                    return False
                if len(comp) < target_len: comp = comp + b'\x00' * (target_len - len(comp))
                if entry.encrypted: comp = self._apply_encrypt_for_entry(comp, modified_file_path, encryption_method)
                comp = comp.ljust(PakCrypto.align_encrypted_content_size(len(comp), encryption_method), b'\x00')
                produced_blocks[stored_index] = comp
            for idx, block in enumerate(entry.compressed_blocks):
                data_bytes = produced_blocks[idx]
                if data_bytes is None: continue
                pak_file_handle.seek(block.start)
                pak_file_handle.write(data_bytes)
            return True
        return False

PAK_MAIN_DIR = "Pak-Tools"
ORGNAL_DIR = "Original-Pak"
EDITED_DIR = "Edited-Pak-Files"
CUSTOM_REPACK_DIR = "Custom-Repack-Files"
UNPACK_DIR = "Unpacked-Pak-Files"
REPACK_DIR = "Repacked-Pak"
SINGLE_DIR = "Single-Extracted-Files"

ENCRYPT_INPUT_DIR = Path(BASE_DIR_NAME) / "Pak-Encrypt-Tools" / "Input-Pak"
ENCRYPT_OUTPUT_DIR = Path(BASE_DIR_NAME) / "Pak-Encrypt-Tools" / "Encrypted-Pak"

ANLAISH_DIR = Path(BASE_DIR_NAME) / "Pak-Analyze-Tools"
ANLAISH_ORG = ANLAISH_DIR / "Original-Pak"
ANLAISH_MOD = ANLAISH_DIR / "Modded-Pak"
ANLAISH_RESULT = ANLAISH_DIR / "Extracted-Mods"

BASE_DIR = os.path.join(BASE_DIR_NAME, "Skin-Tools")
MINI_BASE = os.path.join(BASE_DIR, "MINI")
ZSDIC_BASE = os.path.join(BASE_DIR, "ZSDIC")
FINAL_DIR = os.path.join(BASE_DIR, "FINAL")

mini_BASE_DIR = MINI_BASE
mini_MINI_ICON_DIR = os.path.join(mini_BASE_DIR, "MINI_ICON")
mini_INPUT_DIR = os.path.join(mini_MINI_ICON_DIR, "INPUT")
mini_OUTPUT_DIR = os.path.join(mini_MINI_ICON_DIR, "OUTPUT")
mini_TXTS_DIR = os.path.join(mini_MINI_ICON_DIR, "TXTS")
mini_MODSKIN_FILE = os.path.join(mini_BASE_DIR, "modskin.txt")
mini_CHANGELOG_PATH = os.path.join(mini_BASE_DIR, "changelog.txt")
mini_NULL_TXT_PATH = os.path.join(mini_TXTS_DIR, "null.txt")
mini_NULLED_TXT_PATH = os.path.join(mini_BASE_DIR, "nulled.txt")
mini_ALL_TXT_PATH = os.path.join(mini_TXTS_DIR, "ALL.txt")
mini_INDEX_FILE_PATH = os.path.join(mini_TXTS_DIR, "index.txt")

mini_AUTO_THEME_BASE = os.path.join(mini_BASE_DIR, "AUTO_THEME")
mini_AUTO_THEME_FILES = os.path.join(mini_AUTO_THEME_BASE, "FILES")
mini_AUTO_THEME_RESULT = os.path.join(mini_AUTO_THEME_BASE, "MODIFIED")
mini_AUTO_THEME_TXT = os.path.join(mini_AUTO_THEME_BASE, "TXT")
mini_LOBBY_FILE = os.path.join(mini_AUTO_THEME_TXT, "lobby.txt")

mini_HIT_EFFECT_DIR = os.path.join(mini_BASE_DIR, "HIT EFFECT")
mini_LOOTCRATES_DIR = os.path.join(mini_BASE_DIR, "LOOTCRATES")
mini_HIT_ORIG = os.path.join(mini_HIT_EFFECT_DIR, "org")
mini_HIT_MODIFIED = os.path.join(mini_HIT_EFFECT_DIR, "modified")
mini_LOOT_ORIG = os.path.join(mini_LOOTCRATES_DIR, "org")
mini_LOOT_MODIFIED = os.path.join(mini_LOOTCRATES_DIR, "modified")
mini_HIT_TXT_PATH = os.path.join(mini_BASE_DIR, "hit.txt")

mini_changelog_entries = []
mini_modified_blocks_map = {}  
mini_BLOCK_SIZE = 65536

zsdic_DEFAULT_MAX_NULLS = 40
zsdic_ENABLE_UTF16LE_ID_SCAN = False

zsdic_GAME_DIRS = {"BGMI": os.path.join(ZSDIC_BASE, "BGMI")}
zsdic_OUTPUT_DIR_NAME = "skindats"
zsdic_EDITED_DIR_NAME = "edited"
zsdic_SIZE_DIR_NAME = "size"
zsdic_MODSKIN_TXT = os.path.join(ZSDIC_BASE, "modskin.txt")
zsdic_OUTFITS_TXT = os.path.join(ZSDIC_BASE, "outfits.txt")
zsdic_NULL_TXT = os.path.join(ZSDIC_BASE, "null.txt")
zsdic_CHANGELOG_TXT = os.path.join(ZSDIC_BASE, "changelog.txt")
zsdic_NULLED_LOG_TXT = os.path.join(ZSDIC_BASE, "nulled.txt")
zsdic_SWAP_OFFSETS_TXT = os.path.join(ZSDIC_BASE, "swap_offsets.txt")
zsdic_OUTFITS_FILES = {"AvatarSuitsTable.uasset", "GoldClothBattleEffect.uasset"}
zsdic_ID_ASCII_RE = re.compile(rb"(?<![0-9])[0-9]{3,}(?![0-9])")
zsdic_ID_UTF16LE_RE = re.compile(rb"(?:(?:[0-9]\x00){3,})")

STAND_POSH_BASE = os.path.join(BASE_DIR, "STAND_POSH")
sp_INPUT = os.path.join(STAND_POSH_BASE, "INPUT")
sp_OUTPUT = os.path.join(STAND_POSH_BASE, "OUTPUT")
sp_DUMP = os.path.join(STAND_POSH_BASE, "dump.txt")
sp_MODSKIN = os.path.join(STAND_POSH_BASE, "modskin.txt")
sp_NULL = os.path.join(STAND_POSH_BASE, "null.txt")

def migrate_old_folders(base: Path) -> None:
    old_v6_root = base.parent / "#ALOL TOOL"
    roots_to_scan = [base]
    if old_v6_root.exists() and old_v6_root.is_dir() and old_v6_root.resolve() != base.resolve():
        roots_to_scan.append(old_v6_root)

    global _MIGRATION_DONE
    if globals().get('_MIGRATION_DONE', False):
        return
    _MIGRATION_DONE = True

    PROTECTED_ACTIVE_DIRS = {
        "Pak-Tools", "Pak-Encrypt-Tools", "Credit-Text-Tools", "Lua-Tools",
        "Skin-Tools", "Obb-Tools", "Pak-Analyze-Tools", "Patch-Tools",
        "Backups", "Logs", "Workspaces", "Original-Pak", "Edited-Pak-Files",
        "Unpacked-Pak-Files", "Repacked-Pak", "Single-Extracted-Files",
        "Original-Lua", "Editted-Lua-File"
    }
    obsolete_names = [
        "OBB_UNPACKER", "Enc_pak", "PAK_CRACK", "CREDIT_TOOL", "LUA_TOOL",
        "OBFUSCATOR_TOOL", "CUSTOM_NAMED_PAKS", "ANTIRESET_OBB", "EXES", "OBB_ARACLARI"
    ]
    has_any_old = (old_v6_root.exists() and old_v6_root.resolve() != base.resolve()) or any((base / n).exists() for n in obsolete_names)
    if not has_any_old:
        return

    for scan_root in roots_to_scan:
        if scan_root != base and (scan_root / "config.json").exists() and not (base / "config.json").exists():
            try:
                shutil.copy2(to_long_path(scan_root / "config.json"), to_long_path(base / "config.json"))
            except Exception:
                _ = False
        migration_pairs = [
            (scan_root / "OBB_UNPACKER" / "ORGNAL", base / "Pak-Tools" / "Original-Pak"),
            (scan_root / "OBB_UNPACKER" / "Modified_files", base / "Pak-Tools" / "Edited-Pak-Files"),
            (scan_root / "OBB_UNPACKER" / "UNPACK", base / "Pak-Tools" / "Unpacked-Pak-Files"),
            (scan_root / "OBB_UNPACKER" / "REPACK", base / "Pak-Tools" / "Repacked-Pak"),
            (scan_root / "OBB_UNPACKER" / "UNPACKED_SINGLE", base / "Pak-Tools" / "Single-Extracted-Files"),
            (scan_root / "Pak-Tools" / "ORIJINAL_PAK", base / "Pak-Tools" / "Original-Pak"),
            (scan_root / "Pak-Tools" / "MODLU_DOSYALAR", base / "Pak-Tools" / "Edited-Pak-Files"),
            (scan_root / "Pak-Tools" / "ACILAN_PAK_DOSYALARI", base / "Pak-Tools" / "Unpacked-Pak-Files"),
            (scan_root / "Pak-Tools" / "HAZIR_REPACK_PAK", base / "Pak-Tools" / "Repacked-Pak"),
            (scan_root / "Pak-Tools" / "TEK_CIKARILAN_DOSYALAR", base / "Pak-Tools" / "Single-Extracted-Files"),
            (scan_root / "LUA_TOOL" / "LUA_ANY_SIZE" / "ORGNAL_PAK", base / "Pak-Tools" / "Original-Pak"),
            (scan_root / "LUA_TOOL" / "LUA_ANY_SIZE" / "EDIT_LUA", base / "Lua-Tools" / "Editted-Lua-File"),
            (scan_root / "LUA_TOOL" / "LUA_ANY_SIZE" / "REPACK_MOD", base / "Pak-Tools" / "Repacked-Pak"),
            (scan_root / "LUA_TOOL" / "PAK", base / "Pak-Tools" / "Original-Pak"),
            (scan_root / "LUA_TOOL" / "MOD_REPACK", base / "Pak-Tools" / "Repacked-Pak"),
            (scan_root / "CUSTOM_NAMED_PAKS", base / "Pak-Tools" / "Repacked-Pak"),
            (scan_root / "LUA_TOOL" / "Lua_org", base / "Lua-Tools" / "Original-Lua"),
            (scan_root / "LUA_TOOL" / "Lua_Decript", base / "Lua-Tools" / "Unpack-Lua"),
            (scan_root / "LUA_TOOL" / "Lua_Rueslt", base / "Lua-Tools" / "Repack-Lua-Result"),
            (scan_root / "Lua-Tools" / "Original-Lua", base / "Lua-Tools" / "Original-Lua"),
            (scan_root / "Lua-Tools" / "Unpack-Lua", base / "Lua-Tools" / "Unpack-Lua"),
            (scan_root / "Lua-Tools" / "Editted-Lua-File", base / "Lua-Tools" / "Editted-Lua-File"),
            (scan_root / "Lua-Tools" / "Repack-Lua-Result", base / "Lua-Tools" / "Repack-Lua-Result"),
            (scan_root / "OBFUSCATOR_TOOL" / "Lua", base / "Lua-Tools" / "Editted-Lua-File"),
            (scan_root / "OBFUSCATOR_TOOL" / "ENC_Lua", base / "Lua-Tools" / "Lua-Encrypted"),
            (scan_root / "OBFUSCATOR_TOOL" / "DEC_Lua", base / "Lua-Tools" / "Lua-Decrypted"),
            (scan_root / "Lua-Tools" / "Editted-Lua-File", base / "Lua-Tools" / "Editted-Lua-File"),
            (scan_root / "Lua-Tools" / "Lua-Encrypted", base / "Lua-Tools" / "Lua-Encrypted"),
            (scan_root / "Lua-Tools" / "Lua-Decrypted", base / "Lua-Tools" / "Lua-Decrypted"),
            (scan_root / "Enc_pak" / "Input", base / "Pak-Encrypt-Tools" / "Input-Pak"),
            (scan_root / "Enc_pak" / "Output", base / "Pak-Encrypt-Tools" / "Encrypted-Pak"),
            (scan_root / "Pak-Encrypt-Tools" / "Input-Pak", base / "Pak-Encrypt-Tools" / "Input-Pak"),
            (scan_root / "Pak-Encrypt-Tools" / "Encrypted-Pak", base / "Pak-Encrypt-Tools" / "Encrypted-Pak"),
            (scan_root / "PAK_CRACK" / "ORGNAL", base / "Pak-Analyze-Tools" / "Original-Pak"),
            (scan_root / "PAK_CRACK" / "MOD", base / "Pak-Analyze-Tools" / "Modded-Pak"),
            (scan_root / "PAK_CRACK" / "RESULT", base / "Pak-Analyze-Tools" / "Extracted-Mods"),
            (scan_root / "PAK_ANALIZ" / "ORIJINAL_PAK", base / "Pak-Analyze-Tools" / "Original-Pak"),
            (scan_root / "PAK_ANALIZ" / "MODLU_PAK", base / "Pak-Analyze-Tools" / "Modded-Pak"),
            (scan_root / "PAK_ANALIZ" / "CIKARILAN_DOSYALAR", base / "Pak-Analyze-Tools" / "Extracted-Mods"),
            (scan_root / "CREDIT_TOOL" / "ORGNAL", base / "Credit-Text-Tools" / "Original-Uexp"),
            (scan_root / "CREDIT_TOOL" / "MODDED FILE", base / "Credit-Text-Tools" / "Edited-Uexp"),
            (scan_root / "Credit-Text-Tools" / "Original-Uexp", base / "Credit-Text-Tools" / "Original-Uexp"),
            (scan_root / "Credit-Text-Tools" / "Edited-Uexp", base / "Credit-Text-Tools" / "Edited-Uexp"),
            (scan_root / "ANTIRESET_OBB" / "Original_obb", base / "Obb-Tools" / "Original-Obb"),
            (scan_root / "ANTIRESET_OBB" / "EDITTED_FILES", base / "Obb-Tools" / "Edited-Obb-Files"),
            (scan_root / "ANTIRESET_OBB" / "REPACKED_PAK", base / "Obb-Tools" / "Repacked-Pak"),
            (scan_root / "ANTIRESET_OBB" / "unpacked_obb", base / "Obb-Tools" / "Unpacked-Obb"),
            (scan_root / "ANTIRESET_OBB" / "Repacked_obb", base / "Obb-Tools" / "Repacked-Obb"),
            (scan_root / "OBB_ARACLARI" / "ORIJINAL_OBB", base / "Obb-Tools" / "Original-Obb"),
            (scan_root / "OBB_ARACLARI" / "MODLU_DOSYALAR", base / "Obb-Tools" / "Edited-Obb-Files"),
            (scan_root / "OBB_ARACLARI" / "HAZIR_PAK", base / "Obb-Tools" / "Repacked-Pak"),
            (scan_root / "OBB_ARACLARI" / "ACILAN_OBB", base / "Obb-Tools" / "Unpacked-Obb"),
            (scan_root / "OBB_ARACLARI" / "HAZIR_OBB", base / "Obb-Tools" / "Repacked-Obb"),
            (scan_root / "Skin-Tools", base / "Skin-Tools"),
        ]
        for old_d, new_d in migration_pairs:
            try:
                if old_d.exists() and old_d.is_dir():
                    os.makedirs(to_long_path(new_d), exist_ok=True)
                    for item in old_d.rglob("*"):
                        if item.is_file():
                            rel = item.relative_to(old_d)
                            dest = new_d / rel
                            os.makedirs(to_long_path(dest.parent), exist_ok=True)
                            if not dest.exists():
                                shutil.copy2(to_long_path(item), to_long_path(dest))
            except Exception:
                _ = False

    for obs_name in obsolete_names:
        if obs_name in PROTECTED_ACTIVE_DIRS:
            continue
        obs_p = base / obs_name
        try:
            if obs_p.exists() and obs_p.is_dir():
                shutil.rmtree(to_long_path(obs_p), ignore_errors=True)
        except Exception:
            _ = False

    if old_v6_root.exists() and old_v6_root.is_dir() and old_v6_root.resolve() != base.resolve():
        try:
            shutil.rmtree(to_long_path(old_v6_root), ignore_errors=True)
        except Exception:
            _ = False

def create_dirs(base: Path = None):
    if base is None:
        base = Path(BASE_DIR_NAME)
    else:
        base = Path(base)
    os.makedirs(to_long_path(base), exist_ok=True)
    migrate_old_folders(base)
    all_subdirs = [
        base,
        base / "Pak-Tools" / ORGNAL_DIR,
        base / "Pak-Tools" / EDITED_DIR,
        base / "Pak-Tools" / CUSTOM_REPACK_DIR,
        base / "Pak-Tools" / CUSTOM_REPACK_DIR / "ShadowTrackerExtra" / "Content" / "Script" / "client",
        base / "Pak-Tools" / UNPACK_DIR,
        base / "Pak-Tools" / REPACK_DIR,
        base / "Pak-Tools" / SINGLE_DIR,
        base / "Lua-Tools" / "Original-Lua",
        base / "Lua-Tools" / "Unpack-Lua",
        base / "Lua-Tools" / "Editted-Lua-File",
        base / "Lua-Tools" / "Repack-Lua-Result",
        base / "Lua-Tools" / "Lua-Encrypted",
        base / "Lua-Tools" / "Lua-Decrypted",
        base / "Lua-Tools" / "Reports",
        base / "Pak-Encrypt-Tools" / "Input-Pak",
        base / "Pak-Encrypt-Tools" / "Input-Pak" / "Original-Backup-Pak",
        base / "Pak-Encrypt-Tools" / "Encrypted-Pak",
        base / "Pak-Analyze-Tools" / "Original-Pak",
        base / "Pak-Analyze-Tools" / "Modded-Pak",
        base / "Pak-Analyze-Tools" / "Extracted-Mods",
        base / "Pak-Analyze-Tools" / "Mod-Repack",
        base / "Pak-Analyze-Tools" / "Mod-Repack" / "Result-Pak",
        base / "Credit-Text-Tools" / "Original-Uexp",
        base / "Credit-Text-Tools" / "Edited-Uexp",
        base / "Obb-Tools" / "Original-Obb",
        base / "Obb-Tools" / "Edited-Obb-Files",
        base / "Obb-Tools" / "Repacked-Pak",
        base / "Obb-Tools" / "Unpacked-Obb" / "ShadowTrackerExtra" / "Content" / "Paks",
        base / "Obb-Tools" / "Repacked-Obb",
        base / "Skin-Tools" / "MINI" / "MINI_ICON" / "INPUT",
        base / "Skin-Tools" / "MINI" / "MINI_ICON" / "OUTPUT",
        base / "Skin-Tools" / "MINI" / "MINI_ICON" / "TXTS",
        base / "Skin-Tools" / "MINI" / "TXTS",
        base / "Skin-Tools" / "MINI" / "AUTO_THEME" / "FILES",
        base / "Skin-Tools" / "MINI" / "AUTO_THEME" / "MODIFIED",
        base / "Skin-Tools" / "MINI" / "AUTO_THEME" / "TXT",
        base / "Skin-Tools" / "MINI" / "HIT EFFECT" / "org",
        base / "Skin-Tools" / "MINI" / "HIT EFFECT" / "modified",
        base / "Skin-Tools" / "MINI" / "LOOTCRATES" / "org",
        base / "Skin-Tools" / "MINI" / "LOOTCRATES" / "modified",
        base / "Skin-Tools" / "ZSDIC" / "BGMI" / "skindats",
        base / "Skin-Tools" / "ZSDIC" / "BGMI" / "edited",
        base / "Skin-Tools" / "ZSDIC" / "BGMI" / "size",
        base / "Skin-Tools" / "ZSDIC" / "PUBG" / "skindats",
        base / "Skin-Tools" / "ZSDIC" / "PUBG" / "edited",
        base / "Skin-Tools" / "ZSDIC" / "PUBG" / "size",
        base / "Skin-Tools" / "STAND_POSH" / "INPUT",
        base / "Skin-Tools" / "STAND_POSH" / "OUTPUT",
        base / "Skin-Tools" / "FINAL",
    ]
    skin_tool = base / "Skin-Tools"
    for game in ["BGMI_SKIN", "PUBG_SKIN"]:
        game_base = skin_tool / game
        mini_base = game_base / "MINI"
        all_subdirs.extend([
            mini_base / "MINI_ICON" / "INPUT",
            mini_base / "MINI_ICON" / "OUTPUT",
            mini_base / "MINI_ICON" / "TXTS",
            mini_base / "TXTS",
            mini_base / "AUTO_THEME" / "FILES",
            mini_base / "AUTO_THEME" / "MODIFIED",
            mini_base / "AUTO_THEME" / "TXT",
            mini_base / "HIT EFFECT" / "org",
            mini_base / "HIT EFFECT" / "modified",
            mini_base / "LOOTCRATES" / "org",
            mini_base / "LOOTCRATES" / "modified",
        ])
        for gkey in ["BGMI", "PUBG"]:
            zsdic_base = game_base / "ZSDIC"
            all_subdirs.extend([
                zsdic_base / gkey / "skindats",
                zsdic_base / gkey / "edited",
                zsdic_base / gkey / "size",
            ])
        stand_posh = game_base / "STAND_POSH"
        all_subdirs.extend([
            stand_posh / "INPUT",
            stand_posh / "OUTPUT",
            game_base / "FINAL",
        ])
    for d in all_subdirs:
        os.makedirs(to_long_path(d), exist_ok=True)
    default_txt_files = [
        base / "Skin-Tools" / "MINI" / "modskin.txt",
        base / "Skin-Tools" / "MINI" / "hit.txt",
        base / "Skin-Tools" / "MINI" / "MINI_ICON" / "TXTS" / "null.txt",
        base / "Skin-Tools" / "MINI" / "MINI_ICON" / "TXTS" / "ALL.txt",
        base / "Skin-Tools" / "MINI" / "MINI_ICON" / "TXTS" / "index.txt",
        base / "Skin-Tools" / "MINI" / "AUTO_THEME" / "TXT" / "lobby.txt",
        base / "Skin-Tools" / "ZSDIC" / "modskin.txt",
        base / "Skin-Tools" / "ZSDIC" / "outfits.txt",
        base / "Skin-Tools" / "ZSDIC" / "null.txt",
        base / "Skin-Tools" / "STAND_POSH" / "dump.txt",
        base / "Skin-Tools" / "STAND_POSH" / "modskin.txt",
        base / "Skin-Tools" / "STAND_POSH" / "null.txt",
    ]
    for game in ["BGMI_SKIN", "PUBG_SKIN"]:
        gb = skin_tool / game
        default_txt_files.extend([
            gb / "MINI" / "modskin.txt",
            gb / "MINI" / "hit.txt",
            gb / "MINI" / "MINI_ICON" / "TXTS" / "null.txt",
            gb / "MINI" / "MINI_ICON" / "TXTS" / "ALL.txt",
            gb / "MINI" / "MINI_ICON" / "TXTS" / "index.txt",
            gb / "MINI" / "AUTO_THEME" / "TXT" / "lobby.txt",
            gb / "ZSDIC" / "modskin.txt",
            gb / "ZSDIC" / "outfits.txt",
            gb / "ZSDIC" / "null.txt",
            gb / "STAND_POSH" / "dump.txt",
            gb / "STAND_POSH" / "modskin.txt",
            gb / "STAND_POSH" / "null.txt",
        ])
    for tf in default_txt_files:
        if not os.path.exists(to_long_path(tf)):
            try:
                with open(to_long_path(tf), "w", encoding="utf-8") as f:
                    f.write("")
            except Exception:
                _ = False

import requests
import zipfile
from pathlib import Path
from rich.progress import Progress, BarColumn, TextColumn, TimeElapsedColumn, TransferSpeedColumn
from rich.panel import Panel
from rich.console import Console
from rich import box

console = Console()

def download_skin_tool():
    GITHUB_URL = "https://raw.githubusercontent.com/sellacountvinay-creator/SKIN_TOOL/main/SKIN_TOOL.zip"
    
    base_dir = Path(BASE_DIR_NAME)
    skin_tool_dir = base_dir / "Skin-Tools"
    zip_path = base_dir / "SKIN_TOOL.zip"
    
    if skin_tool_dir.exists():
        return True
    
    os.makedirs(base_dir, exist_ok=True)
    
    console.print()
    console.print(Panel(
        "[bold bright_cyan]📥 Downloading SKIN_TOOL.zip...[/]\n"
        "[dim]Please wait...[/]",
        title="[bold black on bright_cyan] DOWNLOADING [/]",
        border_style="bright_cyan",
        box=box.HEAVY
    ))
    console.print()
    
    try:
        with Progress(
            TextColumn("[bold cyan]⬇️ {task.description}"),
            BarColumn(bar_width=50, complete_style=f"bold {get_banner_color()}", finished_style="bold green"),
            TextColumn("[bold white]{task.percentage:>3.0f}%"),
            TextColumn("[dim]({task.fields[file_size]})"),
            TransferSpeedColumn(),
            TimeElapsedColumn(),
            console=console
        ) as progress:
            
            response = requests.get(GITHUB_URL, stream=True, timeout=60)
            response.raise_for_status()
            
            total_size = int(response.headers.get('content-length', 0))
            task = progress.add_task(
                f"Downloading",
                total=total_size,
                file_size=""
            )
            
            with open(zip_path, 'wb') as f:
                downloaded = 0
                for chunk in response.iter_content(chunk_size=8192):
                    if chunk:
                        f.write(chunk)
                        downloaded += len(chunk)
                        if total_size > 0:
                            file_size_mb = downloaded / (1024 * 1024)
                            progress.update(
                                task,
                                completed=downloaded,
                                file_size=f"{file_size_mb:.2f} MB"
                            )
        
        console.print()
        console.print(f"[bold {get_banner_color()}]✔ Download complete![/]")
        
        with zipfile.ZipFile(zip_path, 'r') as zip_ref:
            zip_ref.extractall(base_dir)
        
        if zip_path.exists():
            zip_path.unlink()
        
        console.print()
        console.print(Panel(
            f"[bold {get_banner_color()}]✅ SKIN_TOOL ready![/]",
            title= f"[bold black on {get_banner_color()}] ✓ COMPLETE [/]",
            border_style=get_banner_color(),
            box=box.ROUNDED
        ))
        
        from rich.prompt import Prompt
        Prompt.ask("[bold bright_cyan]Press Enter to continue...[/bold bright_cyan]", default="")
        return True
        
    except Exception as e:
        console.print()
        console.print(Panel(
            f"[bold red]❌ Download failed![/]\n"
            f"[yellow]Error: {e}[/]",
            title="[bold red] ⚠️ ERROR [/]",
            border_style="red",
            box=box.HEAVY
        ))
        return False

def files_available_panel(pak_files: List[Path], folder_label: str = "Files available") -> Panel:
    b_color = get_banner_color()
    tbl = Table(box=box.SQUARE, expand=True, border_style=b_color)
    
    tbl.add_column("No.", style="bold cyan", width=4, justify="right")
    tbl.add_column("Filename", style=f"bold {b_color}")
    tbl.add_column("Size", style=f"bold {b_color}", justify="right")
    
    for i, p in enumerate(pak_files, start=1):
        try:
            size = os.stat(to_long_path(p)).st_size
            size_str = f"{size:,} bytes"
        except Exception: 
            size_str = "?"
        
        tbl.add_row(
            to_fancy(str(i)), 
            Text(to_fancy(p.name), style=f"bold {b_color}"), 
            Text(to_fancy(size_str), style=f"bold {b_color}")
        )
        
    return Panel(
        tbl, 
        title=f"[bold black on {b_color}]{to_fancy(folder_label)}[/]", 
        border_style=b_color, 
        box=box.HEAVY
    )

def list_paks_in_folder(folder: Path) -> List[Path]:
    folder_str = to_long_path(folder)
    if not os.path.exists(folder_str): return []
    try: names = sorted(os.listdir(folder_str))
    except Exception: return []
    results: List[Path] = []
    for name in names:
        try:
            full = Path(folder) / name
            if os.path.isfile(to_long_path(full)) and (full.suffix.lower() == '.pak' or full.suffix.lower() == '.obb'):
                results.append(full)
        except Exception: continue
    return results

def encrypt_file(input_path: Path, output_path: Path) -> bool:
    try:
        shutil.copy2(to_long_path(input_path), to_long_path(output_path))
        with open_long(output_path, "r+b") as f:
            f.seek(0, 2)
            file_size = f.tell()
            seek_pos = max(0, file_size - 45)
            f.seek(seek_pos)
            f.write(b'\x00' * 40)
        return True
    except Exception as e:
        console.print(f"[red]Error encrypting {input_path.name}: {e}[/red]")
        return False

def run_pak_encrypt_submenu():
    enc_base   = Path(BASE_DIR_NAME) / "Pak-Encrypt-Tools"
    input_dir  = enc_base / "Input-Pak"
    output_dir = enc_base / "Encrypted-Pak"
    os.makedirs(to_long_path(input_dir),  exist_ok=True)
    os.makedirs(to_long_path(output_dir), exist_ok=True)

    b_color = get_banner_color()

    def _header():
        console.clear()
        print_banner_and_header()
        print_user_profile()

    def _get_files():
        return [f for f in input_dir.iterdir()
                if f.is_file() and f.suffix.lower() in ('.pak', '.obb')]

    def _no_files_panel():
        console.print(Panel(
            f"[red]No .pak / .obb files found in:[/red]\n"
            f"[yellow]{input_dir.resolve()}[/yellow]\n\n"
            f"[white]Place your files there and try again.[/white]",
            title="❗ No Files", border_style="red", box=box.HEAVY
        ))
        Prompt.ask("\nPress Enter to continue", default="")

    def _normal_enc():
        _header()
        console.print(Panel(
            f"[bold {b_color}]🔒 NORMAL ENCRYPTION[/bold {b_color}]\n"
            f"[dim]Standard MINI OBB sig kill — zeroes last 45 bytes[/dim]",
            border_style=b_color, box=box.HEAVY
        ))
        files = _get_files()
        if not files:
            _no_files_panel(); return

        console.print(f"[green]Found {len(files)} file(s).[/green]\n")
        ok = 0
        with Progress(
            SpinnerColumn("bouncingBar", style=f"bold {b_color}"),
            TextColumn(f"[bold {b_color}]{{task.description}}"),
            BarColumn(),
            TextColumn("[bold white]{task.percentage:>3.0f}%"),
            console=console
        ) as prog:
            task = prog.add_task("Normal Encrypting...", total=len(files))
            for f in files:
                out = output_dir / f.name
                try:
                    shutil.copy2(to_long_path(f), to_long_path(out))
                    with open_long(out, "r+b") as fh:
                        fh.seek(0, 2)
                        sz = fh.tell()
                        fh.seek(max(0, sz - 45))
                        fh.write(b'\x00' * 40)
                    ok += 1
                    prog.console.print(f"[bold green]✔ Encrypted:[/bold green] {f.name}")
                except Exception as e:
                    prog.console.print(f"[red]✘ {f.name}: {e}[/red]")
                prog.advance(task)

        console.print(Panel(
            f"[bold {b_color}]✔ {ok}/{len(files)} files encrypted successfully![/bold {b_color}]\n"
            f"[white]Output:[/white] [cyan]{output_dir.resolve()}[/cyan]",
            border_style=b_color, box=box.HEAVY
        ))
        Prompt.ask("\nPress Enter to continue", default="")

    def _custom_enc():
        _header()
        console.print(Panel(
            f"[bold {b_color}]🔐 CUSTOM ENCRYPTION[/bold {b_color}]\n"
            f"[dim]Level 1-10 intensity + optional custom XOR key[/dim]",
            border_style=b_color, box=box.HEAVY
        ))
        files = _get_files()
        if not files:
            _no_files_panel(); return

        level_table = Table(show_header=True, header_style=f"bold black on {b_color}",
                            box=box.DOUBLE_EDGE, border_style=b_color, expand=True)
        level_table.add_column("LEVEL", style="bold white", justify="center", width=8)
        level_table.add_column("BYTES ZEROED", style=f"bold {b_color}")
        level_table.add_column("DESCRIPTION", style="dim white")
        level_defs = [
            ("1",  20,  "Light — last 20 bytes"),
            ("2",  30,  "Mild  — last 30 bytes"),
            ("3",  40,  "Standard — last 40 bytes"),
            ("4",  45,  "Normal — last 45 bytes (default)"),
            ("5",  64,  "Medium — last 64 bytes"),
            ("6",  80,  "Strong — last 80 bytes"),
            ("7",  100, "Heavy — last 100 bytes"),
            ("8",  128, "Aggressive — last 128 bytes"),
            ("9",  200, "Extreme — last 200 bytes"),
            ("10", 256, "MAX — last 256 bytes"),
        ]
        for lv, nb, desc in level_defs:
            level_table.add_row(f"[bold cyan]{lv}[/bold cyan]",
                                f"[bold {b_color}]{nb}[/bold {b_color}]",
                                f"[white]{desc}[/white]")
        console.print(Panel(level_table, border_style=b_color, box=box.HEAVY))

        raw_level = Prompt.ask(f"\n[bold {b_color}]Select Level (1-10)[/bold {b_color}]", default="4")
        try:
            level_idx = max(0, min(9, int(raw_level) - 1))
        except ValueError:
            level_idx = 3
        _, zero_bytes, _ = level_defs[level_idx]

        custom_key_str = Prompt.ask(
            f"[bold {b_color}]Custom XOR key as HEX (leave blank to skip)[/bold {b_color}]",
            default=""
        ).strip()
        custom_key = b""
        if custom_key_str:
            try:
                custom_key = bytes.fromhex(custom_key_str)
                console.print(f"[green]✔ Custom key loaded ({len(custom_key)} bytes)[/green]")
            except ValueError:
                console.print("[yellow]⚠ Invalid hex — skipping custom key[/yellow]")

        console.print(f"\n[green]Found {len(files)} file(s). Level {level_idx+1} — {zero_bytes} bytes.[/green]\n")
        ok = 0
        with Progress(
            SpinnerColumn("bouncingBar", style=f"bold {b_color}"),
            TextColumn(f"[bold {b_color}]{{task.description}}"),
            BarColumn(),
            TextColumn("[bold white]{task.percentage:>3.0f}%"),
            console=console
        ) as prog:
            task = prog.add_task("Custom Encrypting...", total=len(files))
            for f in files:
                out = output_dir / f.name
                try:
                    shutil.copy2(to_long_path(f), to_long_path(out))
                    with open_long(out, "r+b") as fh:
                        fh.seek(0, 2)
                        sz = fh.tell()
                        seek_pos = max(0, sz - zero_bytes)
                        fh.seek(seek_pos)
                        if custom_key:
                            fh.seek(seek_pos)
                            tail = bytearray(fh.read(zero_bytes))
                            kl = len(custom_key)
                            tail = bytearray(tail[i] ^ custom_key[i % kl] for i in range(len(tail)))
                            fh.seek(seek_pos)
                            fh.write(bytes(tail))
                        else:
                            fh.seek(seek_pos)
                            fh.write(b'\x00' * zero_bytes)
                    ok += 1
                    prog.console.print(f"[bold green]✔ Encrypted:[/bold green] {f.name}  [dim](level {level_idx+1})[/dim]")
                except Exception as e:
                    prog.console.print(f"[red]✘ {f.name}: {e}[/red]")
                prog.advance(task)

        console.print(Panel(
            f"[bold {b_color}]✔ {ok}/{len(files)} files encrypted (Level {level_idx+1})![/bold {b_color}]\n"
            f"[white]Output:[/white] [cyan]{output_dir.resolve()}[/cyan]",
            border_style=b_color, box=box.HEAVY
        ))
        Prompt.ask("\nPress Enter to continue", default="")

    def _decrypt_restore():
        _header()
        console.print(Panel(
            f"[bold {b_color}]🔓 DECRYPT RESTORE[/bold {b_color}]\n"
            f"[dim]Restore MINI OBB / ZSDIC signature from an original reference file[/dim]",
            border_style=b_color, box=box.HEAVY
        ))

        orig_dir = input_dir / "Original-Backup-Pak"
        os.makedirs(to_long_path(orig_dir), exist_ok=True)

        enc_files = _get_files()
        orig_files = [f for f in orig_dir.iterdir()
                      if f.is_file() and f.suffix.lower() in ('.pak', '.obb')] if orig_dir.exists() else []

        if not enc_files:
            _no_files_panel(); return

        if not orig_files:
            console.print(Panel(
                f"[red]No original reference file found![/red]\n"
                f"[yellow]Place the unencrypted original .pak/.obb in:[/yellow]\n"
                f"[cyan]{orig_dir.resolve()}[/cyan]\n\n"
                f"[white]The last 45 bytes of the original will be used to restore the signature.[/white]",
                border_style="red", box=box.HEAVY
            ))
            Prompt.ask("\nPress Enter to continue", default="")
            return

        orig_map = {f.name: f for f in orig_files}

        console.print(f"[green]Found {len(enc_files)} encrypted file(s).[/green]\n")
        ok = 0
        with Progress(
            SpinnerColumn("bouncingBar", style=f"bold {b_color}"),
            TextColumn(f"[bold {b_color}]{{task.description}}"),
            BarColumn(),
            TextColumn("[bold white]{task.percentage:>3.0f}%"),
            console=console
        ) as prog:
            task = prog.add_task("Restoring signatures...", total=len(enc_files))
            for f in enc_files:
                out = output_dir / f.name
                try:
                    if f.name not in orig_map:
                        prog.console.print(f"[yellow]⚠ No matching original for {f.name} — skipped[/yellow]")
                        prog.advance(task); continue

                    orig_path = orig_map[f.name]

                    with open_long(orig_path, "rb") as fh:
                        fh.seek(0, 2)
                        orig_sz = fh.tell()
                        sig_seek = max(0, orig_sz - 45)
                        fh.seek(sig_seek)
                        original_sig = fh.read(45)

                    shutil.copy2(to_long_path(f), to_long_path(out))
                    with open_long(out, "r+b") as fh:
                        fh.seek(0, 2)
                        out_sz = fh.tell()
                        patch_seek = max(0, out_sz - 45)
                        fh.seek(patch_seek)
                        fh.write(original_sig)

                    ok += 1
                    prog.console.print(f"[bold green]✔ Restored:[/bold green] {f.name}")
                except Exception as e:
                    prog.console.print(f"[red]✘ {f.name}: {e}[/red]")
                prog.advance(task)

        console.print(Panel(
            f"[bold {b_color}]✔ {ok}/{len(enc_files)} signatures restored![/bold {b_color}]\n"
            f"[white]Output:[/white] [cyan]{output_dir.resolve()}[/cyan]",
            border_style=b_color, box=box.HEAVY
        ))
        Prompt.ask("\nPress Enter to continue", default="")

    while True:
        _header()

        sub_table = Table(
            show_header=True,
            header_style=f"bold black on {b_color}",
            box=box.DOUBLE_EDGE,
            border_style=b_color,
            expand=True,
            title=(rainbow_markup("  🔒 PAK ENCRYPTION TOOL  ") if CURRENT_SESSION_COLOR == "rainbow" else f"[reverse]  🔒 {to_fancy('PAK ENCRYPTION TOOL')}  [/]")
        )
        if CURRENT_SESSION_COLOR == "rainbow":
            sub_table.add_column(rainbow_text("𝐎𝐏𝐓"), justify="center", width=6)
            sub_table.add_column(rainbow_text("𝐎𝐏𝐄𝐑𝐀𝐓𝐈𝐎𝐍"))
            sub_table.add_column(rainbow_text("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍"))
        else:
            sub_table.add_column("𝐎𝐏𝐓",       style="bold white",  justify="center", width=6)
            sub_table.add_column("𝐎𝐏𝐄𝐑𝐀𝐓𝐈𝐎𝐍", style=f"bold {b_color}")
            sub_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")

        if CURRENT_SESSION_COLOR == "rainbow":
            menu_row(sub_table, "1", "🔒 Normal Encryption", "Standard MINI OBB sig kill (last 45 bytes)")
            menu_row(sub_table, "2", "🔐 Custom Encryption", "Level 1-10 + Optional Custom XOR Key")
            menu_row(sub_table, "3", "🔓 Decrypt Restore", "Restore MINI OBB / ZSDIC signature")
            menu_row(sub_table, "0", "↩ Back", "Return to Main Menu")
        else:
            sub_table.add_row(
            "[bold cyan]1[/bold cyan]",
            f"[bold {b_color}]🔒 Normal Encryption[/bold {b_color}]",
            "[white]Standard MINI OBB sig kill (last 45 bytes)[/white]"
        )
        sub_table.add_row(
            "[bold cyan]2[/bold cyan]",
            f"[bold {b_color}]🔐 Custom Encryption[/bold {b_color}]",
            "[white]Level 1-10 + Optional Custom XOR Key[/white]"
        )
        sub_table.add_row(
            "[bold yellow]3[/bold yellow]",
            "[bold yellow]🔓 Decrypt Restore[/bold yellow]",
            "[white]Restore MINI OBB / ZSDIC signature[/white]"
        )
        sub_table.add_row(
            "[bold red]0[/bold red]",
            "[bold red]↩ Back[/bold red]",
            "[dim red]Return to Main Menu[/dim red]"
        )

        console.print(Panel(sub_table, border_style=b_color, box=box.HEAVY))
        sub_choice = Prompt.ask(f"[bold {b_color}]Select option (1-3, 0 = Back)[/bold {b_color}]")

        if sub_choice == "1":
            _normal_enc()
        elif sub_choice == "2":
            _custom_enc()
        elif sub_choice == "3":
            _decrypt_restore()
        elif sub_choice == "0":
            break
        else:
            console.print(Panel("[bold red]❌ Invalid option![/bold red]", border_style="red", box=box.HEAVY))
            time.sleep(1)

@security_guard
def run_encrypt_tool():
    console.clear()
    console.print(get_neon_header())
    b_color = get_banner_color()
    console.print(Panel(f"[bold {b_color}]{to_fancy('ENCRYPTION TOOL')}[/bold {b_color}]\n[dim]Lock .pak/.obb files (signature kill).[/dim]", border_style=b_color))

    create_dirs(Path(BASE_DIR_NAME))
    input_files = [f for f in ENCRYPT_INPUT_DIR.iterdir() if f.is_file() and f.suffix.lower() in ('.pak', '.obb')]
    if not input_files:
        console.print(Panel(f"[red]No .pak/.obb files found in[/red]\n[yellow]{ENCRYPT_INPUT_DIR.resolve()}[/yellow]\n\n[white]Please place your files there and try again.[/white]", title="❗ No Files", border_style="red"))
        Prompt.ask("\nPress Enter to continue", default="")
        return

    console.print(f"[green]Found {len(input_files)} file(s) to process.[/green]")
    success_count = 0

    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), BarColumn(), TextColumn("[progress.percentage]{task.percentage:>3.0f}%"), console=console) as progress:
        task = progress.add_task(f"[{b_color}]Encrypting...", total=len(input_files))
        for f in input_files:
            out_path = ENCRYPT_OUTPUT_DIR / f.name
            if encrypt_file(f, out_path):
                success_count += 1
            progress.advance(task)

    console.print("\n")
    if success_count == len(input_files):
        console.print(Panel(f"[bold {b_color}]✔ {to_fancy('ALL FILES ENCRYPTED SUCCESSFULLY')}![/bold {b_color}]\n[white]Output folder:[/white] [cyan]{ENCRYPT_OUTPUT_DIR.resolve()}[/cyan]", border_style=b_color))
    else:
        console.print(Panel(f"[yellow]Encryption completed with {success_count}/{len(input_files)} successes.[/yellow]\n[white]Check errors above. Output folder:[/white] [cyan]{ENCRYPT_OUTPUT_DIR.resolve()}[/cyan]", border_style="yellow"))
    Prompt.ask("\nPress Enter to return to menu", default="")

@security_guard
def run_obb_analysis_tool():
    console.clear()
    console.print(get_neon_header())
    b_color = get_banner_color()
    console.print(Panel(f"[bold {b_color}]{to_fancy('DEEP SCAN & EXTRACT (PRO AUTO-SINGLE)')}[/bold {b_color}]\n[dim]Scanning OBBs and auto-extracting modified .uasset/.uexp to RESULT folder...[/dim]", border_style=b_color))

    org_files = list_paks_in_folder(ANLAISH_ORG)
    mod_files = list_paks_in_folder(ANLAISH_MOD)

    if not org_files or not mod_files:
        console.print(Panel(f"[red]Error: Files missing![/red]\n[white]Please put Original OBB in: {ANLAISH_ORG}\nPlease put Mod OBB in: {ANLAISH_MOD}[/white]"))
        Prompt.ask("Press Enter to go back...")
        return

    total_processed = 0

    for org_path in org_files:
        mod_path = next((f for f in mod_files if f.name == org_path.name), None)
        if not mod_path:
            console.print(Panel(f"[yellow]Skipping {org_path.name}: Not found in MOD folder![/yellow]"))
            continue

        console.print(f"\n[bold {b_color}]==================================================[/]")
        console.print(f"[{b_color}]{to_fancy('Original:')}[/{b_color}] {to_fancy(org_path.name)}")
        console.print(f"[magenta]{to_fancy('Modded:')}[/magenta]   {to_fancy(mod_path.name)}")
        console.print(Panel(f"[yellow]{to_fancy('LOADING FILES INTO MEMORY')}...[/yellow]"))
        
        current_result_dir = ANLAISH_RESULT / org_path.name
        os.makedirs(to_long_path(current_result_dir), exist_ok=True)

        try:
            pak_org = TencentPakFile(org_path)
            pak_mod = TencentPakFile(mod_path)

            console.print("[bold yellow]🔥POWER BY- join  : - @SRC_2OO8Technician...👇[/bold yellow]")
            if not pak_mod._index:
                console.print("[bold cyan]..[/bold cyan]")
                pak_mod._index = pak_org._index
                pak_mod._pak_info = pak_org._pak_info
                pak_mod._mount_point = pak_org._mount_point
                pak_mod._zstd_dict = pak_org._zstd_dict
            else:
                console.print("[bold green][/bold green]")

            def flatten_index(pak_obj):
                flat = {}
                for dir_path, files in pak_obj._index.items():
                    for name, entry in files.items():
                        if entry:
                            full_p = str(dir_path / name).replace("\\", "/")
                            flat[full_p] = entry
                return flat

            flat_org = flatten_index(pak_org)
            flat_mod = flatten_index(pak_mod)

            extracted_count = 0
            
            with Progress(
                SpinnerColumn(), 
                TextColumn("[progress.description]{task.description}"), 
                BarColumn(), 
                TextColumn("[progress.percentage]{task.percentage:>3.0f}%"), 
                TimeElapsedColumn(),
                console=console
            ) as progress:
                task = progress.add_task(f"[{b_color}]Scanning & Extracting...", total=len(flat_mod))
                
                for f_path, mod_entry in flat_mod.items():
                    valid_exts = ('.uasset', '.uexp', '.lua', '.json', '.ini')
                    if f_path.lower().endswith(valid_exts) or 'luatool' in f_path.lower():
                        is_modified = False
                        
                        if f_path in flat_org:
                            org_entry = flat_org[f_path]
                            if mod_entry.size != org_entry.size:
                                is_modified = True
                            else:
                                try:
                                    org_data = pak_org._peek_content(org_entry.offset, org_entry.size, org_entry.encryption_method)
                                    mod_data = pak_mod._peek_content(mod_entry.offset, mod_entry.size, mod_entry.encryption_method)
                                    if org_data != mod_data:
                                        is_modified = True
                                except Exception: _ = False
                        else:
                            is_modified = True 

                        if is_modified:
                            relative_path = Path(f_path)
                            dest_file = current_result_dir / relative_path
                            
                            os.makedirs(to_long_path(dest_file.parent), exist_ok=True)
                            
                            try:
                                pak_mod._write_to_disk(dest_file, mod_entry)
                                extracted_count += 1
                                
                                file_name_only = relative_path.name
                                
                                progress.console.print(f"[bold {get_banner_color()}]✓ {to_fancy('Auto-Detected Location')}:[/bold {get_banner_color()}]")
                                
                                panel_text = (
                                    f"[bold cyan]Extracted:[/] [bold white]{file_name_only}[/]\n"
                                    f"[bold yellow]Target Entry:[/] [bold green]{relative_path.as_posix()}[/]\n"
                                    f"[bold bright_blue]Encryption Method Applied: {mod_entry.encryption_method}[/]"
                                )
                                progress.console.print(Panel(panel_text, border_style=get_banner_color(), box=box.SQUARE))
                                
                            except Exception as e:
                                progress.console.print(f"[bold red]❌ FAILED:[/] {f_path} - [dim]{e}[/dim]")

                    progress.advance(task)

            total_processed += 1
        except Exception as e:
            console.print(Panel(f"[red]Analysis Failed for {org_path.name}: {e}[/red]"))

    MOD_REPACK_BASE = ANLAISH_DIR / "MOD_REPACK"
    os.makedirs(to_long_path(MOD_REPACK_BASE), exist_ok=True)

    if total_processed > 0:
        console.print(Panel(f"[bold {b_color}]🎉 {to_fancy('ALL FILES ANALYZED & EXTRACTED SUCCESSFULLY')}![/bold {b_color}]\n[white]Total OBBs Processed: {total_processed}[/white]", border_style=b_color))
    
    while True:
        console.print("\n")
        pro_menu = Table(show_header=False, box=box.SIMPLE, expand=True)
        if CURRENT_SESSION_COLOR == "rainbow":
            pro_menu.add_column(rainbow_text("𝐎𝐏𝐓"), width=4)
            pro_menu.add_column(rainbow_text("DESC"))
            pro_menu.add_row(rainbow_text("1"), rainbow_text("AUTO REMOVE CRDIT"))
            pro_menu.add_row(rainbow_text("2"), rainbow_text("ADD YOUR CREDIT"))
            pro_menu.add_row(rainbow_text("3"), rainbow_text("PRO REPACK"))
            pro_menu.add_row(rainbow_text("0"), rainbow_text("BACK"))
        else:
            pro_menu.add_column("𝐎𝐏𝐓", style="bold white", width=4)
            pro_menu.add_column("DESC", style=f"bold {b_color}")
            pro_menu.add_row("1", to_fancy("AUTO REMOVE CRDIT"))
            pro_menu.add_row("2", to_fancy("ADD YOUR CREDIT"))
            pro_menu.add_row("3", to_fancy("PRO REPACK"))
            pro_menu.add_row("0", f"[red]{to_fancy('BACK')}[/red]")
        
        console.print(Panel(pro_menu, title=f"[bold yellow]🔥 {to_fancy('USE PRO MODE')} 🔥[/bold yellow]", border_style="yellow"))
        
        pro_choice = Prompt.ask(f"[bold {b_color}]Select PRO Option[/bold {b_color}]", choices=["1", "2", "3", "0"])
        
        if pro_choice == "1":
            console.print(f"\n[bold cyan]🔍 Purana kachra saaf kar rahe hain aur ShadowTrackerExtra nikal rahe hain...[/bold cyan]")
            
            dest_shadow_dir = MOD_REPACK_BASE / "ShadowTrackerExtra"
            files_to_delete = ["SplashScreen_BH.uexp", "LocalizationText_en.uexp"]
            source_dumps = ["mini_obb.pak", "mini_obbzsdic_obb.pak"]
            
            import shutil
            moved_any = False

            for dump_name in source_dumps:
                source_shadow_dir = ANLAISH_RESULT / dump_name / "ShadowTrackerExtra"
                
                if source_shadow_dir.exists():
                    console.print(f"\n[bold yellow]📦 Processing:[/] {dump_name}")
                    
                    for file_path in source_shadow_dir.rglob("*"):
                        if file_path.is_file() and file_path.name in files_to_delete:
                            try: 
                                file_path.unlink()
                                console.print(f"[bold green]✅ KILLED:[/] {file_path.name}")
                            except: _ = False
                    
                    console.print(f"[cyan]📂 Merging {dump_name} assets to MOD_REPACK...[/cyan]")
                    try:
                        os.makedirs(to_long_path(dest_shadow_dir), exist_ok=True)
                        for item in os.listdir(to_long_path(source_shadow_dir)):
                            s = source_shadow_dir / item
                            d = dest_shadow_dir / item
                            if s.is_dir():
                                if d.exists(): shutil.rmtree(to_long_path(d))
                                shutil.copytree(to_long_path(s), to_long_path(d))
                            else:
                                shutil.copy2(to_long_path(s), to_long_path(d))
                        moved_any = True
                        console.print(f"[bold green]✔ Merged Successfully![/bold green]")
                    except Exception as e:
                        console.print(f"[red]Error copying {dump_name}: {e}[/red]")
                else:
                    console.print(f"[dim]Skip: {dump_name} not found in RESULT.[/dim]")

            if moved_any:
                console.print(f"\n[bold {get_banner_color()}]🚀 BOOM! RESULT ka sara data MOD_REPACK me aa gaya![/bold {get_banner_color()}]")
                console.print(f"[white]Target:[/] {dest_shadow_dir.resolve()}")
            else:
                console.print(f"\n[red]❌ Error: RESULT folder me koi ShadowTrackerExtra nahi mila! Pehle Analyze karo.[/red]")
            
            time.sleep(2)
                
        elif pro_choice == "2":
            black_tool_main()
            console.clear()
            print_banner_and_header()
            
        elif pro_choice == "3":
            import shutil
            global EDITED_DIR 
            
            console.print(f"\n[bold cyan]🔨 Initiating PRO REPACK (Target: MOD_REPACK/RESULT)...[/bold cyan]")
            
            original_mod_dir = EDITED_DIR
            MOD_REPACK_path = ANLAISH_DIR / "MOD_REPACK"
            final_repack_dir = MOD_REPACK_path / "RESULT"
            
            if not MOD_REPACK_path.exists() or not any(os.scandir(to_long_path(MOD_REPACK_path))):
                console.print(Panel("[bold red]❌ Error: MOD_REPACK folder khali hai![/bold red]"))
                continue

            try:
                os.makedirs(to_long_path(final_repack_dir), exist_ok=True)
                EDITED_DIR = MOD_REPACK_path
                TencentPakFile.MODIFIED_DIR = MOD_REPACK_path
                
                base_org = Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR
                pak_files = list_paks_in_folder(base_org)
                selected = auto_detect_repack_candidates(pak_files, MOD_REPACK_path)
                
                if not selected:
                    console.print("[yellow]⚠️ MOD_REPACK ke assets ke liye koi matching OBB nahi mila.[/yellow]")
                else:
                    for pak_path in selected:
                        repacked_copy = final_repack_dir / pak_path.name
                        if repacked_copy.exists(): 
                            repacked_copy.unlink()
                            
                        shutil.copy2(to_long_path(pak_path), to_long_path(repacked_copy))
                        
                        console.print(f"[cyan]📦 Repacking:[/] {pak_path.name}")
                        pak = TencentPakFile(pak_path)
                        with open_long(repacked_copy, 'r+b') as fh:
                            pak.repack_inplace_from_modified_dir(fh)
                        
                        console.print(f"[bold green]✔ Saved in RESULT folder:[/] {repacked_copy.resolve()}")

                EDITED_DIR = original_mod_dir
                console.print(f"\n[bold green]✅ PRO REPACK COMPLETE! Pak file 'MOD_REPACK/RESULT' me save ho gayi hai.[/bold green]")
            except Exception as e:
                EDITED_DIR = original_mod_dir
                console.print(f"[red]Repack Error: {e}[/red]")

            Prompt.ask("\nPress Enter to continue...")

        elif pro_choice == "0":
            break

@security_guard
def run_obbzip_tool():
    
    import os, sys, subprocess, shutil, zipfile
    from pathlib import Path
    import struct
    import tempfile
    import zlib
    import hashlib
    from dataclasses import dataclass
    from functools import lru_cache
    from typing import List, Optional
    import itertools as it
    import math
    from pathlib import PurePath
    from Crypto.Cipher import AES
    from Crypto.Cipher.AES import MODE_CBC
    from Crypto.Hash import SHA1
    from Crypto.Util.Padding import unpad, pad
    from zstandard import ZstdDecompressor, ZstdCompressor, ZstdCompressionDict, DICT_TYPE_AUTO
    from rich.box import ROUNDED
    from rich.align import Align
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.prompt import Prompt
    
    
    try:
        import gmalg
        from gmalg import SM4, ZUC
    except ImportError:
        print('gmalg not found, installing...')
        subprocess.run([sys.executable, '-m', 'pip', 'install', 'gmalg'], check=True)
        import gmalg
        from gmalg import SM4, ZUC
    
    console = Console()
    
    global SM4_SECRET_NEW
    
    KGF_BASE = Path(BASE_DIR_NAME)
    
    PAK_BASE = KGF_BASE / 'Obb-Tools'
    EDITED_FILES_DIR = PAK_BASE / 'Edited-Obb-Files'
    REPACKED_PAK_DIR = PAK_BASE / 'Repacked-Pak'
    
    OBB_BASE = KGF_BASE / 'Obb-Tools'
    ORIGINAL_OBB = OBB_BASE / 'Original-Obb'
    UNPACKED_OBB = OBB_BASE / 'Unpacked-Obb'
    REPACKED_OBB = OBB_BASE / 'Repacked-Obb'
    INPUT_FILE = UNPACKED_OBB / 'ShadowTrackerExtra' / 'Content' / 'Paks'
    
    EXES_DIR = KGF_BASE / 'EXES'
    
    def set_executable_permissions():
        if os.name == 'nt':
            return None
        if not EXES_DIR.exists():
            return None
        for item in EXES_DIR.iterdir():
            if item.is_file():
                try:
                    item.chmod(item.stat().st_mode | 0o111)
                except Exception:
                    _ = False
    
    def ensure_dirs():
        dirs_list = [
            EDITED_FILES_DIR, REPACKED_PAK_DIR, EXES_DIR, 
            ORIGINAL_OBB, UNPACKED_OBB, REPACKED_OBB, INPUT_FILE
        ]
        for d in dirs_list:
            if not d.exists():
                d.mkdir(parents=True, exist_ok=True)
        set_executable_permissions()
    
    ensure_dirs()

    _K = b'\x11!6GFW\xa7\x8d\x9d\x84\x90\xd8\xab\x00\x8c5&\x1a\xf7\xe4X\x05\xb8\xb3\x15\x07\xd0,\x1e\x8f\xf6\xc8'
    
    def xor_game_crypt(data: bytes) -> bytes:
        return bytes(b ^ _K[i % len(_K)] for i, b in enumerate(data))
    
    def ensure_sm4_secrets() -> bool:
        return SM4_SECRET_NEW is not None and len(SM4_SECRET_NEW) > 0

    ZUC_KEY = bytes.fromhex('01010101010101010101010101010101')
    ZUC_IV = bytes.fromhex('FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF')
    RSA_MOD_1 = bytes.fromhex('CBE8B9F2504050EF9831B719E9A6249A6D238505ADE909BDE78C180DED6072A0C3347B8AF4780E1F212D952D82D4BF7F233C1ECA499E1F9D9A85B4FAD759F54BABC1666C5DE411EA9E4B2374425DD6C6F54333BBC8F2610FE6063E4D0D6C21A671A8F7C3740555E5DC06D4E1691C456DB4116C0C012BF7B206E8311AAAEC689952BF804EF638F09D5822B4117B114208F14DEB459E80CB770E5B0D7978E21F5E6CED4999D3583108221A7AB28B960277ADB5690A332784019D9C195BE4EA9EA0A09459010F236465DE0D59C3EF7324E954E1118D93EE19F299760C2CDB963CE87973EA5ECC9BBE81C27D4C7C8572AC07E9BCEAC9BD72AB7A56A3C0AD736ABCE4')
    RSA_MOD_2 = bytes.fromhex('7F58E8A39A4DA4E87357DDD650EAA16D3B5CE95B213D1030A662566444796A78A84AE9AC3DBFFDE7F41094896696835DAF13B89E6EC2B84963B1B1BAF7151DA245C3FBFAE2A6AE18B2684D03F9229DE2C91440F2A3A3BCDE1E5680C16722A88039C73560D5D43F4B6562C2EEA5B1D926D86B51108A2643C70FB74D6442CE3A08339B8FD8F660AE88129B7AB8C46F2FA58124485CCCB1E987B05A6DA65A01858ED3F89905449AE42BB07290FCB9994BF22E26610BCABB9804783A3B9587917F3D97316EDDA15C5E13F79066407B55A93B291B68A4AC42A98D6E35FED84B14A792D154E62028DDAD20FC301951E5924BE9AD62FB719DD94CC30CAB871BEC4377A8')
    SIMPLE1_DECRYPT_KEY = 121
    SIMPLE2_DECRYPT_KEY = bytes.fromhex('E55B4ED1')
    SIMPLE2_BLOCK_SIZE = 16
    EM_SIMPLE1 = 1
    EM_SIMPLE2 = 16
    EM_SM4_2 = 2
    EM_SM4_4 = 4
    EM_SM4_NEW_BASE = 31
    EM_SM4_NEW_MASK = ~EM_SM4_NEW_BASE
    EM_UNKNOWN_17 = 17
    CM_NONE = 0
    CM_ZLIB = 1
    CM_ZSTD = 6
    CM_ZSTD_DICT = 8
    CM_MASK = 15

    _S_BOX = bytes([0x34,0x66,0x25,0x74,0x89,0x78,0xE4,0xA9,0x5A,0x41,0xBC,0x7A,0xD6,0x16,0x21,0x23,0x4D,0x61,0xDA,0x94,0x9B,0xDF,0x13,0x3C,0x69,0x3A,0x31,0x0A,0x5F,0xD7,0x99,0x95,0xF1,0xAE,0x72,0x3D,0x07,0x60,0x24,0xB6,0x98,0xEE,0xC4,0xA2,0x2D,0x88,0xDD,0x8D,0x04,0xEA,0xBB,0x11,0xCA,0x3E,0x5D,0xA1,0xF6,0x3F,0xB0,0x97,0x80,0x47,0x2B,0xA6,0xE6,0xF7,0xD9,0xB1,0x59,0xC0,0x7C,0xBE,0x54,0x28,0xB7,0x7E,0x4F,0xF8,0x43,0x6E,0xA0,0x50,0x0E,0xF5,0x90,0xB8,0xFB,0xA3,0x7B,0x62,0x19,0x46,0x03,0x2A,0xB9,0x8F,0x9F,0x77,0xB4,0x5B,0x83,0x87,0x08,0xEB,0xE2,0x1E,0x42,0xF0,0x0F,0xE8,0x71,0x6A,0x75,0xAD,0x55,0x1F,0xB5,0xAB,0x33,0xFA,0x7F,0x15,0xBD,0x85,0xD8,0x06,0x68,0xB3,0x52,0x30,0x48,0x0B,0x00,0xED,0xEF,0xB2,0x57,0x8E,0xE7,0x6C,0xD5,0xE5,0x2E,0x53,0x82,0x05,0xF9,0x81,0xF4,0x56,0xBF,0x8C,0x4B,0xE3,0xDB,0x4A,0x91,0x4C,0x2C,0xD3,0x40,0x29,0x4E,0x20,0x14,0x36,0x79,0x09,0x6F,0xD1,0x37,0xE0,0x39,0x0C,0x8A,0x92,0x38,0x12,0x35,0x6D,0xE1,0xFD,0x93,0x9A,0x17,0xD4,0xC9,0x9C,0x6B,0x84,0x26,0x9D,0xAF,0x76,0xC1,0x9E,0xD0,0x96,0xC5,0xCB,0xE9,0x73,0x49,0xD2,0xCD,0x64,0xC3,0xC7,0x01,0x7D,0xF3,0xAC,0xFC,0xDE,0xA4,0x44,0x32,0x1B,0xC2,0xBA,0x1C,0x02,0xC6,0x27,0x45,0x8B,0xF2,0x18,0xA7,0x10,0x51,0x1D,0xC8,0xCF,0x63,0xFF,0x2F,0x0D,0x58,0xCE,0x65,0xA5,0xDC,0x1A,0x3B,0x86,0xFE,0x22,0x5C,0xA8,0x5E,0x67,0xAA,0xEC,0x70,0xCC])

    _FK = [0x46970E9C, 0x4BC0685E, 0x59056186, 0xBCA2491E]

    _CK = [0x000EB92B, 0x3A0AE783, 0x9E3B5C67, 0xADDBDABF, 0x7B7484CB, 0x49156C63, 0xC79AB5E7, 0x79EC9CFF,
           0x1725BEAB, 0x2FB89CA3, 0x24808AD7, 0xDDD28B1F, 0x4740DA4B, 0xBBC3EA73, 0x247B30E7, 0x91BE385F,
           0x0401248B, 0x45FCD3A3, 0x530B4CE7, 0xC68DD35F, 0xE3D16C2B, 0x4F698C13, 0x6B92C747, 0x769EFB1F,
           0x4C73BE9B, 0xC942B193, 0xAD80D827, 0x372FB33F, 0x13CB6AAB, 0x2BDC0AA3, 0x17A4A247, 0xD5E96CAF]

    def ROL32(x, n):
        return ((x << n) & 0xFFFFFFFF) | (x >> (32 - n))

    def _BS(X):
        return (_S_BOX[(X >> 24) & 0xFF] << 24 |
                _S_BOX[(X >> 16) & 0xFF] << 16 |
                _S_BOX[(X >> 8) & 0xFF] << 8 |
                _S_BOX[X & 0xFF])

    def _T0(X):
        X = _BS(X)
        return X ^ ROL32(X, 2) ^ ROL32(X, 10) ^ ROL32(X, 18) ^ ROL32(X, 24)

    def _T1(X):
        X = _BS(X)
        return X ^ ROL32(X, 13) ^ ROL32(X, 23)

    def _key_expand(key: bytes) -> List[int]:
        rkey = [0] * 32
        K0 = int.from_bytes(key[0:4], 'big') ^ _FK[0]
        K1 = int.from_bytes(key[4:8], 'big') ^ _FK[1]
        K2 = int.from_bytes(key[8:12], 'big') ^ _FK[2]
        K3 = int.from_bytes(key[12:16], 'big') ^ _FK[3]
        for i in range(0, 32, 4):
            K0 = K0 ^ _T1(K1 ^ K2 ^ K3 ^ _CK[i])
            rkey[i] = K0
            K1 = K1 ^ _T1(K2 ^ K3 ^ K0 ^ _CK[i + 1])
            rkey[i + 1] = K1
            K2 = K2 ^ _T1(K3 ^ K0 ^ K1 ^ _CK[i + 2])
            rkey[i + 2] = K2
            K3 = K3 ^ _T1(K0 ^ K1 ^ K2 ^ _CK[i + 3])
            rkey[i + 3] = K3
        return rkey

    class SM4:
        _rkey: List[int]
        
        def __init__(self, key: bytes):
            self._rkey = _key_expand(key)
        
        def encrypt(self, block: bytes) -> bytes:
            RK = self._rkey
            X0 = int.from_bytes(block[0:4], 'big')
            X1 = int.from_bytes(block[4:8], 'big')
            X2 = int.from_bytes(block[8:12], 'big')
            X3 = int.from_bytes(block[12:16], 'big')
            for i in range(0, 32, 4):
                X0 = X0 ^ _T0(X1 ^ X2 ^ X3 ^ RK[i])
                X1 = X1 ^ _T0(X2 ^ X3 ^ X0 ^ RK[i + 1])
                X2 = X2 ^ _T0(X3 ^ X0 ^ X1 ^ RK[i + 2])
                X3 = X3 ^ _T0(X0 ^ X1 ^ X2 ^ RK[i + 3])
            return (X3.to_bytes(4, 'big') + X2.to_bytes(4, 'big') +
                    X1.to_bytes(4, 'big') + X0.to_bytes(4, 'big'))
        
        def decrypt(self, block: bytes) -> bytes:
            RK = self._rkey
            X0 = int.from_bytes(block[0:4], 'big')
            X1 = int.from_bytes(block[4:8], 'big')
            X2 = int.from_bytes(block[8:12], 'big')
            X3 = int.from_bytes(block[12:16], 'big')
            for i in range(0, 32, 4):
                X0 = X0 ^ _T0(X1 ^ X2 ^ X3 ^ RK[31 - i])
                X1 = X1 ^ _T0(X2 ^ X3 ^ X0 ^ RK[30 - i])
                X2 = X2 ^ _T0(X3 ^ X0 ^ X1 ^ RK[29 - i])
                X3 = X3 ^ _T0(X0 ^ X1 ^ X2 ^ RK[28 - i])
            return (X3.to_bytes(4, 'big') + X2.to_bytes(4, 'big') +
                    X1.to_bytes(4, 'big') + X0.to_bytes(4, 'big'))

    class Misc:
        @staticmethod
        def pad_to_n(data: bytes, n: int) -> bytes:
            padding = n - (len(data) % n)
            if padding == n:
                return data
            return data + b'\x00' * padding
        
        @staticmethod
        def align_up(x: int, n: int) -> int:
            return ((x + n - 1) // n) * n

    class Reader_pak:
        _buffer: bytes
        _cursor: int
        
        def __init__(self, buffer: bytes, cursor: int = 0):
            self._buffer = buffer
            self._cursor = cursor
        
        def u1(self, move_cursor: bool = True) -> int:
            return self.unpack('B', move_cursor=move_cursor)[0]
        
        def u4(self, move_cursor: bool = True) -> int:
            return self.unpack('<I', move_cursor=move_cursor)[0]
        
        def u8(self, move_cursor: bool = True) -> int:
            return self.unpack('<Q', move_cursor=move_cursor)[0]
        
        def i1(self, move_cursor: bool = True) -> int:
            return self.unpack('b', move_cursor=move_cursor)[0]
        
        def i4(self, move_cursor: bool = True) -> int:
            return self.unpack('<i', move_cursor=move_cursor)[0]
        
        def i8(self, move_cursor: bool = True) -> int:
            return self.unpack('<q', move_cursor=move_cursor)[0]
        
        def s(self, n: int, move_cursor: bool = True) -> bytes:
            return self.unpack(f'{n}s', move_cursor=move_cursor)[0]
        
        def unpack(self, f: str, offset: int = 0, move_cursor: bool = True):
            x = struct.unpack_from(f, self._buffer, self._cursor + offset)
            if move_cursor:
                self._cursor += struct.calcsize(f)
            return x
        
        def string(self, move_cursor: bool = True) -> str:
            length = self.i4(move_cursor=move_cursor)
            if length == 0:
                return ''
            offset = 0 if move_cursor else 4
            return self.unpack(f'{length}s', offset=offset, move_cursor=move_cursor)[0].rstrip(b'\x00').decode()

    def serialize_string(s: str) -> bytes:
        if not s:
            return struct.pack('<i', 0)
        b = s.encode('utf-8')
        return struct.pack('<i', len(b) + 1) + b + b'\x00'

    class PakIndexWriter:
        data: bytearray
        
        def __init__(self):
            self.data = bytearray()
        
        def write_bytes(self, b: bytes):
            self.data.extend(b)
        
        def write_u8(self, v: int):
            self.data.extend(struct.pack('<Q', v))
        
        def write_u4(self, v: int):
            self.data.extend(struct.pack('<I', v))
        
        def write_u1(self, v: int):
            self.data.extend(struct.pack('<B', v))
        
        def write_string(self, s: str):
            self.write_bytes(serialize_string(s))

    class PakInfo:
        index_encrypted: bool
        index_hash: bytes
        index_offset: int
        index_size: int
        magic: int
        version: int
        
        def __init__(self, buffer: bytes, keystream: list):
            def decrypt_index_encrypted(x: int) -> int:
                return (x ^ keystream[3]) & 0xFF
            
            def decrypt_magic(x: int) -> int:
                return x ^ keystream[2]
            
            def decrypt_index_hash(x: bytes) -> bytes:
                key = struct.pack('<5I', *keystream[4:9])
                return bytes(a ^ b for a, b in zip(x, key))
            
            def decrypt_index_size(x: int) -> int:
                return x ^ ((keystream[10] << 32) | keystream[11])
            
            def decrypt_index_offset(x: int) -> int:
                return x ^ ((keystream[0] << 32) | keystream[1])
            
            reader = Reader_pak(buffer[-PakInfo._mem_size(-1):])
            self.index_encrypted = decrypt_index_encrypted(reader.u1()) == 1
            self.magic = decrypt_magic(reader.u4())
            self.version = reader.u4()
            self.index_hash = decrypt_index_hash(reader.s(20)) if self.version >= 6 else bytes()
            self.index_size = decrypt_index_size(reader.u8())
            self.index_offset = decrypt_index_offset(reader.u8())
            if self.version <= 3:
                self.index_encrypted = False
        
        @staticmethod
        def _mem_size(_) -> int:
            return 45

    class TencentPakInfo(PakInfo):
        unk1: bytes
        packed_key: bytes
        packed_iv: bytes
        packed_index_hash: bytes
        stem_hash: int
        unk2: int
        content_org_hash: bytes
        
        def __init__(self, buffer: bytes, keystream: list):
            def decrypt_unk(x: bytes) -> bytes:
                key = struct.pack('<8I', *keystream[7:15])
                return bytes(a ^ b for a, b in zip(x, key))
            
            def decrypt_stem_hash(x: int) -> int:
                return x ^ keystream[8]
            
            def decrypt_unk_hash(x: int) -> int:
                return x ^ keystream[9]
            
            super().__init__(buffer, keystream)
            footer_size = TencentPakInfo._mem_size(self.version)
            reader = Reader_pak(buffer[-footer_size:])
            self.unk1 = decrypt_unk(reader.s(32)) if self.version >= 7 else bytes()
            self.packed_key = reader.s(256) if self.version >= 8 else bytes()
            self.packed_iv = reader.s(256) if self.version >= 8 else bytes()
            self.packed_index_hash = reader.s(256) if self.version >= 8 else bytes()
            self.stem_hash = decrypt_stem_hash(reader.u4()) if self.version >= 9 else 0
            self.unk2 = decrypt_unk_hash(reader.u4()) if self.version >= 9 else 0
            self.content_org_hash = reader.s(20) if self.version >= 12 else bytes()
        
        @staticmethod
        def _mem_size(version: int) -> int:
            return (PakInfo._mem_size(version) +
                    (32 if version >= 7 else 0) +
                    (768 if version >= 8 else 0) +
                    (8 if version >= 9 else 0) +
                    (20 if version >= 12 else 0))

    class PakCompressedBlock:
        start: int
        end: int
        
        def __init__(self, reader: Reader_pak = None, start: int = 0, end: int = 0):
            if reader is not None:
                self.start = reader.u8()
                self.end = reader.u8()
            else:
                self.start = start
                self.end = end
        
        def write(self, writer: PakIndexWriter):
            writer.write_u8(self.start)
            writer.write_u8(self.end)

    @dataclass
    class TencentPakEntry:
        content_hash: bytes = b'\x00' * 20
        offset: int = 0
        uncompressed_size: int = 0
        compression_method: int = 0
        size: int = 0
        unk1: int = 0
        unk2: bytes = b'\x00' * 20
        compressed_blocks: List[PakCompressedBlock] = None
        compression_block_size: int = 0
        encrypted: bool = False
        encryption_method: int = 0
        unk3: int = 0
        
        def __post_init__(self):
            if self.compressed_blocks is None:
                self.compressed_blocks = []
        
        def __init__(self, reader: Reader_pak, version: int):
            self.content_hash = reader.s(20)
            if version <= 1:
                reader.u8()
            self.offset = reader.u8()
            self.uncompressed_size = reader.u8()
            self.compression_method = reader.u4() & CM_MASK
            self.size = reader.u8()
            self.unk1 = reader.u1() if version >= 5 else 0
            self.unk2 = reader.s(20) if version >= 5 else b'\x00' * 20
            block_count = 0
            if self.compression_method != 0 and version >= 3:
                block_count = reader.u4()
                if block_count > 10000:
                    block_count = 0
                self.compressed_blocks = [PakCompressedBlock(reader) for _ in range(block_count)]
            else:
                self.compressed_blocks = []
            self.compression_block_size = reader.u4() if version >= 4 else 0
            self.encrypted = reader.u1() == 1 if version >= 4 else False
            self.encryption_method = reader.u4() if version >= 12 else 0
            self.unk3 = reader.u4() if version >= 14 else 0
        
        def write(self, writer: PakIndexWriter, version: int):
            writer.write_bytes(self.content_hash)
            if version <= 1:
                writer.write_u8(0)
            writer.write_u8(self.offset)
            writer.write_u8(self.uncompressed_size)
            writer.write_u4(self.compression_method)
            writer.write_u8(self.size)
            if version >= 5:
                writer.write_u1(self.unk1)
                writer.write_bytes(self.unk2)
            if self.compression_method != 0 and version >= 3:
                writer.write_u4(len(self.compressed_blocks))
                for block in self.compressed_blocks:
                    block.write(writer)
            if version >= 4:
                writer.write_u4(self.compression_block_size)
                writer.write_u1(1 if self.encrypted else 0)
            if version >= 12:
                writer.write_u4(self.encryption_method)
            if version >= 14:
                writer.write_u4(self.unk3)

    class PakCrypto:
        
        class _LCG:
            state: int
            
            def __init__(self, seed: int):
                self.state = seed
            
            def next(self) -> int:
                MASK_32 = 0xFFFFFFFF
                MSB_1 = 1 << 31
                
                def wrap(x):
                    x &= MASK_32
                    return x if not (x & MSB_1) else ((x + MSB_1) & MASK_32) - MSB_1
                
                x1 = wrap(0x41C64E6D * self.state)
                self.state = wrap(x1 + 12345)
                x2 = wrap(x1 + 0x13038) if self.state < 0 else self.state
                return ((x2 >> 16) & MASK_32) % 0x7FFF
        
        @staticmethod
        def zuc_keystream() -> list:
            zuc = gmalg.ZUC(ZUC_KEY, ZUC_IV)
            return [struct.unpack('>I', zuc.generate())[0] for _ in range(16)]
        
        @staticmethod
        def _xorxor(buffer: bytes, x: bytes) -> bytes:
            return bytes(buffer[i] ^ x[i % len(x)] for i in range(len(buffer)))
        
        @staticmethod
        def _hashhash(buffer: bytes, n: int) -> bytes:
            result = bytes()
            for _ in range(math.ceil(n / SHA1.digest_size)):
                result += SHA1.new(buffer).digest()
            if len(result) >= n:
                result = result[:n]
            else:
                result += b'\x00' * (n - len(result))
            return result
        
        @staticmethod
        def _meowmeow(buffer: bytes) -> bytes:
            def unpad(x):
                skip = 1 + next(i for i in range(len(x)) if x[i] != 0)
                return x[skip:]
            
            if len(buffer) < 43:
                return bytes()
            x1 = buffer[1:SHA1.digest_size + 1]
            x2 = buffer[SHA1.digest_size + 1:]
            x1 = PakCrypto._xorxor(x1, PakCrypto._hashhash(x2, len(x1)))
            x2 = PakCrypto._xorxor(x2, PakCrypto._hashhash(x1, len(x2)))
            m, part1 = x2[SHA1.digest_size:], x2[:SHA1.digest_size]
            if part1 != SHA1.new(b'\x00' * SHA1.digest_size).digest():
                return bytes()
            return unpad(m)
        
        @staticmethod
        def rsa_extract(signature: bytes, modulus: bytes) -> bytes:
            c = int.from_bytes(signature, 'little')
            n = int.from_bytes(modulus, 'little')
            m = pow(c, 0x10001, n).to_bytes(256, 'little').rstrip(b'\x00')
            return PakCrypto._meowmeow(Misc.pad_to_n(m, 4))
        
        @staticmethod
        def _encrypt_simple1(pt: bytes) -> bytes:
            return bytes(x ^ SIMPLE1_DECRYPT_KEY for x in pt)
        
        @staticmethod
        def _decrypt_simple1(ct: bytes) -> bytes:
            return bytes(x ^ SIMPLE1_DECRYPT_KEY for x in ct)
        
        @staticmethod
        def _encrypt_simple2(pt: bytes) -> bytes:
            class RollingKey:
                _value: int
                def __init__(self, iv: int):
                    self._value = iv
                def update(self, x: int) -> int:
                    orig = self._value
                    self._value = x
                    return orig ^ x
            
            initial_key = struct.unpack('<I', SIMPLE2_DECRYPT_KEY)[0]
            rk = RollingKey(initial_key)
            ciphertext = (struct.pack('<I', rk.update(x)) for x in struct.unpack(f'<{len(pt) // 4}I', pt))
            return bytes(it.chain.from_iterable(ciphertext))
        
        @staticmethod
        def _decrypt_simple2(ct: bytes) -> bytes:
            class RollingKey:
                _value: int
                def __init__(self, iv: int):
                    self._value = iv
                def update(self, x: int) -> int:
                    self._value ^= x
                    return self._value
            
            initial_key = struct.unpack('<I', SIMPLE2_DECRYPT_KEY)[0]
            rk = RollingKey(initial_key)
            plaintext = (struct.pack('<I', rk.update(x)) for x in struct.unpack(f'<{len(ct) // 4}I', ct))
            return bytes(it.chain.from_iterable(plaintext))
        
        @staticmethod
        @lru_cache(maxsize=33)
        def _derive_sm4_key(file_path: PurePath, encryption_method: int) -> bytes:
            part1 = file_path.stem.lower()
            if encryption_method == EM_SM4_2:
                secret = SM4_SECRET_2
            elif encryption_method == EM_SM4_4:
                secret = SM4_SECRET_4
            else:
                index = (encryption_method - EM_SM4_NEW_BASE) % len(SM4_SECRET_NEW)
                secret = f'{SM4_SECRET_NEW[index]}{encryption_method}'
            return SHA1.new(str(part1 + secret).encode()).digest()[:16]
        
        @staticmethod
        @lru_cache(maxsize=33)
        def _sm4_context_for_key(key: bytes) -> SM4:
            return SM4(key)
        
        @staticmethod
        def _encrypt_sm4(plaintext: bytes, file_path: PurePath, encryption_method: int) -> bytes:
            padded = pad(plaintext, 16)
            key = PakCrypto._derive_sm4_key(file_path, encryption_method)
            sm4 = PakCrypto._sm4_context_for_key(key)
            return b''.join(sm4.encrypt(padded[i:i + 16]) for i in range(0, len(padded), 16))
        
        @staticmethod
        def _decrypt_sm4(ciphertext: bytes, file_path: PurePath, encryption_method: int) -> bytes:
            key = PakCrypto._derive_sm4_key(file_path, encryption_method)
            sm4 = PakCrypto._sm4_context_for_key(key)
            return b''.join(sm4.decrypt(ciphertext[i:i + 16]) for i in range(0, len(ciphertext), 16))
        
        @staticmethod
        def decrypt_index(ciphertext: bytes, pak_info: TencentPakInfo) -> bytes:
            if pak_info.version > 7:
                key = PakCrypto.rsa_extract(pak_info.packed_key, RSA_MOD_1)
                iv = PakCrypto.rsa_extract(pak_info.packed_iv, RSA_MOD_1)
                assert len(key) == 32 and len(iv) == 32
                aes = AES.new(key, MODE_CBC, iv[:16])
                return unpad(aes.decrypt(ciphertext), AES.block_size)
            return bytes(PakCrypto._decrypt_simple1(ciphertext))
        
        @staticmethod
        def encrypt_index(plaintext: bytes, pak_info: TencentPakInfo) -> bytes:
            if pak_info.version > 7:
                key = PakCrypto.rsa_extract(pak_info.packed_key, RSA_MOD_1)
                iv = PakCrypto.rsa_extract(pak_info.packed_iv, RSA_MOD_1)
                assert len(key) == 32 and len(iv) == 32
                aes = AES.new(key, MODE_CBC, iv[:16])
                return aes.encrypt(pad(plaintext, AES.block_size))
            return bytes(PakCrypto._encrypt_simple1(plaintext))
        
        @staticmethod
        def _is_simple1_method(m: int) -> bool:
            return m == EM_SIMPLE1
        
        @staticmethod
        def _is_simple2_method(m: int) -> bool:
            return m == EM_SIMPLE2
        
        @staticmethod
        def _is_sm4_method(m: int) -> bool:
            return m == EM_SM4_2 or m == EM_SM4_4 or (m & EM_SM4_NEW_MASK) != 0
        
        @staticmethod
        def _is_unknown_17_method(m: int) -> bool:
            return m == EM_UNKNOWN_17
        
        @staticmethod
        def align_encrypted_content_size(n: int, method: int) -> int:
            if PakCrypto._is_simple2_method(method):
                return Misc.align_up(n, SIMPLE2_BLOCK_SIZE)
            if PakCrypto._is_sm4_method(method):
                return Misc.align_up(n, 16)
            return n
        
        @staticmethod
        def encrypt_block(plaintext: bytes, file: PurePath, method: int) -> bytes:
            if PakCrypto._is_simple1_method(method):
                return PakCrypto._encrypt_simple1(plaintext)
            if PakCrypto._is_simple2_method(method):
                return PakCrypto._encrypt_simple2(pad(plaintext, SIMPLE2_BLOCK_SIZE))
            if PakCrypto._is_sm4_method(method):
                return PakCrypto._encrypt_sm4(plaintext, file, method)
            if PakCrypto._is_unknown_17_method(method):
                return plaintext
            if method == 0:
                return plaintext
            raise AssertionError(f'Unknown encryption method: {method}')
        
        @staticmethod
        def encrypt_block_no_padding(plaintext: bytes, file: PurePath, method: int) -> bytes:
            if PakCrypto._is_simple1_method(method):
                return PakCrypto._encrypt_simple1(plaintext)
            if PakCrypto._is_simple2_method(method):
                assert len(plaintext) % 16 == 0
                return PakCrypto._encrypt_simple2(plaintext)
            if PakCrypto._is_sm4_method(method):
                assert len(plaintext) % 16 == 0
                key = PakCrypto._derive_sm4_key(file, method)
                sm4 = PakCrypto._sm4_context_for_key(key)
                return b''.join(sm4.encrypt(plaintext[i:i + 16]) for i in range(0, len(plaintext), 16))
            if PakCrypto._is_unknown_17_method(method):
                return plaintext
            if method == 0:
                return plaintext
            raise AssertionError(f'Unknown encryption method: {method}')
        
        @staticmethod
        def decrypt_block(ciphertext: bytes, file: PurePath, method: int) -> bytes:
            if PakCrypto._is_simple1_method(method):
                return PakCrypto._decrypt_simple1(ciphertext)
            if PakCrypto._is_simple2_method(method):
                return PakCrypto._decrypt_simple2(ciphertext)
            if PakCrypto._is_sm4_method(method):
                return PakCrypto._decrypt_sm4(ciphertext, file, method)
            if PakCrypto._is_unknown_17_method(method):
                return ciphertext
            if method == 0:
                return ciphertext
            raise AssertionError(f'Unknown encryption method: {method}')
        
        @staticmethod
        @lru_cache(maxsize=33)
        def generate_block_indices(n: int, method: int) -> list:
            if n <= 0: return []
            if not PakCrypto._is_sm4_method(method):
                return list(range(n))
            perm = []
            lcg = PakCrypto._LCG(n)
            while len(perm) != n:
                x = lcg.next() % n
                if x not in perm:
                    perm.append(x)
            inv = [0] * len(perm)
            for i, x in enumerate(perm):
                inv[x] = i
            return inv

    class CompressionFinder:
        ZLIB_LEVELS_TO_TRY = list(range(9, 0, -1))
        ZSTD_LEVELS_TO_TRY = list(range(22, 0, -1)) + list(range(-1, -8, -1))
        
        @staticmethod
        def find_best_level_and_compress(uncompressed_chunk: bytes,
                                         original_compressed_size: int,
                                         dict_data: Optional[bytes],
                                         compression_method: int):
            if compression_method == CM_ZLIB:
                level = 9
            elif compression_method in (CM_ZSTD, CM_ZSTD_DICT):
                level = 22
            else:
                return (None, uncompressed_chunk)
            
            compressed_data = PakCompression.compress_block(
                uncompressed_chunk, dict_data, compression_method, level=level)
            return (level, compressed_data)

    class PakCompression:
        
        @staticmethod
        @lru_cache(maxsize=33)
        def _zstd_decompressor(dict_data: Optional[bytes]) -> ZstdDecompressor:
            dict_obj = ZstdCompressionDict(dict_data, DICT_TYPE_AUTO) if dict_data else None
            return ZstdDecompressor(dict_obj)
        
        @staticmethod
        @lru_cache(maxsize=128)
        def _zstd_compressor(dict_data: Optional[bytes], level: int) -> ZstdCompressor:
            dict_obj = ZstdCompressionDict(dict_data, DICT_TYPE_AUTO) if dict_data else None
            return ZstdCompressor(level=level, dict_data=dict_obj)
        
        @staticmethod
        def decompress_block(block: bytes, dict_data: Optional[bytes], compression_method: int) -> bytes:
            if compression_method == CM_ZLIB:
                return zlib.decompress(block)
            if compression_method == CM_ZSTD or compression_method == CM_ZSTD_DICT:
                if compression_method != CM_ZSTD_DICT:
                    dict_data = None
                return PakCompression._zstd_decompressor(dict_data).decompress(block)
            raise AssertionError(f'Unknown decompression method: {compression_method}')
        
        @staticmethod
        def compress_block(block: bytes, dict_data: Optional[bytes],
                           compression_method: int, level: Optional[int] = None) -> bytes:
            if compression_method == CM_ZLIB:
                use_level = level if level is not None else 9
                return zlib.compress(block, level=use_level)
            if compression_method == CM_ZSTD or compression_method == CM_ZSTD_DICT:
                use_level = level if level is not None else 22
                if compression_method != CM_ZSTD_DICT:
                    dict_data = None
                return PakCompression._zstd_compressor(dict_data, use_level).compress(block)
            raise AssertionError(f'Unknown compression method: {compression_method}')

    SM4_SECRET_2 = '>gahRZFL4r2*TByfx6#X'
    SM4_SECRET_4 = '09ea7a1d9e6528b72b48'

    class TencentPakFile:
        _file_path: PurePath
        _file_content: memoryview
        _is_od: bool
        _mount_point: PurePath
        _is_zstd_with_dict: bool
        _zstd_dict: Optional[bytes]
        _files: list
        _index: dict
        _pak_info: TencentPakInfo
        _raw_mount_point: str
        _index_dirs: list
        
        def __init__(self, file_path: PurePath, is_od: bool = False):
            self._file_path = file_path
            with open(file_path, 'rb') as f:
                self._file_content = memoryview(f.read())
            self._is_od = is_od
            self._mount_point = PurePath()
            self._is_zstd_with_dict = 'zsdic' in str(self._file_path)
            self._zstd_dict = None
            self._files = []
            self._index = {}
            self._pak_info = TencentPakInfo(self._file_content, PakCrypto.zuc_keystream())
            self._verify_stem_hash()
            self._tencent_load_index()
        
        def _verify_stem_hash(self):
            if not self._is_od and self._pak_info.version >= 9:
                expected = zlib.crc32(self._file_path.stem.encode('utf-32le'))
                if self._pak_info.stem_hash != expected:
                    self._fix_stem_hash(expected)
                    self._pak_info.stem_hash = expected
        
        def _fix_stem_hash(self, new_hash: int):
            try:
                footer_size = TencentPakInfo._mem_size(self._pak_info.version)
                footer_start = len(self._file_content) - footer_size
                offset = footer_start
                if self._pak_info.version >= 7:
                    offset += 32
                if self._pak_info.version >= 8:
                    offset += 768
                ks = PakCrypto.zuc_keystream()
                enc_hash = (new_hash ^ ks[8]) & 0xFFFFFFFF
                with open(self._file_path, 'r+b') as f:
                    f.seek(offset)
                    f.write(struct.pack('<I', enc_hash))
                data = bytearray(self._file_content)
                struct.pack_into('<I', data, offset, enc_hash)
                self._file_content = memoryview(data)
            except Exception:
                _ = False
        
        def _tencent_load_index(self):
            index_data = self._file_content[self._pak_info.index_offset:self._pak_info.index_offset + self._pak_info.index_size]
            if self._pak_info.index_encrypted:
                index_data = PakCrypto.decrypt_index(index_data, self._pak_info)
            self._load_index(index_data)
        
        def _load_index(self, index_data: bytes):
            reader = Reader_pak(index_data)
            self._raw_mount_point = reader.string()
            self._mount_point = self._construct_mount_point(self._raw_mount_point)
            num_files_in_pak = reader.u4()
            self._files = [TencentPakEntry(reader, self._pak_info.version) for _ in range(num_files_in_pak)]
            self._index_dirs = []
            
            try:
                num_dirs = reader.u8()
                for _ in range(num_dirs):
                    raw_dir_path = reader.string()
                    num_files = reader.u8()
                    dir_files = []
                    e = {}
                    for _ in range(num_files):
                        raw_file_name = reader.string()
                        file_idx = ~reader.i4()
                        entry = self._files[file_idx]
                        dir_files.append((raw_file_name, file_idx))
                        e[raw_file_name] = entry
                    self._index_dirs.append((raw_dir_path, dir_files))
                    
                    if self._is_zstd_with_dict and PurePath(raw_dir_path).name == 'zstddic':
                        assert len(e) == 1
                        self._construct_zstd_dict(list(e.values())[0])
                    else:
                        self._index[PurePath(raw_dir_path)] = e
            except struct.error:
                _ = False
        
        @staticmethod
        def _construct_mount_point(mount_point: str) -> PurePath:
            res = PurePath()
            for part in PurePath(mount_point).parts:
                if part != '..':
                    res /= part
            return res
        
        def _peek_content(self, offset: int, size: int, method: int) -> memoryview:
            size = PakCrypto.align_encrypted_content_size(size, method)
            return self._file_content[offset:offset + size]
        
        def _peek_block_content(self, block: PakCompressedBlock, method: int) -> memoryview:
            size = PakCrypto.align_encrypted_content_size(block.end - block.start, method)
            return self._file_content[block.start:block.start + size]
        
        def _construct_zstd_dict(self, dict_entry: TencentPakEntry):
            assert not self._zstd_dict and not dict_entry.encrypted and dict_entry.compression_method == CM_NONE
            reader = Reader_pak(self._peek_content(dict_entry.offset, dict_entry.size, 0))
            dict_size = reader.u8()
            reader.u4()
            assert dict_size == reader.u4()
            dict_data = reader.s(dict_size)
            self._zstd_dict = dict_data
        
        def serialize_index(self) -> bytes:
            writer = PakIndexWriter()
            writer.write_string(self._raw_mount_point)
            writer.write_u4(len(self._files))
            for entry in self._files:
                entry.write(writer, self._pak_info.version)
            writer.write_u8(len(self._index_dirs))
            for raw_dir_path, dir_files in self._index_dirs:
                writer.write_string(raw_dir_path)
                writer.write_u8(len(dir_files))
                for raw_file_name, file_idx in dir_files:
                    writer.write_string(raw_file_name)
                    writer.write_bytes(struct.pack('<i', ~file_idx))
            writer.write_u4(len(self._raw_mount_point.encode('utf-8')) + 1 if self._raw_mount_point else 0)
            return bytes(writer.data)
        
        def serialize_pak_info(self, index_offset: int, index_size: int,
                               index_hash: bytes, keystream: list) -> bytes:
            val_index_encrypted = 1 if self._pak_info.index_encrypted else 0
            enc_index_encrypted = (val_index_encrypted ^ keystream[3]) & 0xFF
            enc_magic = self._pak_info.magic ^ keystream[2]
            val_version = self._pak_info.version
            
            if val_version >= 6:
                key = struct.pack('<5I', *keystream[4:9])
                enc_index_hash = bytes(a ^ b for a, b in zip(index_hash, key))
            else:
                enc_index_hash = b'\x00' * 20
            
            enc_index_size = index_size ^ ((keystream[10] << 32) | keystream[11])
            enc_index_offset = index_offset ^ ((keystream[0] << 32) | keystream[1])
            
            return struct.pack('<BII20sQQ', enc_index_encrypted, enc_magic,
                              val_version, enc_index_hash, enc_index_size, enc_index_offset)
        
        def serialize_tencent_pak_info(self, index_offset: int, index_size: int,
                                        index_hash: bytes, keystream: list) -> bytes:
            data = bytearray()
            
            if self._pak_info.version >= 7:
                key = struct.pack('<8I', *keystream[7:15])
                enc_unk1 = bytes(a ^ b for a, b in zip(self._pak_info.unk1, key))
                data.extend(enc_unk1)
            
            if self._pak_info.version >= 8:
                data.extend(self._pak_info.packed_key)
                data.extend(self._pak_info.packed_iv)
                data.extend(self._pak_info.packed_index_hash)
            
            if self._pak_info.version >= 9:
                enc_stem_hash = (self._pak_info.stem_hash ^ keystream[8]) if hasattr(self._pak_info, 'stem_hash') and self._pak_info.stem_hash is not None else self._pak_info.magic ^ keystream[8]
                data.extend(struct.pack('<I', enc_stem_hash))
                enc_unk2 = self._pak_info.unk2 ^ keystream[9]
                data.extend(struct.pack('<I', enc_unk2))
            
            if self._pak_info.version >= 12:
                data.extend(self._pak_info.content_org_hash)
            
            pak_info_bytes = self.serialize_pak_info(index_offset, index_size, index_hash, keystream)
            data.extend(pak_info_bytes)
            return bytes(data)
        
        def _write_to_disk(self, file_path: Path, entry: TencentPakEntry):
            if PakCrypto._is_unknown_17_method(entry.encryption_method):
                raise Exception('UNKNOWN_17 encryption method')
            
            with open(file_path, 'wb') as f:
                if entry.compression_method == CM_NONE:
                    data = self._peek_content(entry.offset, entry.size, entry.encryption_method)
                    if entry.encrypted:
                        data = PakCrypto.decrypt_block(bytes(data), PurePath(file_path), entry.encryption_method)
                    f.write(data[:entry.size])
                else:
                    dec_data = bytearray()
                    for x in PakCrypto.generate_block_indices(len(entry.compressed_blocks), entry.encryption_method):
                        data = self._peek_block_content(entry.compressed_blocks[x], entry.encryption_method)
                        if entry.encrypted:
                            data = PakCrypto.decrypt_block(bytes(data), PurePath(file_path), entry.encryption_method)
                        if not data:
                            continue
                        data = data[:entry.compressed_blocks[x].end - entry.compressed_blocks[x].start]
                        dec_data.extend(PakCompression.decompress_block(bytes(data), self._zstd_dict, entry.compression_method))
                    f.write(bytes(dec_data)[:entry.uncompressed_size])
        
        def dump_all(self, out_path: Path):
            count = 0
            for dir_path, dir_content in self._index.items():
                for file_name, entry in dir_content.items():
                    if '\x00' in file_name or '\x00' in str(dir_path) or '?' in file_name or '*' in file_name or '..' in str(dir_path):
                        continue
                    target_dir = out_path / dir_path
                    target_dir.mkdir(parents=True, exist_ok=True)
                    target = target_dir / file_name
                    self._write_to_disk(target, entry)
                    count += 1
            
            if count == 0:
                console.print(Panel('[yellow]No files found in this PAK.[/yellow]', title='No Results', style='yellow'))
                return None
            console.print(Panel(f'[green]Extracted {count} file(s) to {out_path}[/green]',
                               title='Unpack Complete', style='green'))
        
        def repack(self, source_dir: Path, target_pak: Path):
            console.print(Panel(f'[bold cyan]INITIALIZING: {target_pak.name}[/bold cyan]',
                               title='Initialization', style='cyan'))
            
            entry_to_path = {}
            for dir_path, dir_content in self._index.items():
                for file_name, entry in dir_content.items():
                    entry_to_path[id(entry)] = (dir_path, file_name)
            
            has_modified_files = False
            for entry in self._files:
                if id(entry) in entry_to_path:
                    dir_path, file_name = entry_to_path[id(entry)]
                    if (source_dir / dir_path / file_name).exists():
                        has_modified_files = True
                        break
            
            if not has_modified_files:
                console.print(Panel('[yellow]NO MODIFIED FILES TO REPACK. PAK REMAINS UNCHANGED.[/yellow]',
                                   title='Repack', style='yellow'))
                return None
            
            temp_fd, temp_path = tempfile.mkstemp(suffix='.pak', dir=target_pak.parent)
            os.close(temp_fd)
            temp_pak = Path(temp_path)
            
            modified_count = 0
            
            with open(target_pak, 'rb') as old_file, open(temp_pak, 'wb') as new_file:
                current_offset = 0
                
                for idx, entry in enumerate(self._files):
                    file_name = 'unknown'
                    dir_path = ''
                    if id(entry) in entry_to_path:
                        dir_path, file_name = entry_to_path[id(entry)]
                    
                    modified_file_path = source_dir / dir_path / file_name
                    
                    if modified_file_path.exists():
                        with open(modified_file_path, 'rb') as f_modified:
                            modified_data = f_modified.read()
                        
                        if len(modified_data) >= 4 and _K is not None:
                            if modified_data[:4] == b'\x1bLua':
                                modified_data = xor_game_crypt(modified_data)
                        
                        block_size = entry.compression_block_size
                        if block_size <= 0:
                            block_size = 65536
                        
                        orig_enc_method = entry.encryption_method
                        orig_comp_method = entry.compression_method
                        if orig_comp_method == 2 and self._zstd_dict is None:
                            orig_comp_method = 1
                            entry.compression_method = 1
                        
                        orig_encrypted = entry.encrypted
                        
                        if orig_comp_method == CM_NONE:
                            chunk = modified_data
                            if orig_encrypted:
                                pad_len = (16 - len(chunk) % 16) % 16
                                if pad_len != 16:
                                    chunk = chunk + b'\x00' * pad_len
                                data_to_write = PakCrypto.encrypt_block_no_padding(chunk, PurePath(file_name), orig_enc_method)
                            else:
                                data_to_write = chunk
                            
                            file_start_offset = current_offset
                            new_file.write(data_to_write)
                            total_written = len(chunk)
                            current_offset += len(data_to_write)
                            
                            entry.offset = file_start_offset
                            entry.uncompressed_size = len(modified_data)
                            entry.size = total_written
                            entry.compressed_blocks = []
                            entry.compression_block_size = 0
                            entry.content_hash = hashlib.sha1(data_to_write).digest()
                            entry.unk2 = hashlib.sha1(modified_data).digest()
                        else:
                            chunks = []
                            uncompressed_offset = 0
                            while uncompressed_offset < len(modified_data):
                                chunk = modified_data[uncompressed_offset:uncompressed_offset + block_size]
                                chunks.append(chunk)
                                uncompressed_offset += block_size
                            
                            n_chunks = len(chunks)
                            if n_chunks == 0:
                                n_chunks = 1
                                chunks = [b'']
                            
                            new_blocks = []
                            file_start_offset = current_offset
                            total_written = 0
                            payload_bytes = bytearray()
                            
                            for chunk_idx, chunk in enumerate(chunks):
                                orig_chunk_size = 0
                                if entry.compressed_blocks and chunk_idx < len(entry.compressed_blocks):
                                    orig_block = entry.compressed_blocks[chunk_idx]
                                    orig_chunk_size = orig_block.end - orig_block.start
                                
                                best_level, compressed_chunk = CompressionFinder.find_best_level_and_compress(
                                    chunk, orig_chunk_size, self._zstd_dict, orig_comp_method)
                                
                                if orig_encrypted:
                                    pad_len = (16 - len(compressed_chunk) % 16) % 16
                                    if pad_len != 16:
                                        compressed_chunk = compressed_chunk + b'\x00' * pad_len
                                    encrypted_chunk = PakCrypto.encrypt_block_no_padding(
                                        compressed_chunk, PurePath(file_name), orig_enc_method)
                                else:
                                    encrypted_chunk = compressed_chunk
                                
                                new_file.write(encrypted_chunk)
                                payload_bytes.extend(encrypted_chunk)
                                
                                block = PakCompressedBlock(Reader_pak(b'\x00' * 16))
                                block.start = current_offset
                                block.end = current_offset + len(compressed_chunk)
                                new_blocks.append(block)
                                
                                current_offset += len(encrypted_chunk)
                                total_written += len(encrypted_chunk)
                            
                            inv = PakCrypto.generate_block_indices(n_chunks, orig_enc_method)
                            reordered_blocks = [None] * n_chunks
                            for i, x in enumerate(inv):
                                reordered_blocks[x] = new_blocks[i]
                            
                            entry.offset = file_start_offset
                            entry.uncompressed_size = len(modified_data)
                            entry.size = total_written
                            entry.compressed_blocks = reordered_blocks
                            entry.compression_block_size = block_size
                            entry.content_hash = hashlib.sha1(payload_bytes).digest()
                            entry.unk2 = hashlib.sha1(modified_data).digest()
                        
                        modified_count += 1
                        console.print(f'[green][OK] REPACKED -> [yellow]{file_name}[/yellow]')
                    else:
                        old_file.seek(entry.offset)
                        
                        if entry.compression_method == CM_NONE:
                            copy_size = PakCrypto.align_encrypted_content_size(entry.size, entry.encryption_method)
                        elif entry.compressed_blocks:
                            last_block = entry.compressed_blocks[-1]
                            copy_size = (last_block.start - entry.offset +
                                        PakCrypto.align_encrypted_content_size(last_block.end - last_block.start, entry.encryption_method))
                        else:
                            copy_size = 0
                        
                        raw_data = old_file.read(copy_size)
                        
                        shift_amount = current_offset - entry.offset
                        entry.offset = current_offset
                        
                        for block in entry.compressed_blocks:
                            block.start += shift_amount
                            block.end += shift_amount
                        
                        new_file.write(raw_data)
                        current_offset += len(raw_data)
                
                index_data = self.serialize_index()
                index_hash = SHA1.new(index_data).digest()
                
                if self._pak_info.version > 7:
                    try:
                        aes_key = PakCrypto.rsa_extract(self._pak_info.packed_key, RSA_MOD_1)
                        aes_iv = PakCrypto.rsa_extract(self._pak_info.packed_iv, RSA_MOD_1)
                        aes_enc = AES.new(aes_key, MODE_CBC, aes_iv[:16])
                        index_data_to_write = aes_enc.encrypt(pad(index_data, AES.block_size))
                        self._pak_info.index_encrypted = True
                    except Exception:
                        index_data_to_write = index_data
                        self._pak_info.index_encrypted = False
                else:
                    index_data_to_write = bytes(PakCrypto._encrypt_simple1(index_data))
                    self._pak_info.index_encrypted = True
                
                new_index_offset = current_offset
                new_file.write(index_data_to_write)
                new_index_size = len(index_data_to_write)
                
                keystream = PakCrypto.zuc_keystream()
                self._pak_info.stem_hash = zlib.crc32(target_pak.stem.encode('utf-32le'))
                self._pak_info.index_hash = index_hash
                footer_data = self.serialize_tencent_pak_info(new_index_offset, new_index_size, index_hash, keystream)
                new_file.write(footer_data)
            
            shutil.move(temp_pak, target_pak)
            console.print(Panel(f'[bold green]Repacked PAK saved to {target_pak}[/bold green]',
                               title='Success', style='green'))

    def display_pak_files() -> List[Path]:
        paks = list(INPUT_FILE.glob('*.pak'))
        if not paks:
            console.print(Panel(f'❌ No PAK files found in {INPUT_FILE} folder', border_style='red'))
            return []
        
        table = Table(title='Select PAK File(s)', box=box.ROUNDED, header_style='bold yellow', show_lines=True)
        table.add_column('No.', style='bold green', width=12, justify='center')
        table.add_column('File Name', style='bold white', width=50)
        table.add_column('Size', style='green', width=12, justify='right')
        
        for i, p in enumerate(paks, 1):
            sz = p.stat().st_size / (1024 * 1024)
            table.add_row(str(i), p.name, f'{sz:.2f} MB')
        
        console.print(table)
        
        while True:
            try:
                choice = Prompt.ask("Select PAK files (comma-separated numbers, 'all' for all, or 0 to cancel)").strip()
                if choice.lower() == 'all':
                    return paks
                if choice == '0':
                    return []
                
                indices = [int(p.strip()) - 1 for p in choice.split(',') if p.strip()]
                selected = [paks[i] for i in indices if 0 <= i < len(paks)]
                if not selected:
                    console.print('[red]Invalid selection. Try again.[/red]')
                    continue
                return selected
            except Exception:
                console.print('[red]Invalid input. Try again.[/red]')

    def repack_pak():
        if not ensure_sm4_secrets():
            console.print('[red]❌ SM4_SECRET_NEW not available. Repack aborted.[/red]')
            input('Press Enter to continue...')
            return None
        
        paks = display_pak_files()
        if not paks:
            input('Press Enter to continue...')
            return None
        
        for pak_path in paks:
            out_pak = REPACKED_PAK_DIR / pak_path.name
            REPACKED_PAK_DIR.mkdir(parents=True, exist_ok=True)
            shutil.copy2(pak_path, out_pak)
            console.print(Panel(f'Repacking [bold]{pak_path.name}[/bold] using edited files from [bold]{EDITED_FILES_DIR}[/bold]',
                               title='Repack PAK', style='green'))
            
            try:
                pak = TencentPakFile(PurePath(pak_path))
                
                with tempfile.TemporaryDirectory() as tmpdir:
                    tmp_path = Path(tmpdir)
                    
                    if EDITED_FILES_DIR.exists():
                        edited_files = []
                        for root, _, files in os.walk(EDITED_FILES_DIR):
                            for file in files:
                                edited_files.append(Path(root) / file)
                        
                        for edited_file in edited_files:
                            file_name = edited_file.name
                            local_size = edited_file.stat().st_size
                            rel_path = edited_file.relative_to(EDITED_FILES_DIR).as_posix()
                            
                            exact_path_match = None
                            for dir_path, dir_content in pak._index.items():
                                for index_file_name, entry in dir_content.items():
                                    index_full_path = (dir_path / index_file_name).as_posix()
                                    if index_full_path.lower() == rel_path.lower():
                                        exact_path_match = (index_full_path, entry)
                                        break
                                if exact_path_match:
                                    break
                            
                            if exact_path_match:
                                selected_path, selected_entry = exact_path_match
                            else:
                                matches = []
                                for dir_path, dir_content in pak._index.items():
                                    for index_file_name, entry in dir_content.items():
                                        if index_file_name.lower() == file_name.lower():
                                            index_full_path = (dir_path / index_file_name).as_posix()
                                            matches.append((index_full_path, entry))
                                
                                if not matches:
                                    continue
                                
                                if len(matches) > 1:
                                    matches_sorted = sorted(matches, key=lambda m: abs(m[1].uncompressed_size - local_size))
                                    exact_size_found = False
                                    if (len(matches_sorted) > 0 and
                                        abs(matches_sorted[0][1].uncompressed_size - local_size) == 0 and
                                        (len(matches_sorted) == 1 or
                                         abs(matches_sorted[1][1].uncompressed_size - local_size) > 0)):
                                        selected_path, selected_entry = matches_sorted[0]
                                        exact_size_found = True
                                    else:
                                        exact_size_found = False
                                    
                                    if not exact_size_found:
                                        nearest_matches = matches_sorted[:2]
                                        console.print(Panel(
                                            f'[bold green] SELECT PATH FOR FILE [/bold green]: [bold cyan]{file_name}[/bold cyan]\n'
                                            f'Please select which path:',
                                            title='Path Selector', style='yellow'))
                                        
                                        for i, (path, entry) in enumerate(nearest_matches, 1):
                                            sz = entry.uncompressed_size
                                            console.print(f'  [bold green][{i}][/bold green] {path} (Size: {sz} bytes')
                                        
                                        choices = [str(x) for x in range(1, len(nearest_matches) + 1)]
                                        choice = Prompt.ask(
                                            f'[bold green] SELECT PATH NUMBER FOR [/bold green][bold green]{file_name}[/bold green] in {pak_path.name}',
                                            choices=choices)
                                        selected_path, selected_entry = nearest_matches[int(choice) - 1]
                                else:
                                    selected_path, selected_entry = matches[0]
                            
                            target_full = tmp_path / selected_path
                            target_full.parent.mkdir(parents=True, exist_ok=True)
                            shutil.copy2(edited_file, target_full)
                            console.print(f' [cyan] ✅ DONE-> [/cyan] [green]{file_name}[/green]')
                    
                    pak.repack(tmp_path, out_pak)
                
                console.print(Panel(f'Repacked PAK saved to {out_pak}', title='Success', style='green'))
            except Exception as e:
                console.print(Panel(f'Error: {e}', title='Error', style='red'))
        
        input('Press Enter to continue...')

    def unpack_obb():
        input_dir = ORIGINAL_OBB
        unpacked_dir = UNPACKED_OBB
        
        unpacked_dir.mkdir(parents=True, exist_ok=True)
        
        try:
            files = [f for f in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, f))]
            obb_files = [os.path.join(input_dir, f) for f in files if any(f.lower().endswith(ext) for ext in ('.obb', '.zip'))]
        except Exception as e:
            console.print(Panel(f'[red]Error reading {input_dir}: {e}[/red]', title='[red]Error[/red]', border_style='red'))
            return False
        
        if not obb_files:
            console.print(Panel(f'[red]No OBB or ZIP files found in {input_dir}[/red]', title='[red]Error[/red]', border_style='red'))
            return False
        
        success_all = True
        
        for obb_path in obb_files:
            set_permissions(obb_path)
            
            console.print(Panel(f'Unpacking [bold]{os.path.basename(obb_path)}[/bold] to [bold]{unpacked_dir}[/bold]',
                               title='Unpack OBB', style='cyan'))
            
            try:
                with zipfile.ZipFile(obb_path, 'r') as zf:
                    namelist = zf.namelist()
                    total_files = len(namelist)
                    
                    with Progress(SpinnerColumn(), TextColumn('[progress.description]{task.description}'), console=console) as progress:
                        task = progress.add_task(description=f'Extracting {os.path.basename(obb_path)}...', total=total_files)
                        
                        for file_info in zf.infolist():
                            zf.extract(file_info, unpacked_dir)
                            progress.update(task, advance=1, description=f'Extracted: {file_info.filename[:40]}...')
                
                console.print(Panel(f'[green]✅ Successfully extracted {os.path.basename(obb_path)} to {unpacked_dir}[/green]',
                                   title='Success', style='green'))
            except Exception as e:
                console.print(Panel(f'[red]Error extracting {os.path.basename(obb_path)}: {e}[/red]',
                                   title='[red]Error[/red]', border_style='red'))
                success_all = False
        
        pak_path = unpacked_dir / 'ShadowTrackerExtra' / 'Content' / 'Paks'
        if pak_path.exists():
            pak_files = list(pak_path.glob('*.pak'))
            if pak_files:
                console.print(f'[green][OK] Found {len(pak_files)} PAK files at: {pak_path}[/green]')
                for pak_file in pak_files:
                    console.print(f'  - [cyan]{pak_file.name}[/cyan]')
            else:
                console.print(f'[yellow][WARNING] No PAK files found at expected location: {pak_path}[/yellow]')
        else:
            console.print(f'[yellow][WARNING] PAK directory not found at expected location: {pak_path}[/yellow]')
        
        return success_all

    def adjust_size(repacked_obb_path: Path, original_obb_size: int):
        import struct as struct_mod
        
        repacked_obb_size = os.path.getsize(repacked_obb_path)
        
        if repacked_obb_size > original_obb_size:
            raise ValueError(f'Repacked OBB ({repacked_obb_size} bytes) is larger than original OBB ({original_obb_size} bytes).')
        
        if repacked_obb_size == original_obb_size:
            console.print(f'[green][OK] Size already matches: {original_obb_size} bytes.[/green]')
            return None
        
        bytes_to_add = original_obb_size - repacked_obb_size
        
        with open(repacked_obb_path, 'r+b') as f:
            f.seek(0, os.SEEK_END)
            file_len = f.tell()
            seek_len = min(file_len, 1024)
            f.seek(file_len - seek_len, os.SEEK_SET)
            buf = f.read(seek_len)
            
            idx = buf.rfind(b'PK\x05\x06')
            if idx == -1:
                seek_len = min(file_len, 65535)
                f.seek(file_len - seek_len, os.SEEK_SET)
                buf = f.read(seek_len)
                idx = buf.rfind(b'PK\x05\x06')
            
            if idx == -1:
                raise ValueError('Could not find ZIP End of Central Directory (EOCD) signature.')
            
            eocd_pos = file_len - len(buf) + idx
            
            f.seek(eocd_pos, os.SEEK_SET)
            eocd_data = f.read(22)
            sig, disk, disk_cd, disk_entries, total_entries, cd_size, cd_offset, comment_len = struct_mod.unpack('<IHHHHIIH', eocd_data)
            
            new_comment_len = comment_len + bytes_to_add
            if new_comment_len > 65535:
                raise ValueError(f'Required comment padding ({bytes_to_add} bytes) exceeds maximum ZIP comment length (65535). Use dummy file padding first.')
            
            f.seek(eocd_pos + 20, os.SEEK_SET)
            f.write(struct_mod.pack('<H', new_comment_len))
            
            f.seek(0, os.SEEK_END)
            f.write(b'\x00' * bytes_to_add)
        
        console.print(f'[green][OK] Resized to match original size: {original_obb_size} bytes using ZIP comment padding.[/green]')

    def set_permissions(file_path: Path):
        try:
            os.chmod(file_path, 0o755)
        except Exception:
            _ = False

    def repack_obb():
        input_dir = ORIGINAL_OBB
        repack_obb_dir = REPACKED_OBB
        repack_pak_dir = REPACKED_PAK_DIR
        unpacked_obb_dir = UNPACKED_OBB
        
        try:
            files = [f for f in os.listdir(input_dir) if os.path.isfile(os.path.join(input_dir, f))]
            obb_files = [os.path.join(input_dir, f) for f in files if any(f.lower().endswith(ext) for ext in ('.obb', '.zip'))]
        except Exception as e:
            console.print(Panel(f'[red]Error reading {input_dir}: {e}[/red]', title='[red]Error[/red]', border_style='red'))
            return False
        
        if not obb_files:
            console.print(Panel(f'[red]No OBB/ZIP files found in {input_dir}[/red]', title='[red]Error[/red]', border_style='red'))
            return False
        
        if len(obb_files) == 1:
            original_obb_path = obb_files[0]
        else:
            table = Table(title='Select Original OBB File to Repack', box=box.ROUNDED, header_style='bold yellow', show_lines=True)
            table.add_column('No.', style='bold green', width=12, justify='center')
            table.add_column('File Name', style='bold white', width=50)
            table.add_column('Size', style='green', width=12, justify='right')
            
            for i, p in enumerate(obb_files, 1):
                sz = os.path.getsize(p) / (1024 * 1024)
                table.add_row(str(i), os.path.basename(p), f'{sz:.2f} MB')
            
            console.print(table)
            
            while True:
                try:
                    choice = Prompt.ask('Enter number of OBB file to repack').strip()
                    idx = int(choice) - 1
                    if 0 <= idx < len(obb_files):
                        original_obb_path = obb_files[idx]
                        break
                    console.print('[red]Invalid selection. Try again.[/red]')
                except ValueError:
                    console.print('[red]Invalid input. Try again.[/red]')
        
        original_size = os.path.getsize(original_obb_path)
        obb_filename = os.path.basename(original_obb_path)
        
        pak_files = list(repack_pak_dir.glob('*.pak'))
        if not pak_files:
            console.print(Panel(f'[red]No PAK files found in {repack_pak_dir}[/red]', title='[red]Error[/red]', border_style='red'))
            return False
        
        table = Table(title='Select PAK File to include in OBB', box=box.ROUNDED, header_style='bold yellow', show_lines=True)
        table.add_column('No.', style='bold green', width=12, justify='center')
        table.add_column('File Name', style='bold white', width=50)
        table.add_column('Size', style='green', width=12, justify='right')
        
        for i, p in enumerate(pak_files, 1):
            sz = p.stat().st_size / (1024 * 1024)
            table.add_row(str(i), p.name, f'{sz:.2f} MB')
        
        console.print(table)
        
        while True:
            try:
                choice = Prompt.ask("Select PAK files to include (comma-separated numbers, 'all' for all, or 0 to cancel)").strip()
                if choice.lower() == 'all':
                    selected_paks = pak_files
                    break
                if choice == '0':
                    console.print('[yellow][INFO] Operation cancelled.[/yellow]')
                    return False
                
                selected_indices = [int(x.strip()) for x in choice.split(',')]
                selected_paks = [pak_files[i - 1] for i in selected_indices if 1 <= i <= len(pak_files)]
                if not selected_paks:
                    console.print('[red][ERROR] Invalid selection. Please try again.[/red]')
                    continue
                break
            except (ValueError, IndexError):
                console.print('[red][ERROR] Invalid input. Please enter numbers separated by commas.[/red]')
        
        console.print(f'[green][OK] Selected {len(selected_paks)} PAK files for repacking:[/green]')
        for pak_file in selected_paks:
            console.print(f'  - [cyan]{pak_file.name}[/cyan]')
        
        unpacked_obb_dir.mkdir(parents=True, exist_ok=True)
        repack_obb_dir.mkdir(parents=True, exist_ok=True)
        
        console.print(Panel(f'Extracting original OBB to {unpacked_obb_dir}...', title='Extracting', style='cyan'))
        
        try:
            with zipfile.ZipFile(original_obb_path, 'r') as zf:
                total_files = len(zf.namelist())
                
                with Progress(SpinnerColumn(), TextColumn('[progress.description]{task.description}'), console=console) as progress:
                    task = progress.add_task('Extracting original OBB...', total=total_files)
                    
                    for file_info in zf.infolist():
                        zf.extract(file_info, unpacked_obb_dir)
                        progress.update(task, advance=1, description=f'Extracted: {file_info.filename[:40]}...')
        except Exception as e:
            console.print(Panel(f'[red]Failed to extract original OBB: {e}[/red]', title='Error', style='red'))
            return False
        
        obb_copy_path = unpacked_obb_dir / obb_filename
        shutil.copy2(original_obb_path, obb_copy_path)
        console.print(f'[green][OK] Copied original OBB to {obb_copy_path}[/green]')
        
        pak_dest_dir = unpacked_obb_dir / 'ShadowTrackerExtra' / 'Content' / 'Paks'
        pak_dest_dir.mkdir(parents=True, exist_ok=True)
        
        for pak_src in selected_paks:
            pak_dest = pak_dest_dir / pak_src.name
            shutil.copy2(pak_src, pak_dest)
            console.print(f'[green][OK] Placed updated {pak_src.name} in OBB structure.[/green]')
        
        console.print(Panel('Creating updated OBB with new PAK files...', title='Zipping', style='cyan'))
        
        try:
            with zipfile.ZipFile(original_obb_path, 'r') as orig_zf:
                orig_infos = orig_zf.infolist()
            
            with zipfile.ZipFile(obb_copy_path, 'w', zipfile.ZIP_STORED) as zf:
                for info in orig_infos:
                    file_path = unpacked_obb_dir / info.filename
                    if not file_path.exists():
                        console.print(f'[yellow][WARNING] File {info.filename} from original OBB not found in extracted folder. Skipping.[/yellow]')
                        continue
                    
                    new_info = zipfile.ZipInfo(info.filename)
                    new_info.date_time = info.date_time
                    new_info.compress_type = zipfile.ZIP_STORED
                    new_info.external_attr = info.external_attr
                    
                    with open(file_path, 'rb') as f_in:
                        zf.writestr(new_info, f_in.read())
        except Exception as e:
            console.print(Panel(f'[red]Failed to create updated OBB: {e}[/red]', title='Error', style='red'))
            return False
        
        current_size = os.path.getsize(obb_copy_path)
        if original_size - current_size >= 256:
            dummy_data_len = original_size - current_size - 256
            console.print(f'[cyan][*] Padding OBB with dummy file of size {dummy_data_len} bytes...[/cyan]')
            
            with zipfile.ZipFile(obb_copy_path, 'a', zipfile.ZIP_STORED) as zf:
                zf.writestr('padding.bin', b'\x00' * dummy_data_len)
        
        console.print(f'[green][OK] Created updated OBB with {len(selected_paks)} PAK files preserving original file order & metadata.[/green]')
        
        final_obb_path = repack_obb_dir / obb_filename
        if final_obb_path.exists():
            final_obb_path.unlink()
        shutil.move(obb_copy_path, final_obb_path)
        
        actual_size = os.path.getsize(final_obb_path)
        bytes_to_add = original_size - actual_size
        
        try:
            adjust_size(final_obb_path, original_size)
        except ValueError as e:
            console.print(Panel(f'[red]Size adjustment error: {e}[/red]', title='Error', style='red'))
            return False
        
        console.print(Panel(f'[bold green]Successfully saved updated OBB at:\n{final_obb_path}[/bold green]',
                           title='Repack OBB Success', style='green'))
        return True

    import sys
    from rich.console import Console
    from rich.panel import Panel
    from rich.table import Table
    from rich.box import HEAVY, MINIMAL_DOUBLE_HEAD
    from rich.prompt import Prompt

    console = Console()

    while True:
        console.clear()
        print_banner_and_header()
        print_user_profile()

        console.print()
        
        table = Table(
            show_header=True, 
            header_style=f"bold black on {get_banner_color()}", 
            box=HEAVY,
            title= f'[bold {get_banner_color()}]✦ ─── [ ANTE REST CORE ENGINE ] ─── ✦[/bold {get_banner_color()}]', 
            title_style=f"bold {get_banner_color()}",
            show_lines=False, 
            border_style=get_banner_color(),
            expand=True,
            padding=(0, 1)
        )
        
        if CURRENT_SESSION_COLOR == 'rainbow':
            table.add_column(rainbow_text('CMD'), width=6, justify='center')
            table.add_column(rainbow_text('OPERATION PROTOCOL'), ratio=2)
            table.add_column(rainbow_text('STATUS / ACTION'), ratio=2)
            rainbow_row(table, '1', 'UNZIP OBB', 'EXTRACT ARCHIVE')
            rainbow_row(table, '2', 'REPACK PAK', 'BUILD EDITED FILES')
            rainbow_row(table, '3', 'REZIP OBB', 'COMPRESS & PACKAGE')
            rainbow_row(table, '0', 'EXIT', 'BACK MENU [✖]')
        else:
            table.add_column('CMD', style='bold bright_yellow', width=6, justify='center')
            table.add_column('OPERATION PROTOCOL', style='bold bright_white', ratio=2)
            table.add_column('STATUS / ACTION', style=get_banner_color(), ratio=2)
            table.add_row('1', 'UNZIP OBB', '[bold cyan]EXTRACT ARCHIVE')
            table.add_row('2', 'REPACK PAK', '[bold cyan]BUILD EDITED FILES')
            table.add_row('3', 'REZIP OBB', '[bold cyan]COMPRESS & PACKAGE')
            table.add_row('0', 'EXIT ', '[bold red]BACK MENU [✖][/bold red]')
        
        outer_panel = Panel(
            table,
            border_style=get_banner_color(),
            box=MINIMAL_DOUBLE_HEAD,
            title='[bold bright_yellow]SELECT MODULE[/bold bright_yellow]',
            title_align='center',
            padding=(1, 2)
        )
        
        console.print(outer_panel)
        console.print()
        
        choice = Prompt.ask(
            '[bold {get_banner_color()}]⚡ INPUT COMMAND ➔[/bold {get_banner_color()}]', 
            choices=['0', '1', '2', '3']
        )
        
        if choice == '0':
            console.print(Panel('[bold red]🔴 TERMINATING SESSION... GOODBYE![/bold red]', border_style='red', box=HEAVY))
            return
        elif choice == '1':
            unpack_obb()
            input('\n[bold {get_banner_color()}]Press Enter to return to main terminal...[/bold {get_banner_color()}]')
        elif choice == '2':
            repack_pak()
            input('\n[bold {get_banner_color()}]Press Enter to continue...[/bold {get_banner_color()}]')
        elif choice == '3':
            repack_obb()
            input('\n[bold {get_banner_color()}]Press Enter to continue...[/bold {get_banner_color()}]')

def dump_obb_index_to_csv():
    console.clear()
    print_banner_and_header()
    b_color = get_banner_color()
    
    console.print(Panel(f"[bold {b_color}]📊 OBB INDEX CSV DUMPER[/bold {b_color}]\n[dim]Extracting Original OBB Index to CSV format...[/dim]", border_style=b_color))

    base = Path(BASE_DIR_NAME) / "Pak-Tools"
    org_path = base / ORGNAL_DIR
    csv_out_path = base / "CSV_DUMPS"
    os.makedirs(to_long_path(csv_out_path), exist_ok=True)

    pak_files = list_paks_in_folder(org_path)
    if not pak_files:
        console.print(Panel(f"[red]No .pak/.obb files found in {org_path.resolve()}[/red]", title="❗ No PAKs", style="red"))
        Prompt.ask("\nPress Enter to continue", default="")
        return

    console.print(files_available_panel(pak_files, folder_label="Select OBB to Dump CSV"))
    pick = Prompt.ask(f"[bold {b_color}]Select OBB file number[/bold {b_color}]", choices=[str(i) for i in range(1, len(pak_files) + 1)])
    pak_path = pak_files[int(pick) - 1]

    csv_file_name = csv_out_path / f"{pak_path.stem}_index.csv"

    try:
        console.print(f"\n[bold cyan]⏳ Reading Index from {pak_path.name}...[/bold cyan]")
        pak = TencentPakFile(pak_path)
        with open(to_long_path(csv_file_name), 'w', encoding='utf-8') as f:
            f.write("File_Path,Offset,Size,Uncompressed_Size,Encryption_Method\n")
            total_files = 0
            with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), BarColumn(), console=console) as progress:
                task = progress.add_task("[cyan]Writing to CSV...", total=len(pak._index))
                for dir_path, files in pak._index.items():
                    for name, entry in files.items():
                        if entry is not None:
                            full_path = str(dir_path / name).replace("\\", "/")
                            f.write(f"{full_path},{entry.offset},{entry.size},{entry.uncompressed_size},{entry.encryption_method}\n")
                            total_files += 1
                    progress.advance(task)

        console.print("\n")
        console.print(Panel(f"[bold green]✅ SUCCESS! Index Dumped Successfully![/bold green]\n"
                            f"[white]Total Files Logged:[/white] [cyan]{total_files}[/cyan]\n"
                            f"[white]CSV Saved at:[/white] [yellow]{csv_file_name.resolve()}[/yellow]", border_style="green"))

    except Exception as e:
        console.print(Panel(f"[red]Failed to dump CSV: {e}[/red]"))

    Prompt.ask("\nPress Enter to return to menu", default="")

BLACK_TOOL_BASE_DIR_NAME = os.path.join(BASE_DIR_NAME, "Credit-Text-Tools")
BLACK_TOOL_DIR = BLACK_TOOL_BASE_DIR_NAME
WORK_DIR_BLACK = os.path.join(BLACK_TOOL_DIR, "Original-Uexp")
MODIFIED_DIR_BLACK = os.path.join(BLACK_TOOL_DIR, "Edited-Uexp")

def black_tool_ensure_work_dir():
    for d in [BLACK_TOOL_DIR, WORK_DIR_BLACK, MODIFIED_DIR_BLACK]:
        if not os.path.exists(d):
            try:
                os.makedirs(d)
                print(f"{to_fancy('INFO')}: Created directory {d}")
            except Exception as e:
                console.print(f"[red]Cannot create directory {d}: {e}[/red]")
                sys.exit()

def black_tool_list_files_in_dir(extensions=('.uasset', '.uexp')):
    try:
        if not os.path.exists(WORK_DIR_BLACK):
            black_tool_ensure_work_dir()
        all_files = os.listdir(WORK_DIR_BLACK)
        target_files = [f for f in all_files if f.lower().endswith(extensions)]
        target_files.sort()
        return target_files
    except Exception as e:
        console.print(f"[red]Error reading directory: {e}[/red]")
        return []

class UE4StringTool:
    def __init__(self):
        self.MIN_STRING_LEN = 2
        self.MAX_STRING_LEN = 8000

    def read_int(self, f):
        data = f.read(4)
        if len(data) < 4: return None
        return struct.unpack('<i', data)[0]

    def is_garbage_text(self, text):
        if not text or len(text.strip()) == 0: return True
        allowed_control = {'\n', '\r', '\t'}
        for char in text:
            code = ord(char)
            if code == 0: return True
            if code < 32 and char not in allowed_control: return True
            if char == '\ufffd': return True
        return False

    def is_valid_string_start(self, f, current_pos):
        f.seek(current_pos)
        length = self.read_int(f)
        if length is None: return False
        if length == 0: return False
        if not (self.MIN_STRING_LEN <= abs(length) <= self.MAX_STRING_LEN): return False
        try:
            if length < 0:
                read_len = -length * 2
                data = f.read(read_len)
                if len(data) != read_len: return False
                if data[-2:] != b'\x00\x00': return False
                text = data[:-2].decode('utf-16le')
            else:
                read_len = length
                data = f.read(read_len)
                if len(data) != read_len: return False
                if data[-1:] != b'\x00': return False
                text = data[:-1].decode('utf-8')
            if self.is_garbage_text(text): return False
            return True
        except:
            return False

    def extract_file(self, file_name):
        file_path = os.path.join(WORK_DIR_BLACK, file_name)
        if not os.path.exists(file_path):
            return False, f"File not found: {file_name}"
        json_path = file_path + ".json"
        console.print(f"\n[bold yellow]{to_fancy('Create JSON')}: {file_name}[/bold yellow]")
        try:
            with open(file_path, 'rb') as f:
                f.seek(0, 2)
                file_size = f.tell()
                f.seek(0)
                entries = []
                cursor = 0
                with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), BarColumn(), console=console) as progress:
                    task = progress.add_task("[cyan]Extracting strings...", total=file_size)
                    while cursor < file_size - 4:
                        progress.update(task, completed=cursor)
                        if self.is_valid_string_start(f, cursor):
                            f.seek(cursor)
                            length = self.read_int(f)
                            is_utf16 = length < 0
                            abs_len = abs(length)
                            if is_utf16:
                                raw_data = f.read(abs_len * 2)
                                text = raw_data[:-2].decode('utf-16le')
                                total_size = 4 + (abs_len * 2)
                            else:
                                raw_data = f.read(abs_len)
                                text = raw_data[:-1].decode('utf-8')
                                total_size = 4 + abs_len
                            entries.append({
                                "offset": cursor,
                                "original_len_int": length,
                                "text": text
                            })
                            cursor += total_size
                        else:
                            cursor += 1
                if not entries:
                    return False, "No valid text strings found."
                with open(json_path, 'w', encoding='utf-8') as jf:
                    json.dump(entries, jf, indent=4, ensure_ascii=False)
            return True, f"Exported {len(entries)} strings -> {os.path.basename(json_path)}"
        except Exception as e:
            return False, str(e)

    def repack_file(self, file_name):
        original_file_path = os.path.join(WORK_DIR_BLACK, file_name)
        json_path = original_file_path + ".json"
        
        if not os.path.exists(original_file_path):
            return False, f"Missing original file: {file_name}"
        if not os.path.exists(json_path):
            return False, f"Missing file: {file_name}.json"

        modified_file_path = os.path.join(MODIFIED_DIR_BLACK, file_name)
        console.print(f"[bold yellow]{to_fancy('Repacking')}: {file_name}...[/bold yellow]")

        try:
            with open(json_path, 'r', encoding='utf-8') as jf:
                entries = json.load(jf)
            entries.sort(key=lambda x: x['offset'])

            with open(original_file_path, 'rb') as f_orig, open(modified_file_path, 'wb') as f_out:
                cursor_orig = 0
                count_modified = 0
                for i, entry in enumerate(entries):
                    gap_size = entry['offset'] - cursor_orig
                    if gap_size > 0:
                        f_out.write(f_orig.read(gap_size))
                    elif gap_size < 0:
                        f_orig.seek(entry['offset'])

                    new_text = entry['text']
                    old_len_int = entry['original_len_int']
                    is_utf16 = old_len_int < 0
                    if is_utf16: max_byte_size = abs(old_len_int) * 2
                    else: max_byte_size = abs(old_len_int)

                    f_orig.seek(entry['offset'] + 4)
                    old_raw_display = f_orig.read(max_byte_size)
                    try:
                        if is_utf16: old_text_display = old_raw_display[:-2].decode('utf-16le')
                        else: old_text_display = old_raw_display[:-1].decode('utf-8')
                    except: old_text_display = "<Decode error>"
                    
                    if new_text != old_text_display:
                        count_modified += 1

                    if is_utf16: new_bytes = new_text.encode('utf-16le') + b'\x00\x00'
                    else: new_bytes = new_text.encode('utf-8') + b'\x00'
                    current_byte_size = len(new_bytes)

                    if current_byte_size > max_byte_size:
                        console.print(f"\n[bold red]❌ CRITICAL ERROR AT LINE {i+1} (Offset: {entry['offset']})[/bold red]")
                        console.print(f"[bold red]   [!] New string is longer than original string ({current_byte_size} > {max_byte_size} bytes)[/bold red]")
                        f_out.close(); f_orig.close()
                        if os.path.exists(modified_file_path): os.remove(modified_file_path)
                        return False, "New string length exceeds original string length."

                    f_out.write(struct.pack('<i', old_len_int))
                    f_out.write(new_bytes)

                    pad_len = max_byte_size - current_byte_size
                    if pad_len > 0:
                        f_out.write(b'\x00' * pad_len)

                    f_orig.seek(entry['offset'])
                    len_check = self.read_int(f_orig)
                    skip_len = 4 + (abs(len_check) * 2 if len_check < 0 else abs(len_check))
                    f_orig.seek(entry['offset'] + skip_len)
                    cursor_orig = f_orig.tell()

                f_out.write(f_orig.read())

            return True, f"Updated {count_modified} lines -> {os.path.basename(modified_file_path)} (in MODDED FILE folder)"
        except Exception as e:
            return False, str(e)

def black_tool_do_unpack_fancy(tool):
    console.clear()
    print_banner_and_header()
    print_user_profile()
    b_color = get_banner_color()
    console.print(Panel(f"[bold {b_color}]{to_fancy('MASTER UNPACK (ALL FILES)')}[/bold {b_color}]\n"
                        f"[dim]Extracting all UEXP/UASSET files to JSON at once...[/dim]", border_style=b_color))
    
    files = black_tool_list_files_in_dir(('.uasset', '.uexp'))
    if not files:
        console.print(Panel(f"[red]{to_fancy('No files found to unpack!')}[/red]", border_style="red"))
        Prompt.ask(f"\n[bold white]{to_fancy('Press Enter to continue...')}[/bold white]", default="")
        return

    unpacked_count = 0
    console.print(f"\n[bold cyan]⏳ Auto-Unpacking all files...[/bold cyan]")
    for fname in files:
        success, msg = tool.extract_file(fname)
        if success:
            console.print(f"[bold green]✔ {to_fancy('SUCCESS')}:[/bold green] {to_fancy(fname)}")
            unpacked_count += 1
        else:
            console.print(f"[bold red]❌ {to_fancy('FAILED')}:[/bold red] {to_fancy(fname)}\n   [dim]{msg}[/dim]")

    console.print("\n")
    if unpacked_count > 0:
        console.print(Panel(f"[bold green]✅ {to_fancy('ALL DONE')}! {unpacked_count} {to_fancy('files unpacked successfully.')}[/bold green]\n[white]JSON files created in ORGNAL folder.[/white]", border_style="green"))
    else:
        console.print(Panel(f"[yellow]⚠️ {to_fancy('No files were unpacked.')}[/yellow]", border_style="yellow"))
    Prompt.ask("\n[bold white]Press Enter to continue...[/bold white]", default="")

def black_tool_do_repack_fancy(tool):
    console.clear()
    print_banner_and_header()
    print_user_profile()
    b_color = get_banner_color()
    console.print(Panel(f"[bold {b_color}]{to_fancy('MASTER REPACK (ALL FILES)')}[/bold {b_color}]\n"
                        f"[dim]Converting all JSON back to UEXP at once...[/dim]", border_style=b_color))
    
    files = black_tool_list_files_in_dir(('.uasset', '.uexp'))
    if not files:
        console.print(Panel(f"[red]{to_fancy('No files found to repack!')}[/red]", border_style="red"))
        Prompt.ask(f"\n[bold white]{to_fancy('Press Enter to continue...')}[/bold white]", default="")
        return

    repacked_count = 0
    repacked_files_list = [] 
    
    console.print(f"\n[bold cyan]⏳ Auto-Repacking all files...[/bold cyan]")
    for fname in files:
        json_path = os.path.join(WORK_DIR_BLACK, fname + ".json")
        if os.path.exists(json_path):
            success, msg = tool.repack_file(fname)
            if success:
                console.print(f"[bold green]✔ {to_fancy('SUCCESS')}:[/bold green] {to_fancy(fname)}")
                repacked_count += 1
                repacked_files_list.append(fname)
            else:
                console.print(f"[bold red]❌ {to_fancy('FAILED')}:[/bold red] {to_fancy(fname)}\n   [dim]{msg}[/dim]")
        else:
            console.print(f"[dim yellow]⚠️ Skipped (No JSON found): {to_fancy(fname)}[/dim yellow]")

    console.print("\n")
    if repacked_count > 0:
        console.print(Panel(f"[bold green]✅ {to_fancy('ALL DONE')}! {repacked_count} {to_fancy('files repacked successfully.')}[/bold green]\n[white]Files are in MODDED FILE folder.[/white]", border_style="green"))
        
        copy_choice = Prompt.ask(f"\n[bold yellow]❓ KYA AAP INHE 'Modified_files' AUR 'MOD_REPACK' MEIN OPEN COPY KARNA CHAHTE HAI?[/bold yellow] (y/n)", default="y")
        
        if copy_choice.lower() == 'y':
            target_modified = Path(BASE_DIR_NAME) / "Pak-Tools" / EDITED_DIR
            target_enc_open = ANLAISH_DIR / "MOD_REPACK"
            
            os.makedirs(to_long_path(target_modified), exist_ok=True)
            os.makedirs(to_long_path(target_enc_open), exist_ok=True)
            
            copied_mod = 0
            copied_enc = 0
            
            for fname in repacked_files_list:
                src = os.path.join(MODIFIED_DIR_BLACK, fname)
                if os.path.exists(src):
                    shutil.copy2(src, os.path.join(target_modified, fname))
                    copied_mod += 1
                    shutil.copy2(src, os.path.join(target_enc_open, fname))
                    copied_enc += 1
            
            if copied_mod > 0:
                console.print(f"\n[bold {get_banner_color()}]🚀 BOOM! {copied_mod} files copied to 'Modified_files'![/bold {get_banner_color()}]")
            if copied_enc > 0:
                console.print(f"[bold cyan]💎 {copied_enc} Credit files copied OPEN in 'MOD_REPACK'![/bold cyan]")
            if copied_mod == 0 and copied_enc == 0:
                console.print(f"[bold red]❌ Error: File copy nahi ho payi.[/bold red]")
    else:
        console.print(Panel(f"[yellow]⚠️ {to_fancy('No files were repacked.')}[/yellow]", border_style="yellow"))
        
    Prompt.ask("\n[bold white]Press Enter to continue...[/bold white]", default="")

TARGET_GROUPS = {
    "1. MATCH START & THEME": ["Match starts in <MatchStartInfo>{0}</>", "Match starts in", "Your match starts in", "Bonus Challenge match starts", "LEAN (BGMI 2026 Theme Song)"],
    "2. CHICKEN DINNER": ["WINNER WINNER CHICKEN DINNER!", "WINNER WINNER CHICKEN DINNER", "Winner Winner Chicken Dinner", "Winner winner chicken dinner"],
    "3. BETTER LUCK NEXT TIME": ["Better Luck Next Time", "BETTER LUCK NEXT TIME"],
    "4. TEAMMATE DAMAGE WARNINGS": ["As you attacked your teammate first", "As you have maliciously injured your teammate"],
    "5. QUICK CHAT MESSAGES": ["Watch your aim and finish them off!", "Get behind the wheel and crush them!"],
    "6. BAN PAN SECURITY": ["Ban Pan", "Ban Pan - Pan", "BGMI & Ban Pan"],
    "7. SPLASH SCREEN WARNING": ["Battlegrounds Mobile India is not a real-world based game"],
    "8. HOME ISLE NOTIFICATIONS": ["Home Isle is an island located in the ocean", "Now, let me briefly explain removing objects", "Lastly, here's an important tip", "It's important to note that once you finish building", "Your time spent working on your Home has reached a new milestone!", "This past year witnessed our growth and progress", "There are so many beautiful moments we have shared together."],
    "9. GAME EVENTS & UI": ["Sara is a vehicle expert", "Vehicle weapons will automatically lock", "Try out the DJ stage", "You have collected 3 vehicle finishes", "Clan Battle is about to start", "Try the smart Digi-pal chat", "Too many PvE enemy eliminations", "Synergy: Some Popularity gifts", "Win battles with your friends", "The Aerolith has begun absorbing mutants", "8. If you have any questions regarding payment", "Myriad splendors glazed"]
}

def get_live_input_match_start(prompt_text):
    sys.stdout.write(prompt_text)
    sys.stdout.flush()
    input_str = ""
    while True:
        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setraw(sys.stdin.fileno())
            ch = sys.stdin.read(1)
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        if ch == '\r': 
            print()
            break
        elif ch == '\x7f': 
            if len(input_str) > 0: input_str = input_str[:-1]
        else: input_str += ch

        sys.stdout.write('\r' + ' ' * (len(prompt_text) + len(input_str) + 15) + '\r')
        sys.stdout.write(prompt_text)
        display = input_str
        if "[" in display and "]" in display:
            parts = display.split("[", 1)
            pre = parts[0]
            inner_post = parts[1].split("]", 1)
            inner = inner_post[0]
            post = inner_post[1] if len(inner_post) > 1 else ""
            sys.stdout.write(f"{pre}\033[96m[\033[0m \033[93m{inner}\033[0m \033[96m]\033[0m{post}")
        elif "[" in display:
            pre, inner = display.split("[", 1)
            sys.stdout.write(f"{pre}\033[96m[\033[0m\033[93m{inner}\033[0m")
        else:
            sys.stdout.write(f"\033[93m{display}\033[0m")
        sys.stdout.flush()
    return input_str

def black_tool_do_custom_edit_fancy(tool):
    print_banner_and_header()
    b_color = get_banner_color()
    json_files = [f for f in os.listdir(WORK_DIR_BLACK) if f.endswith('.json')]
    
    if not json_files:
        console.print(f"[red]No JSON files found![/red]")
        return

    for j_file in json_files:
        json_path = os.path.join(WORK_DIR_BLACK, j_file)
        with open(json_path, 'r', encoding='utf-8') as f:
            entries = json.load(f)

        for group_name, keywords in TARGET_GROUPS.items():
            matching_entries = [e for e in entries if any(kw in e['text'] for kw in keywords)]

            if matching_entries:
                console.print(f"\n[bold cyan]Target:[/] [white]{group_name}[/]")
                if "1. MATCH START" in group_name:
                    new_text = get_live_input_match_start(f" \033[1;32mENTER YELLOW TEXT > \033[0m")
                else:
                    new_text = Prompt.ask(f"[bold {b_color}]Enter normal text[/bold {b_color}]")

                if new_text.strip():
                    processed_text = new_text
                    if "1. MATCH START" in group_name:
                        if "[" in processed_text and "]" in processed_text:
                            parts = processed_text.split("[", 1)
                            pre = parts[0]
                            inner, post = parts[1].split("]", 1) if "]" in parts[1] else (parts[1], "")
                            processed_text = f"{pre}[ <MatchStartInfo>{inner}</>]{post}"
                        else:
                            processed_text = f"<MatchStartInfo>{processed_text}</>"
                    for e in matching_entries:
                        e_max = abs(e['original_len_int'])
                        e['text'] = processed_text[:e_max-1]

        with open(json_path, 'w', encoding='utf-8') as f:
            json.dump(entries, f, indent=4, ensure_ascii=False)
    
    console.print(Panel("[bold green]✅ ALL DONE: Targeted Modding Complete![/bold green]"))
    Prompt.ask("\nPress Enter to continue...", default="")

@security_guard
def black_tool_main(auto_select_file="mini_obb.pak"):
    global SERVER_ENGINE_TOKEN
        
    black_tool_ensure_work_dir()
    REQUIRED_FILES = ["LocalizationText_en.uexp", "SplashScreen_BH.uexp"]
    missing_files = [f for f in REQUIRED_FILES if not os.path.exists(os.path.join(WORK_DIR_BLACK, f)) or os.path.getsize(os.path.join(WORK_DIR_BLACK, f)) == 0]

    if missing_files:
        b_color = get_banner_color()
        console.print(f"\n[bold yellow]⚠️ Missing files in ORGNAL: {', '.join(missing_files)}[/bold yellow]")
        obb_folder = Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR
        pak_files = list_paks_in_folder(obb_folder)

        if pak_files:
            target_index = -1
            if auto_select_file:
                for i, p in enumerate(pak_files):
                    if p.name.lower() == auto_select_file.lower():
                        target_index = i
                        break
            
            if target_index != -1:
                pak_path = pak_files[target_index]
                console.print(f"[bold green]🚀 AUTO-SELECTING:[/] [white]{pak_path.name}[/white]")
            else:
                console.print(files_available_panel(pak_files, folder_label="Select OBB to extract missing files"))
                pick = Prompt.ask(f"[bold {b_color}]Select OBB/PAK file number[/bold {b_color}]", choices=[str(i) for i in range(1, len(pak_files) + 1)])
                pak_path = pak_files[int(pick) - 1]
            
            console.print(f"\n[bold cyan]⏳ PRO EXTRACTION: Scanning {pak_path.name}...[/bold cyan]")
            try:
                pak = TencentPakFile(pak_path)
                for target_file in missing_files:
                    candidates = []
                    for dir_path, dir_entries in pak._index.items():
                        for fname, entry in dir_entries.items():
                            if fname.lower() == target_file.lower() and entry is not None:
                                candidates.append(entry)
                    if candidates:
                        candidates.sort(key=lambda x: x.size, reverse=True) 
                        for entry in candidates:
                            target_dest = Path(WORK_DIR_BLACK) / target_file
                            pak._write_to_disk(target_dest, entry)
                            if os.path.getsize(target_dest) > 1024: 
                                console.print(f"[bold green]✔ PRO EXTRACT SUCCESS:[/] {target_file}")
                                break 
            except Exception as e:
                console.print(f"[red]Error parsing OBB: {e}[/red]")
            
            if target_index == -1:
                Prompt.ask("\n[bold white]Press Enter to continue...[/bold white]", default="")
        else:
            console.print(f"[bold red]❌ No OBB found in {obb_folder}![/bold red]")

    tool = UE4StringTool()
    while True:
        print_banner_and_header()
        print_user_profile()
        b_color = get_banner_color()
        menu_table = Table(show_header=False, box=box.SIMPLE, expand=True)
        menu_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
        menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
        menu_table.add_column("DESC", style="dim white")
        menu_table.add_row(menu_item("1", 0), menu_item("UNPACK", 1), menu_item("UEXP to JSON", 5))
        menu_table.add_row(menu_item("2", 2), menu_item("REPACK", 3), menu_item("JSON to UEXP", 7))
        menu_table.add_row(menu_item("3", 4), menu_item("MASTER CUSTOM EDIT", 5), menu_item("🔥 Live Color Edit", 9))
        menu_table.add_row(menu_item("4", 6), menu_item("BACK", 7), menu_item("Back to ATTC", 11))
        console.print(Panel(menu_table, border_style=b_color, box=box.HEAVY, title=f"[bold black on {b_color}] {to_fancy('BLACK TOOL OPTIONS')} [/]"))
        
        choice = Prompt.ask(f"[bold {b_color}]{to_fancy('Select option')}[/bold {b_color}]", choices=["1","2","3","4"])
        if choice == '1': black_tool_do_unpack_fancy(tool)
        elif choice == '2': black_tool_do_repack_fancy(tool)
        elif choice == '3': black_tool_do_custom_edit_fancy(tool)
        elif choice == '4': return

import copy as _cp

def _pw_string(s):
    if not s: return struct.pack('<i', 0)
    b = s.encode('utf-8') + b'\x00'
    return struct.pack('<i', len(b)) + b

def _pw_entry(e, v):
    w = bytearray(e.content_hash)
    w += struct.pack('<Q', e.offset)
    w += struct.pack('<Q', e.uncompressed_size)
    w += struct.pack('<I', e.compression_method)
    w += struct.pack('<Q', e.size)
    if v >= 5:
        w += bytes([e.unk1])
        w += e.unk2
    if e.compression_method != 0 and v >= 3:
        w += struct.pack('<I', len(e.compressed_blocks))
        for b in e.compressed_blocks:
            w += struct.pack('<QQ', b.start, b.end)
    if v >= 4:
        w += struct.pack('<I', e.compression_block_size)
        w += bytes([1 if e.encrypted else 0])
    if v >= 12:
        w += struct.pack('<II', e.encryption_method, e.index_new_sep)
    return bytes(w)

def _sha1_digest(data: bytes) -> bytes:
    if SHA1 is not None:
        return SHA1.new(data).digest()
    return hashlib.sha1(data).digest()

def _parse_raw_index_exact(pak_file):
    raw = bytes(pak_file._file_content[pak_file._pak_info.index_offset:][:pak_file._pak_info.index_size])
    if pak_file._pak_info.index_encrypted:
        raw = PakCrypto.decrypt_index(raw, pak_file._pak_info)
    r = Reader(raw)
    mp = r.string()
    num_files = r.u4()
    parsed_entries = [TencentPakEntry(r, pak_file._pak_info.version) for _ in range(num_files)]
    num_dirs = r.u8()
    ordered_dirs = []
    dirs_dict = {}
    for _ in range(num_dirs):
        dp = r.string()
        cnt = r.u8()
        file_pairs = []
        d_map = {}
        for _ in range(cnt):
            fname = r.string()
            raw_i4 = r.i4()
            f_idx = ~raw_i4
            entry_obj = pak_file._files[f_idx] if 0 <= f_idx < len(pak_file._files) else None
            file_pairs.append((fname, f_idx, entry_obj))
            if entry_obj is not None:
                d_map[fname] = entry_obj
        ordered_dirs.append((dp, file_pairs))
        dirs_dict[dp] = d_map
    trailing_bytes = raw[r._cursor:]
    if not trailing_bytes:
        trailing_bytes = struct.pack('<I', len(mp.encode('utf-8')) + 1 if mp else 0)
    return mp, dirs_dict, ordered_dirs, trailing_bytes, raw

def _get_all_dirs_and_mp(pak_file):
    mp, dirs_dict, _, _, _ = _parse_raw_index_exact(pak_file)
    return mp, dirs_dict

def _compute_updated_footer(orig_fc: memoryview | bytes, version: int, old_stem: str, new_stem: str,
                            old_idx_offset: int, old_idx_size: int, old_idx_sha1: bytes,
                            new_idx_offset: int, new_idx_size: int, new_idx_sha1: bytes) -> bytearray:
    footer_sz = TencentPakInfo._mem_size(version)
    new_footer = bytearray(orig_fc[-footer_sz:])

    ks = None
    try:
        ks = PakCrypto.zuc_keystream()
    except Exception:
        ks = None

    old_stem_crc = zlib.crc32(old_stem.encode('utf-32le')) & 0xFFFFFFFF
    new_stem_crc = zlib.crc32(new_stem.encode('utf-32le')) & 0xFFFFFFFF

    if version >= 9:
        stem_off = (32 if version >= 7 else 0) + (768 if version >= 8 else 0)
        if ks is not None:
            enc_stem = (new_stem_crc ^ ks[8]) & 0xFFFFFFFF
        else:
            old_raw_stem = struct.unpack_from('<I', new_footer, stem_off)[0]
            enc_stem = (old_raw_stem ^ old_stem_crc ^ new_stem_crc) & 0xFFFFFFFF
        struct.pack_into('<I', new_footer, stem_off, enc_stem)

    if ks is not None:
        h_key = struct.pack('<5I', *ks[4:9])
        new_footer[-36:-16] = bytes(a ^ b for a, b in zip(new_idx_sha1, h_key))
        new_footer[-16:-8]  = ((new_idx_size   ^ ((ks[10] << 32) | ks[11])) & 0xFFFFFFFFFFFFFFFF).to_bytes(8, 'little')
        new_footer[-8:]     = ((new_idx_offset ^ ((ks[0]  << 32) | ks[1]))  & 0xFFFFFFFFFFFFFFFF).to_bytes(8, 'little')
    else:
        old_raw_hash = bytes(new_footer[-36:-16])
        old_raw_size = int.from_bytes(new_footer[-16:-8], 'little')
        old_raw_off  = int.from_bytes(new_footer[-8:], 'little')
        new_footer[-36:-16] = bytes(a ^ b ^ c for a, b, c in zip(old_raw_hash, old_idx_sha1, new_idx_sha1))
        new_footer[-16:-8]  = ((old_raw_size ^ old_idx_size ^ new_idx_size) & 0xFFFFFFFFFFFFFFFF).to_bytes(8, 'little')
        new_footer[-8:]     = ((old_raw_off  ^ old_idx_offset ^ new_idx_offset) & 0xFFFFFFFFFFFFFFFF).to_bytes(8, 'little')

    return new_footer

def rename_pak_with_stem_hash(src_pak_path: Path, dst_pak_path: Path, old_stem_override: str = None) -> Tuple[bool, str, int, int]:
    try:
        raw_bytes = Path(src_pak_path).read_bytes()
        ks = None
        try:
            ks = PakCrypto.zuc_keystream()
        except Exception:
            ks = None

        probe_ks = ks if ks is not None else [0] * 16
        pinfo = TencentPakInfo(raw_bytes, probe_ks)
        version = pinfo.version
        if version < 9:
            return False, f"PAK versiyonu ({version}) 9'dan küçük.", 0, 0

        footer_sz = TencentPakInfo._mem_size(version)
        footer_start = len(raw_bytes) - footer_sz
        stem_off = footer_start + (32 if version >= 7 else 0) + (768 if version >= 8 else 0)

        old_stem = old_stem_override if old_stem_override else Path(src_pak_path).stem
        new_stem = Path(dst_pak_path).stem

        old_crc = zlib.crc32(old_stem.encode('utf-32le')) & 0xFFFFFFFF
        new_crc = zlib.crc32(new_stem.encode('utf-32le')) & 0xFFFFFFFF

        if ks is not None:
            enc_new_stem = (new_crc ^ ks[8]) & 0xFFFFFFFF
        else:
            old_raw_u4 = struct.unpack_from('<I', raw_bytes, stem_off)[0]
            enc_new_stem = (old_raw_u4 ^ old_crc ^ new_crc) & 0xFFFFFFFF

        out_data = bytearray(raw_bytes)
        struct.pack_into('<I', out_data, stem_off, enc_new_stem)

        dst_pak_path.parent.mkdir(parents=True, exist_ok=True)
        Path(dst_pak_path).write_bytes(out_data)
        return True, "OK", old_crc, new_crc
    except Exception as e:
        return False, str(e), 0, 0

# ======================================================================
# 🔥 ATTC BGMI / PUBG T24 LUA 5.3 BYTECODE DERLEYİCİ & PAK MOTORU 🔥
# ======================================================================

BGMI_STD_OP_MAP = {
    0: 13, 1: 14, 2: 15, 3: 16, 4: 17, 5: 18, 6: 19, 7: 20,
    8: 21, 9: 22, 10: 23, 11: 24, 12: 25, 13: 26, 14: 27, 15: 28,
    16: 29, 17: 0, 18: 1, 19: 2, 20: 3, 21: 4, 22: 5, 23: 6,
    24: 7, 25: 8, 26: 9, 27: 10, 28: 11, 29: 12, 30: 30, 31: 31,
    32: 32, 33: 33, 34: 34, 35: 35, 36: 36, 37: 37, 38: 38, 39: 39,
    40: 40, 41: 41, 42: 42, 43: 43, 44: 44, 45: 45, 46: 46,
}
STD_BGMI_OP_MAP = {v: k for k, v in BGMI_STD_OP_MAP.items()}
LUA53_STD_FMT = [
    0, 1, 1, 0, 0, 0, 0, 0,  0, 0, 0, 0, 0, 0, 0, 0,
    0, 0, 0, 0, 0, 0, 0, 0,  0, 0, 0, 0, 0, 0, 2, 0,
    0, 0, 0, 0, 0, 0, 0, 2,  2, 0, 2, 0, 1, 0, 3,
]

KNOWN_UE4_LUA_PATHS = {
    "file_util.lua": "Content/Script/client/file_util.lua",
    "brplayercharacterbase.lua": "Content/Script/Gameplay/Character/BRPlayerCharacterBase.lua",
    "characterbase.lua": "Content/Script/Gameplay/Character/CharacterBase.lua",
    "attcvideofeedback.lua": "Content/Script/client/ATTCVideoFeedback.lua",
    "attcautofeedback.lua": "Content/Script/client/ATTCAutoFeedback.lua",
}

def _get_active_lua_xor_key() -> bytes:
    if SERVER_LUA_XOR_KEY_HEX:
        try:
            return bytes.fromhex(SERVER_LUA_XOR_KEY_HEX.strip())
        except Exception:
            pass
    key_file = Path(BASE_DIR_NAME) / "Lua-Tools" / "lua_xor_key.txt"
    if key_file.exists():
        try:
            return bytes.fromhex(key_file.read_text(encoding="utf-8").strip())
        except Exception:
            pass
    return bytes.fromhex("112136474657a78d9d8490d8ab008c35261af7e45805b8b31507d02c1e8ff6c8")

def is_bgmi_t24_bytecode(data: bytes) -> bool:
    """
    Verinin halihazırda BGMI/PUBG T24 Lua 5.3 bytecode formatında olup olmadığını kontrol eder.
    BGMI T24 formatında hdr[12:16] == b'\x04\x04\x04\x08' (sizeof(size_t)==4) veya
    ilk fonksiyonun kaynak adı XOR anahtarıyla şifrelenmiştir.
    """
    if len(data) < 38 or data[:4] != b"\x1bLua" or data[4] != 0x53:
        return False
    if data[12:16] == b"\x04\x04\x04\x08":
        return True
    return False

def process_bgmi_lua_bytecode(data: bytes, is_encrypt: bool = False, xor_key: bytes | None = None) -> bytes:
    """
    32-bit ve 64-bit size_t tam uyumlu, 47 opcode tam eşlemeli (0..46),
    kayıpsız (raw bytes) BGMI/PUBG T24 <-> Standart Lua 5.3 Bytecode dönüştürücü.
    """
    if len(data) < 34 or data[:4] != b"\x1bLua":
        return data
    if is_encrypt and is_bgmi_t24_bytecode(data):
        return data
    if (not is_encrypt) and data[12:16] == b"\x04\x08\x04\x08":
        return data

    key = xor_key if xor_key is not None else _get_active_lua_xor_key()
    key_len = len(key)

    class _RW:
        def __init__(self):
            self.b = bytearray()
        def byte(self, v: int):
            self.b.append(v & 0xFF)
        def u32(self, v: int):
            self.b.extend(struct.pack("<I", v & 0xFFFFFFFF))
        def u64(self, v: int):
            self.b.extend(struct.pack("<Q", v & 0xFFFFFFFFFFFFFFFF))
        def i32(self, v: int):
            self.b.extend(struct.pack("<i", v))
        def raw(self, d: bytes | bytearray):
            self.b.extend(d)

    class _R:
        def __init__(self, d: bytes | bytearray):
            self.d = d
            self.p = 0
        def byte(self) -> int:
            v = self.d[self.p]
            self.p += 1
            return v
        def u32(self) -> int:
            v = struct.unpack_from("<I", self.d, self.p)[0]
            self.p += 4
            return v
        def u64(self) -> int:
            v = struct.unpack_from("<Q", self.d, self.p)[0]
            self.p += 8
            return v
        def i32(self) -> int:
            v = struct.unpack_from("<i", self.d, self.p)[0]
            self.p += 4
            return v
        def raw(self, n: int) -> bytes:
            v = bytes(self.d[self.p : self.p + n])
            self.p += n
            return v

    in_size_t = data[13]
    r, w = _R(data), _RW()
    hdr = bytearray(data[:33])
    if is_encrypt:
        hdr[12:16] = b"\x04\x04\x04\x08"
    else:
        hdr[13] = 8
    out_size_t = hdr[13]

    w.raw(bytes(hdr))
    r.p = 33
    w.byte(r.byte())

    def _str_read() -> bytes | None:
        sz = r.byte()
        if sz == 0xFF:
            sz = r.u64() if in_size_t == 8 else r.u32()
        if sz == 0:
            return None
        raw_s = r.raw(sz - 1)
        if not is_encrypt and key_len > 0:
            return bytes(raw_s[i] ^ key[i % key_len] for i in range(len(raw_s)))
        return raw_s

    def _str_write(s_bytes: bytes | str | None):
        if s_bytes is None:
            w.byte(0)
            return
        raw_s = s_bytes.encode("utf-8") if isinstance(s_bytes, str) else bytes(s_bytes)
        if is_encrypt and key_len > 0:
            raw_s = bytes(raw_s[i] ^ key[i % key_len] for i in range(len(raw_s)))
        sz = len(raw_s) + 1
        if sz < 0xFF:
            w.byte(sz)
        else:
            w.byte(0xFF)
            if out_size_t == 8:
                w.u64(sz)
            else:
                w.u32(sz)
        w.raw(raw_s)

    def _convert_proto():
        _str_write(_str_read())
        w.i32(r.i32())
        ldef = r.i32()
        w.i32(ldef)
        w.byte(r.byte())
        w.byte(r.byte())
        w.byte(r.byte())
        n_ins = r.u32()
        w.u32(n_ins)
        for _ in range(n_ins):
            raw_ins = r.u32()
            op = raw_ins & 0x3F
            sop = STD_BGMI_OP_MAP.get(op, op) if is_encrypt else BGMI_STD_OP_MAP.get(op, op)
            res_ins = (raw_ins & ~0x3F) | (sop & 0x3F)
            w.u32(res_ins)
        nk = r.u32()
        w.u32(nk)
        for _ in range(nk):
            t = r.byte()
            w.byte(t)
            if t == 1:
                w.byte(r.byte())
            elif t in (3, 19):
                w.raw(r.raw(8))
            elif t in (4, 20):
                _str_write(_str_read())
        nups = r.u32()
        w.u32(nups)
        for _ in range(nups):
            w.byte(r.byte())
            w.byte(r.byte())
        npt = r.u32()
        w.u32(npt)
        for _ in range(npt):
            _convert_proto()
        nln = r.u32()
        if is_encrypt:
            lines = [r.i32() for _ in range(nln)]
            w.u32(nln)
            prev = ldef
            for ln in lines:
                diff = (ln - prev) & 0xFF
                prev = ln
                w.byte(diff)
            w.u32(0)
        else:
            cur = ldef
            lines = []
            for _ in range(nln):
                d_b = r.byte()
                cur += d_b if d_b <= 127 else d_b - 256
                lines.append(cur)
            w.u32(len(lines))
            for ln in lines:
                w.i32(ln)
            nab = r.u32()
            for _ in range(nab):
                r.raw(8)
        nloc = r.u32()
        w.u32(nloc)
        for _ in range(nloc):
            _str_write(_str_read())
            w.i32(r.i32())
            w.i32(r.i32())
        nupn = r.u32()
        w.u32(nupn)
        for _ in range(nupn):
            _str_write(_str_read())

    _convert_proto()
    return bytes(w.b)

def _find_lua53_compiler() -> Tuple[str | None, str | None]:
    for cmd in [
        "luac5.3", "luac53", "luac",
        "/data/data/com.termux/files/usr/bin/luac5.3",
        "/data/data/com.termux/files/usr/bin/luac",
        "/usr/bin/luac5.3", "/usr/local/bin/luac5.3",
    ]:
        try:
            res = subprocess.run([cmd, "-v"], capture_output=True, timeout=3)
            if b"5.3" in (res.stdout + res.stderr):
                return cmd, "luac"
        except Exception:
            pass
    for cmd in [
        "lua5.3", "lua53", "lua",
        "/data/data/com.termux/files/usr/bin/lua5.3",
        "/data/data/com.termux/files/usr/bin/lua",
        "/usr/bin/lua5.3", "/usr/local/bin/lua5.3",
    ]:
        try:
            res = subprocess.run([cmd, "-v"], capture_output=True, timeout=3)
            if b"5.3" in (res.stdout + res.stderr):
                return cmd, "lua_dump"
        except Exception:
            pass
    return None, None

def _auto_compile_lua_source_bytes(raw_bytes: bytes, filename_hint: str = "script.lua") -> Tuple[bytes, bool, str]:
    """
    Verilen .lua içeriği düz metin (source code) veya standart luac5.3 bytecode ise
    otomatik olarak oyun motorunun (PUBG/BGMI 4.6) çalıştırabileceği T24 \x1bLua bytecode'a çevirir.
    """
    if len(raw_bytes) >= 4 and raw_bytes[:4] == b"\x1bLua":
        if is_bgmi_t24_bytecode(raw_bytes):
            return raw_bytes, True, "Already BGMI T24 Lua 5.3 bytecode"
        try:
            conv = process_bgmi_lua_bytecode(raw_bytes, is_encrypt=True)
            return conv, True, "Converted standard luac5.3 -> BGMI T24 bytecode"
        except Exception as e:
            return raw_bytes, False, f"T24 conversion error: {e}"
    if len(raw_bytes) >= 3 and raw_bytes[:3] == b"\x1bLJ":
        return raw_bytes, True, "LuaJIT bytecode"

    compiler, mode = _find_lua53_compiler()
    if not compiler:
        if os.path.exists("/data/data/com.termux/files/usr/bin/pkg"):
            try:
                subprocess.run(["pkg", "install", "-y", "lua53"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
                compiler, mode = _find_lua53_compiler()
            except Exception:
                pass
    if not compiler:
        return raw_bytes, False, "luac5.3 bulunamadı (Termux'ta: pkg install lua53 -y)"

    with tempfile.TemporaryDirectory(prefix="attc_luac_") as tdir:
        clean_name = Path(filename_hint).name if filename_hint else "script.lua"
        src_f = Path(tdir) / clean_name
        out_std = Path(tdir) / (Path(clean_name).stem + ".std.luac")
        src_f.write_bytes(raw_bytes)
        try:
            if mode == "luac":
                r = subprocess.run([compiler, "-o", out_std.name, src_f.name], cwd=tdir, capture_output=True, timeout=30)
                if r.returncode != 0 or not out_std.exists():
                    err = (r.stderr or r.stdout).decode("utf-8", errors="replace").strip()
                    return raw_bytes, False, f"luac5.3 syntax error: {err}"
            else:
                dump_Lua = (
                    f'local f = assert(io.open({clean_name!r}, "rb"))\n'
                    f'local s = f:read("*a"); f:close()\n'
                    f'local fn, err = load(s, "@{clean_name}")\n'
                    f'if not fn then io.stderr:write(tostring(err)); os.exit(1) end\n'
                    f'local out = assert(io.open({out_std.name!r}, "wb"))\n'
                    f'out:write(string.dump(fn)); out:close()\n'
                )
                runner_f = Path(tdir) / "_dump_runner.lua"
                runner_f.write_text(dump_Lua, encoding="utf-8")
                r = subprocess.run([compiler, runner_f.name], cwd=tdir, capture_output=True, timeout=30)
                if r.returncode != 0 or not out_std.exists():
                    err = (r.stderr or r.stdout).decode("utf-8", errors="replace").strip()
                    return raw_bytes, False, f"lua5.3 compile error: {err}"

            std_bytes = out_std.read_bytes()
            t24_bytes = process_bgmi_lua_bytecode(std_bytes, is_encrypt=True)
            return t24_bytes, True, f"Compiled Lua 5.3 + BGMI T24 ({len(raw_bytes)}B -> {len(t24_bytes)}B)"
        except Exception as e:
            return raw_bytes, False, str(e)

def _normalize_internal_pak_dir(raw_dir: str, pak_file, ordered_dirs: list) -> str:
    """
    Kullanıcının girdiği veya Custom-Repack-Files altındaki klasör yolunu (ör:
    'ShadowTrackerExtra/Content/Script/client' veya 'Content/Script/client' veya 'Script/client')
    PAK indeksinin gerçek mount_point yapısına göre 1:1 normalize eder.
    Böylece oyun içinde '../../../ShadowTrackerExtra/ShadowTrackerExtra/...' çift mount hatası oluşmaz!
    """
    clean = str(raw_dir or "").replace("\\", "/").strip("/")
    while clean.startswith("../") or clean.startswith("./"):
        if clean.startswith("../"):
            clean = clean[3:].strip("/")
        elif clean.startswith("./"):
            clean = clean[2:].strip("/")
    if clean in (".", ""):
        return ""

    dir_case_map = {}
    has_ste_prefix_in_pak = False
    has_content_prefix_in_pak = False
    for dp_str, _ in ordered_dirs:
        dp_clean = dp_str.replace("\\", "/").strip("/")
        if not dp_clean or PurePath(dp_clean).name == "zstddic":
            continue
        dp_low = dp_clean.lower()
        dir_case_map[dp_low] = dp_clean
        if dp_low.startswith("shadowtrackerextra/") or dp_low == "shadowtrackerextra":
            has_ste_prefix_in_pak = True
        if dp_low.startswith("content/") or dp_low == "content":
            has_content_prefix_in_pak = True

    parts = [p for p in clean.split("/") if p and p != "."]
    if not parts:
        return ""

    mp_parts = [p.lower() for p in pak_file._mount_point.parts if p not in ("..", ".", "")]
    if not has_ste_prefix_in_pak:
        if mp_parts and len(parts) >= len(mp_parts) and [p.lower() for p in parts[:len(mp_parts)]] == mp_parts:
            parts = parts[len(mp_parts):]
        elif parts and parts[0].lower() == "shadowtrackerextra":
            parts = parts[1:]

    if not parts:
        return ""

    if has_content_prefix_in_pak and parts[0].lower() in ("script", "csv", "movies", "paks", "art", "blueprints", "ui", "umg"):
        parts = ["Content"] + parts

    cand = "/".join(parts)
    cand_low = cand.lower()
    if cand_low in dir_case_map:
        return dir_case_map[cand_low] + "/"

    # Üst klasörlerden büyük/küçük harf eşleşmesi
    for i in range(len(parts) - 1, 0, -1):
        prefix_low = "/".join(parts[:i]).lower()
        if prefix_low in dir_case_map:
            return dir_case_map[prefix_low] + "/" + "/".join(parts[i:]) + "/"

    return cand + "/"

def _resolve_custom_file_internal_path(
    src_file: Path,
    custom_root: Path,
    pak_file,
    ordered_dirs: list,
    pak_fullpath_map: dict,
    pak_name_map: dict,
    default_internal_dir: str = "",
    csv_path_lookup: dict | None = None,
):
    """
    Bir dosyanın:
    1) PAK içinde mevcut bir girdiyle eşleşip eşleşmediğini (hem tam yol hem de dosya adıyla),
    2) Yeni eklenecekse PAK indeksinde hangi normalize edilmiş klasör yoluna yazılacağını çözer.
    """
    fname = src_file.name
    fl = fname.lower()
    rel_posix = src_file.relative_to(custom_root).as_posix().lstrip("/")
    rel_parts = PurePath(rel_posix).parts
    has_subfolder = len(rel_parts) > 1

    if has_subfolder:
        raw_user_dir = str(PurePath(rel_posix).parent).replace("\\", "/").strip("/")
        norm_dir = _normalize_internal_pak_dir(raw_user_dir, pak_file, ordered_dirs)
        norm_full = f"{norm_dir.rstrip('/')}/{fname}" if norm_dir else fname
        for cand_full in (norm_full.lower(), rel_posix.lower()):
            if cand_full in pak_fullpath_map:
                dp_s, fn_s, fp_s, ent = pak_fullpath_map[cand_full]
                return "existing", (src_file, fp_s, ent)
        # Eğer klasör yolu küçük bir farklılık içeriyorsa ama dosya adı PAK'ta tekil olarak mevcutsa:
        if fl in pak_name_map and len(pak_name_map[fl]) == 1:
            dp_s, fn_s, fp_s, ent = pak_name_map[fl][0]
            return "existing", (src_file, fp_s, ent)
        return "new", (src_file, norm_dir, fname, norm_full)

    # Dosya doğrudan kök klasördeyse:
    # ÖNCE PAK içinde bu isimde bir dosya var mı kontrol et! (Varsa mevcut dosyayı 1:1 günceller)
    if fl in pak_name_map:
        cands = pak_name_map[fl]
        sz = src_file.stat().st_size
        exact_sz = [c for c in cands if c[3].uncompressed_size == sz]
        dp_s, fn_s, fp_s, ent = exact_sz[0] if exact_sz else cands[0]
        return "existing", (src_file, fp_s, ent)

    # PAK'ta yoksa: CSV / bilinen Lua yolları / kullanıcının girdiği default_internal_dir
    resolved_dir = ""
    if csv_path_lookup and fl in csv_path_lookup:
        csv_rel = csv_path_lookup[fl].replace("\\", "/").strip("/")
        resolved_dir = str(PurePath(csv_rel).parent).replace("\\", "/").strip("/")
    elif fl in KNOWN_UE4_LUA_PATHS:
        resolved_dir = str(PurePath(KNOWN_UE4_LUA_PATHS[fl]).parent).replace("\\", "/").strip("/")
    elif default_internal_dir.strip():
        resolved_dir = default_internal_dir.strip()
    elif src_file.suffix.lower() in (".lua", ".luac"):
        resolved_dir = "Content/Script/client"

    norm_dir = _normalize_internal_pak_dir(resolved_dir, pak_file, ordered_dirs)
    norm_full = f"{norm_dir.rstrip('/')}/{fname}" if norm_dir else fname
    if norm_full.lower() in pak_fullpath_map:
        dp_s, fn_s, fp_s, ent = pak_fullpath_map[norm_full.lower()]
        return "existing", (src_file, fp_s, ent)

    return "new", (src_file, norm_dir, fname, norm_full)

def _load_universal_csv_lookup() -> dict:
    lookup = dict(KNOWN_UE4_LUA_PATHS)
    base = Path(BASE_DIR_NAME)
    csv_dirs = [
        base / "Pak-Tools" / "CSV_DUMPS",
        base / "Lua-Tools" / "LUA_CUSTOM" / "PUBG_CSV",
        base / "Lua-Tools" / "LUA_CUSTOM" / "BGMI_CSV",
    ]
    for cd in csv_dirs:
        if cd.exists():
            for cf in sorted(cd.glob("*.csv")):
                try:
                    with open(cf, "r", encoding="utf-8", errors="ignore") as fh:
                        for line in fh:
                            first_col = line.strip().split(",")[0].strip()
                            if first_col and ("/" in first_col or "\\" in first_col):
                                lookup.setdefault(Path(first_col).name.lower(), first_col.replace("\\", "/"))
                except Exception:
                    pass
    return lookup

def _pack_single_entry_blocks(
    pak_file,
    raw_bytes: bytes,
    target_fname: str,
    internal_full_path: str,
    mp_str: str,
    template_entry: TencentPakEntry,
    force_em: int | None,
    out_buf: bytearray,
    is_new_entry: bool = False,
) -> TencentPakEntry:
    """
    Tek bir dosyayı (sıkıştırmasız veya 64KB ZSTD/ZLIB bloklu + SM4 LCG blok permütasyonlu)
    out_buf içine yazar ve TencentPakEntry nesnesini döndürür.
    LCG permütasyonunda fiziksel blokları 0..n_chunks-1 sırasıyla diske yazar:
    - ne.offset == ne.compressed_blocks[0].start
    - ne.compressed_blocks[0..N-1] ofsetleri kesin artan (monotonic) sırada olur
    - blk.end = blk.start + unpadded_comp_len (UE4 standardı)
    - ne.content_hash = fiziksel diske yazılan şifreli verinin SHA-1 özeti
    """
    ne = _cp.copy(template_entry)
    ne.compressed_blocks = []
    pak_rel = PurePath(target_fname)

    if force_em is not None:
        em = int(force_em)
        ne.encryption_method = em
        ne.encrypted = (em != 0)
    else:
        em = getattr(template_entry, "encryption_method", 0)
        ne.encryption_method = em
        ne.encrypted = getattr(template_entry, "encrypted", em != 0)

    cm = getattr(template_entry, "compression_method", CM_NONE)
    if cm == CM_ZSTD_DICT and pak_file._zstd_dict is None:
        cm = CM_ZLIB
    if cm in (CM_ZSTD, CM_ZSTD_DICT) and ZstdCompressor is None:
        cm = CM_ZLIB
    ne.compression_method = cm
    ne.uncompressed_size = len(raw_bytes)
    ne.unk1 = getattr(template_entry, "unk1", 0)
    if is_new_entry:
        full_virtual = (mp_str.rstrip("/") + "/" + internal_full_path.lstrip("/")).lower()
        ne.unk2 = _sha1_digest(full_virtual.encode("utf-8"))
    else:
        ne.unk2 = getattr(template_entry, "unk2", b"\x00" * 20)
    ne.index_new_sep = getattr(template_entry, "index_new_sep", 0)

    if cm == CM_NONE:
        if ne.encrypted:
            cipher = pak_file._apply_encrypt_for_entry(raw_bytes, pak_rel, em)
            aligned_sz = PakCrypto.align_encrypted_content_size(len(raw_bytes), em)
            if len(cipher) < aligned_sz:
                cipher = cipher + b"\x00" * (aligned_sz - len(cipher))
        else:
            cipher = raw_bytes

        ne.offset = len(out_buf)
        ne.size = len(raw_bytes)
        ne.compressed_blocks = []
        ne.compression_block_size = 0
        ne.content_hash = _sha1_digest(cipher)
        out_buf.extend(cipher)
        return ne

    cs = template_entry.compression_block_size if getattr(template_entry, "compression_block_size", 0) > 0 else 65536
    chunks = [raw_bytes[i : i + cs] for i in range(0, len(raw_bytes), cs)]
    if not chunks:
        chunks = [b""]
    n_chunks = len(chunks)

    indices = PakCrypto.generate_block_indices(n_chunks, em if ne.encrypted else 0)
    phys_slots = [None] * n_chunks

    for logical_i, chunk in enumerate(chunks):
        compressed = PakCompression.compress_block(chunk, cm, pak_file._zstd_dict, None)
        unpadded_comp_len = len(compressed)
        if ne.encrypted:
            cipher = pak_file._apply_encrypt_for_entry(compressed, pak_rel, em)
            aligned_sz = PakCrypto.align_encrypted_content_size(unpadded_comp_len, em)
            if len(cipher) < aligned_sz:
                cipher = cipher + b"\x00" * (aligned_sz - len(cipher))
        else:
            cipher = compressed
        stored_idx = indices[logical_i]
        phys_slots[stored_idx] = (cipher, unpadded_comp_len)

    file_start_offset = len(out_buf)
    physical_blocks = []
    payload_bytes = bytearray()

    for phys_i in range(n_chunks):
        cipher, unpadded_comp_len = phys_slots[phys_i]
        blk = PakCompressedBlock.__new__(PakCompressedBlock)
        blk.start = len(out_buf)
        blk.end = blk.start + unpadded_comp_len
        out_buf.extend(cipher)
        payload_bytes.extend(cipher)
        physical_blocks.append(blk)

    ne.offset = file_start_offset
    ne.size = len(payload_bytes)
    ne.compressed_blocks = physical_blocks
    ne.compression_block_size = cs
    ne.content_hash = _sha1_digest(bytes(payload_bytes))
    return ne

def _prepare_mod_file_bytes(mod_p: Path, target_fname: str, auto_compile_lua: bool = True) -> bytes:
    raw = mod_p.read_bytes()
    if auto_compile_lua and Path(target_fname).suffix.lower() in (".lua", ".luac"):
        if len(raw) < 4 or raw[:4] != b"\x1bLua" or not is_bgmi_t24_bytecode(raw):
            comp_bytes, ok, msg = _auto_compile_lua_source_bytes(raw, target_fname)
            if ok:
                print(f"   ⚡ [LUA T24] {target_fname}: {msg}")
                return comp_bytes
            else:
                print(f"   ⚠ [LUA T24 UYARI] {target_fname}: {msg}")
    return raw


def verify_pubg_pak(
    pak_path: Path | str,
    expected_payloads: dict[str, bytes] | None = None,
    reference_pak_info: TencentPakInfo | None = None,
    verify_inplace_hash: bool = True,
    verbose: bool = True,
) -> Tuple[bool, str, dict]:
    """
    PUBG Mobile (UE4 TencentPakFile) 6-Aşamalı PAK Doğrulama Sistemi:
    1. Footer & Magic Kontrolü (ZUC Keystream ile şifre çözme, Magic=0x5A6F12E1, Version>=9)
    2. Stem-Hash (UTF-32LE CRC32) Kontrolü (.corrupted hatasını önler)
    3. İndeks Sınır (Offset/Size) ve AES-256-CBC / Simple1 Şifre Çözme Kontrolü
    4. İndeks SHA-1 Özeti (index_hash) Doğrulaması
    5. Girdi/Blok Ofset Sınırları, Monotonluk ve ZSTD Sözlük (zstddic) Kontrolü
    6. Modlu/Eklenen Dosyalar İçin Payload SHA-1 (content_hash) + SM4/LCG Şifre Çözme & ZSTD/ZLIB Açma (Round-Trip) Testi
    """
    pak_p = Path(pak_path)
    report = {
        "file": pak_p.name,
        "size": 0,
        "version": 0,
        "magic_ok": False,
        "stem_hash_ok": False,
        "index_decrypt_ok": False,
        "index_sha1_ok": False,
        "bounds_ok": False,
        "zstd_dict_ok": True,
        "payloads_verified": 0,
        "total_entries": 0,
        "errors": [],
    }
    if not pak_p.exists() or not pak_p.is_file():
        msg = f"PAK dosyası bulunamadı: {pak_p}"
        report["errors"].append(msg)
        return False, msg, report

    try:
        raw_bytes = pak_p.read_bytes()
    except Exception as e:
        msg = f"PAK okuma hatası: {e}"
        report["errors"].append(msg)
        return False, msg, report

    file_size = len(raw_bytes)
    report["size"] = file_size
    if file_size < 64:
        msg = f"PAK boyutu çok küçük ({file_size} B)"
        report["errors"].append(msg)
        return False, msg, report

    try:
        ks = PakCrypto.zuc_keystream()
    except Exception:
        ks = None

    probe_ks = ks if ks is not None else [0] * 16
    try:
        pinfo = TencentPakInfo(raw_bytes, probe_ks)
    except Exception as e:
        msg = f"Footer (TencentPakInfo) ayrıştırma hatası: {e}"
        report["errors"].append(msg)
        return False, msg, report

    version = pinfo.version
    report["version"] = version
    footer_sz = TencentPakInfo._mem_size(version)
    if file_size <= footer_sz:
        msg = f"PAK boyutu ({file_size}) footer boyutundan ({footer_sz}) küçük"
        report["errors"].append(msg)
        return False, msg, report

    # 1. Magic & Version kontrolü
    expected_magic = reference_pak_info.magic if reference_pak_info is not None else 0x5A6F12E1
    if ks is not None:
        report["magic_ok"] = (pinfo.magic == expected_magic or pinfo.magic == 0x5A6F12E1) and (1 <= version <= 32)
    else:
        report["magic_ok"] = (1 <= version <= 32)
    if not report["magic_ok"]:
        report["errors"].append(f"Geçersiz PAK Magic (0x{pinfo.magic:08X}) veya Versiyon ({version})")

    # 2. Stem-Hash (UTF-32LE CRC32) kontrolü
    expected_stem_crc = zlib.crc32(pak_p.stem.encode("utf-32le")) & 0xFFFFFFFF
    if version >= 9 and ks is not None:
        report["stem_hash_ok"] = (pinfo.stem_hash == expected_stem_crc)
        if not report["stem_hash_ok"]:
            report["errors"].append(
                f"Stem-Hash uyuşmazlığı (.corrupted riski): Beklenen=0x{expected_stem_crc:08X}, PAK=0x{pinfo.stem_hash:08X}"
            )
    else:
        report["stem_hash_ok"] = True

    # 3. İndeks sınır ve şifre çözme kontrolü
    try:
        pak_obj = TencentPakFile(pak_p, is_od=False, silent=True)
        mp_str, dirs_dict, ordered_dirs, trailing_bytes, index_plain = _parse_raw_index_exact(pak_obj)
        report["index_decrypt_ok"] = len(pak_obj._files) > 0 or len(ordered_dirs) > 0
        report["total_entries"] = len(pak_obj._files)
    except Exception as e:
        msg = f"İndeks şifre çözme / okuma hatası: {e}"
        report["errors"].append(msg)
        return False, msg, report

    idx_off = pak_obj._pak_info.index_offset
    idx_sz = pak_obj._pak_info.index_size
    if not (0 <= idx_off < file_size and idx_off + idx_sz <= file_size - footer_sz):
        report["errors"].append(
            f"İndeks sınır hatası: offset={idx_off}, size={idx_sz}, file_size={file_size}, footer={footer_sz}"
        )

    # 4. İndeks SHA-1 (index_hash) doğrulaması
    calc_idx_sha1 = _sha1_digest(index_plain)
    if version >= 6 and ks is not None:
        report["index_sha1_ok"] = (calc_idx_sha1 == pak_obj._pak_info.index_hash)
        if not report["index_sha1_ok"]:
            report["errors"].append(
                f"İndeks SHA-1 özeti uyuşmuyor: Hesaplanan={calc_idx_sha1.hex()[:16]}..., Footer={pak_obj._pak_info.index_hash.hex()[:16]}..."
            )
    else:
        report["index_sha1_ok"] = True

    # 5. Tüm girdi ve sıkıştırılmış blok sınırlarının kontrolü + ZSTD sözlük kontrolü
    bounds_err = 0
    needs_zstd_dict = False
    for f_i, ent in enumerate(pak_obj._files):
        if ent is None:
            continue
        em = getattr(ent, "encryption_method", 0)
        cm = getattr(ent, "compression_method", 0)
        if cm == CM_ZSTD_DICT:
            needs_zstd_dict = True
        if cm == CM_NONE:
            disk_sz = PakCrypto.align_encrypted_content_size(ent.size, em) if ent.encrypted else ent.size
            if ent.offset < 0 or ent.offset + disk_sz > idx_off:
                bounds_err += 1
                if bounds_err <= 3:
                    report["errors"].append(f"Girdi #{f_i} veri sınırı indeks ofsetini aşıyor (off={ent.offset}, sz={disk_sz})")
        elif ent.compressed_blocks:
            prev_start = -1
            for b_i, blk in enumerate(ent.compressed_blocks):
                raw_len = blk.end - blk.start
                disk_len = PakCrypto.align_encrypted_content_size(raw_len, em) if ent.encrypted else raw_len
                if raw_len < 0 or blk.start < 0 or blk.start + disk_len > idx_off or blk.start < prev_start:
                    bounds_err += 1
                    if bounds_err <= 3:
                        report["errors"].append(
                            f"Girdi #{f_i} Blok #{b_i} geçersiz sınır/sıra (start={blk.start}, end={blk.end})"
                        )
                prev_start = blk.start

    report["bounds_ok"] = (bounds_err == 0)
    if needs_zstd_dict and ZstdCompressionDict is not None and pak_obj._zstd_dict is None:
        report["zstd_dict_ok"] = False
        report["errors"].append("CM_ZSTD_DICT kullanan dosyalar var ancak zstddic sözlüğü yüklenemedi!")

    # 6. Değiştirilen / Eklenen Dosyalar İçin Payload SHA-1 & Round-Trip (Şifre Çözme + ZSTD/ZLIB Açma) Testi
    if expected_payloads:
        path_to_entry = {}
        name_to_entry = {}
        for dp_str, fpairs in ordered_dirs:
            if PurePath(dp_str).name == "zstddic":
                continue
            for fname, _, e_obj in fpairs:
                if e_obj is not None:
                    full_p = str(PurePath(dp_str) / fname).replace("\\", "/").lstrip("/")
                    path_to_entry[full_p.lower()] = (fname, e_obj)
                    name_to_entry[fname.lower()] = (fname, e_obj)

        fc_view = pak_obj._file_content
        for rel_key, exp_bytes in expected_payloads.items():
            clean_k = str(rel_key).replace("\\", "/").lstrip("/").lower()
            match_pair = path_to_entry.get(clean_k) or name_to_entry.get(PurePath(clean_k).name.lower())
            if not match_pair:
                report["errors"].append(f"Doğrulama: '{rel_key}' PAK indeksinde bulunamadı!")
                continue
            fname, ent = match_pair
            em = getattr(ent, "encryption_method", 0)
            cm = getattr(ent, "compression_method", 0)

            try:
                if cm == CM_NONE:
                    disk_sz = PakCrypto.align_encrypted_content_size(ent.size, em) if ent.encrypted else ent.size
                    raw_Payload = bytes(fc_view[ent.offset : ent.offset + disk_sz])
                    if verify_inplace_hash and _sha1_digest(raw_Payload) != ent.content_hash:
                        report["errors"].append(f"'{fname}' content_hash (SHA-1) uyuşmazlığı!")
                        continue
                    dec_data = PakCrypto.decrypt_block(raw_Payload, PurePath(fname), em) if ent.encrypted else raw_Payload
                    dec_data = dec_data[: ent.uncompressed_size]
                else:
                    if not ent.compressed_blocks:
                        report["errors"].append(f"'{fname}' sıkıştırılmış görünüyor ama compressed_blocks boş!")
                        continue
                    phys_payload = bytearray()
                    for blk in ent.compressed_blocks:
                        r_len = max(0, blk.end - blk.start)
                        d_len = PakCrypto.align_encrypted_content_size(r_len, em) if ent.encrypted else r_len
                        phys_payload.extend(fc_view[blk.start : blk.start + d_len])
                    if verify_inplace_hash and _sha1_digest(bytes(phys_payload)) != ent.content_hash:
                        report["errors"].append(f"'{fname}' blok payload SHA-1 (content_hash) uyuşmazlığı!")
                        continue

                    out_chunks = bytearray()
                    for x in PakCrypto.generate_block_indices(len(ent.compressed_blocks), em if ent.encrypted else 0):
                        blk = ent.compressed_blocks[x]
                        raw_comp_len = max(0, blk.end - blk.start)
                        b_data = pak_obj._peek_block_content(blk, em)
                        if ent.encrypted:
                            b_data = PakCrypto.decrypt_block(b_data, PurePath(fname), em)
                        if raw_comp_len > 0 and len(b_data) > raw_comp_len:
                            b_data = b_data[:raw_comp_len]
                        dec_chunk = PakCompression.decompress_block(b_data, pak_obj._zstd_dict, cm)
                        out_chunks.extend(dec_chunk)
                    dec_data = bytes(out_chunks[: ent.uncompressed_size])

                if len(dec_data) != len(exp_bytes) or dec_data != exp_bytes:
                    report["errors"].append(
                        f"'{fname}' Round-Trip veri doğrulaması başarısız! (Beklenen={len(exp_bytes)}B, Çözülen={len(dec_data)}B)"
                    )
                    continue
                report["payloads_verified"] += 1
            except Exception as e:
                report["errors"].append(f"'{fname}' şifre çözme/açma testi hatası: {e}")

    ok = len(report["errors"]) == 0
    if verbose:
        if ok:
            print(
                f"🛡️ [PUBG PAK DOĞRULAMA BAŞARILI] {pak_p.name} | "
                f"Ver={version} | StemCRC=0x{expected_stem_crc:08X} | "
                f"İndeks SHA-1=OK | Girdi={report['total_entries']} | "
                f"Round-Trip Test={report['payloads_verified']} dosya doğrulandı ✔"
            )
        else:
            print(f"❌ [PUBG PAK DOĞRULAMA HATASI] {pak_p.name}: " + " | ".join(report["errors"]))
    summary_msg = "OK" if ok else "; ".join(report["errors"])
    return ok, summary_msg, report

def repack_any_size(pak_file, edited_root, output_path, custom_pak_name: str = None, prefer_inplace: bool = False, force_em: int | None = None, auto_compile_lua: bool = True):
    edit_files = [p for p in Path(edited_root).rglob('*') if p.is_file()]
    if not edit_files:
        return 0

    output_path = Path(output_path)
    if custom_pak_name:
        if not custom_pak_name.lower().endswith('.pak'):
            custom_pak_name += '.pak'
        output_path = output_path.parent / custom_pak_name

    version = pak_file._pak_info.version
    orig_fc = pak_file._file_content
    mp_str, all_dirs, ordered_dirs, trailing_bytes, old_index_plain = _parse_raw_index_exact(pak_file)
    old_idx_sha1 = _sha1_digest(old_index_plain)

    entry_id_to_path = {}
    pak_fullpath_map = {}
    pak_name_map = {}
    mp_prefix = pak_file._mount_point.as_posix().strip("/")

    for dp_str, file_pairs in ordered_dirs:
        for fname, f_idx, entry_obj in file_pairs:
            if entry_obj is not None:
                full_path = str(PurePath(dp_str) / fname).replace('\\', '/').lstrip('/')
                entry_id_to_path[id(entry_obj)] = (dp_str, fname, full_path)
                if PurePath(dp_str).name != 'zstddic':
                    pak_fullpath_map[full_path.lower()] = (dp_str, fname, full_path, entry_obj)
                    if mp_prefix:
                        pak_fullpath_map[f"{mp_prefix}/{full_path}".lower()] = (dp_str, fname, full_path, entry_obj)
                    if full_path.lower().startswith("content/"):
                        pak_fullpath_map[full_path[8:].lower()] = (dp_str, fname, full_path, entry_obj)
                    pak_name_map.setdefault(fname.lower(), []).append((dp_str, fname, full_path, entry_obj))

    edited_by_entry_id = {}
    for p in edit_files:
        kind, info = _resolve_custom_file_internal_path(
            p, Path(edited_root), pak_file, ordered_dirs, pak_fullpath_map, pak_name_map
        )
        if kind == "existing":
            src_p, fp_s, ent = info
            edited_by_entry_id[id(ent)] = (src_p, fp_s, ent)

    if not edited_by_entry_id:
        return 0

    if prefer_inplace and force_em is None:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(to_long_path(pak_file._file_path), to_long_path(output_path))
        all_inplace_ok = True
        with open_long(output_path, 'r+b') as fh:
            for _, (mod_p, fp, ent) in edited_by_entry_id.items():
                if not pak_file._repack_single_file(fh, mod_p, ent):
                    all_inplace_ok = False
                    break
        if all_inplace_ok:
            if output_path.stem != Path(pak_file._file_path).stem:
                rename_pak_with_stem_hash(output_path, output_path, old_stem_override=Path(pak_file._file_path).stem)
            v_ok, v_msg, _ = verify_pubg_pak(output_path, reference_pak_info=pak_file._pak_info, verify_inplace_hash=False)
            if not v_ok:
                raise RuntimeError(f"PUBG In-Place Repack Doğrulama Hatası: {v_msg}")
            return len(edited_by_entry_id)

    new_files = []
    out_buf = bytearray()
    expected_payloads = {}

    for idx, old_entry in enumerate(pak_file._files):
        if id(old_entry) in edited_by_entry_id:
            mod_p, full_path, template = edited_by_entry_id[id(old_entry)]
            _, target_fname, _ = entry_id_to_path.get(id(old_entry), ('', mod_p.name, full_path))
            new_raw = _prepare_mod_file_bytes(mod_p, target_fname, auto_compile_lua=auto_compile_lua)
            ne = _pack_single_entry_blocks(
                pak_file, new_raw, target_fname, full_path, mp_str, template, force_em, out_buf, is_new_entry=False
            )
            expected_payloads[full_path] = new_raw
            print(f"✔ [GÜNCELLENDİ] {full_path} ({len(new_raw):,} B, EM={ne.encryption_method}, CM={ne.compression_method})")
        else:
            ne = _cp.copy(old_entry)
            ne.compressed_blocks = [_cp.copy(b) for b in getattr(old_entry, 'compressed_blocks', [])]
            em = getattr(old_entry, 'encryption_method', 0)
            cm = getattr(old_entry, 'compression_method', 0)
            if cm == CM_NONE:
                read_sz = PakCrypto.align_encrypted_content_size(old_entry.size, em) if old_entry.encrypted else old_entry.size
                ne.offset = len(out_buf)
                out_buf.extend(orig_fc[old_entry.offset: old_entry.offset + read_sz])
            elif old_entry.compressed_blocks:
                phys_start = min(b.start for b in old_entry.compressed_blocks)
                last_phys_blk = max(old_entry.compressed_blocks, key=lambda b: b.start)
                last_blk_raw_len = max(0, last_phys_blk.end - last_phys_blk.start)
                last_blk_disk_len = PakCrypto.align_encrypted_content_size(last_blk_raw_len, em) if old_entry.encrypted else last_blk_raw_len
                phys_end = last_phys_blk.start + last_blk_disk_len

                new_entry_offset = len(out_buf)
                shift = new_entry_offset - phys_start
                out_buf.extend(orig_fc[phys_start: phys_end])

                ne.offset = old_entry.offset + shift
                new_blks = []
                for ob in old_entry.compressed_blocks:
                    nb = PakCompressedBlock.__new__(PakCompressedBlock)
                    nb.start = ob.start + shift
                    nb.end = ob.end + shift
                    new_blks.append(nb)
                ne.compressed_blocks = new_blks
            else:
                ne.offset = len(out_buf)

        new_files.append(ne)

    idx_buf = bytearray(_pw_string(mp_str))
    idx_buf.extend(struct.pack('<I', len(new_files)))
    for ne in new_files:
        idx_buf.extend(_pw_entry(ne, version))
    idx_buf.extend(struct.pack('<Q', len(ordered_dirs)))
    for dp_str, file_pairs in ordered_dirs:
        idx_buf.extend(_pw_string(dp_str))
        idx_buf.extend(struct.pack('<Q', len(file_pairs)))
        for fname, f_idx, _ in file_pairs:
            idx_buf.extend(_pw_string(fname))
            idx_buf.extend(struct.pack('<i', ~f_idx if 0 <= f_idx < len(new_files) else -1))
    idx_buf.extend(trailing_bytes)

    index_plain = bytes(idx_buf)
    new_sha1 = _sha1_digest(index_plain)

    if pak_file._pak_info.index_encrypted:
        key = None
        iv = None
        for mod in (RSA_MOD_1, RSA_MOD_2):
            k_cand = PakCrypto.rsa_extract(pak_file._pak_info.packed_key, mod)
            iv_cand = PakCrypto.rsa_extract(pak_file._pak_info.packed_iv, mod)
            if k_cand and iv_cand and len(k_cand) >= 16 and len(iv_cand) >= 16:
                key, iv = k_cand, iv_cand
                break
        if key and iv and AES is not None:
            aes = AES.new(key, MODE_CBC, iv[:16])
            pad_len = (-len(index_plain)) % 16 or 16
            index_bytes = aes.encrypt(index_plain + bytes([pad_len] * pad_len))
        else:
            index_bytes = bytes(PakCrypto._encrypt_simple1(index_plain))
    else:
        index_bytes = index_plain

    new_idx_offset = len(out_buf)
    new_idx_size = len(index_bytes)
    out_buf.extend(index_bytes)

    old_stem = Path(pak_file._file_path).stem
    new_stem = output_path.stem
    new_footer = _compute_updated_footer(
        orig_fc, version, old_stem, new_stem,
        pak_file._pak_info.index_offset, pak_file._pak_info.index_size, old_idx_sha1,
        new_idx_offset, new_idx_size, new_sha1
    )
    out_buf.extend(new_footer)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open_long(output_path, 'wb') as f:
        f.write(out_buf)
    v_ok, v_msg, _ = verify_pubg_pak(output_path, expected_payloads=expected_payloads, reference_pak_info=pak_file._pak_info)
    if not v_ok:
        raise RuntimeError(f"PUBG PAK Doğrulama Hatası: {v_msg}")
    return len(edited_by_entry_id)

def repack_with_custom_files(
    pak_file,
    custom_root: Path,
    output_path: Path,
    default_internal_dir: str = "",
    custom_pak_name: str = None,
    force_em: int | None = None,
    auto_compile_lua: bool = True,
) -> Tuple[int, int]:
    """
    Hem PAK içindeki mevcut dosyaları (1:1) günceller hem de orijinal PAK'ta olmayan yeni
    dosyaları (Custom Repack) PAK'ın mount_point yapısına uygun iç klasör yoluna enjekte eder.
    """
    custom_root = Path(custom_root)
    custom_files = [p for p in sorted(custom_root.rglob('*')) if p.is_file()]
    if not custom_files:
        return 0, 0

    output_path = Path(output_path)
    if custom_pak_name:
        if not custom_pak_name.lower().endswith('.pak'):
            custom_pak_name += '.pak'
        output_path = output_path.parent / custom_pak_name

    version = pak_file._pak_info.version
    orig_fc = pak_file._file_content
    mp_str, all_dirs, ordered_dirs, trailing_bytes, old_index_plain = _parse_raw_index_exact(pak_file)
    old_idx_sha1 = _sha1_digest(old_index_plain)

    template_entry = None
    dir_template_map = {}
    entry_id_to_path = {}
    pak_fullpath_map = {}
    pak_name_map = {}
    mp_prefix = pak_file._mount_point.as_posix().strip("/")

    enc_method_counts = {}
    comp_method_counts = {}

    for dp_str, file_pairs in ordered_dirs:
        dp_clean_low = dp_str.replace("\\", "/").strip("/").lower()
        for fname, f_idx, entry_obj in file_pairs:
            if entry_obj is not None:
                if PurePath(dp_str).name != 'zstddic':
                    if template_entry is None:
                        template_entry = entry_obj
                    if dp_clean_low not in dir_template_map:
                        dir_template_map[dp_clean_low] = entry_obj
                    if entry_obj.encrypted:
                        enc_method_counts[entry_obj.encryption_method] = enc_method_counts.get(entry_obj.encryption_method, 0) + 1
                    comp_method_counts[entry_obj.compression_method] = comp_method_counts.get(entry_obj.compression_method, 0) + 1

                full_path = str(PurePath(dp_str) / fname).replace('\\', '/').lstrip('/')
                entry_id_to_path[id(entry_obj)] = (dp_str, fname, full_path)
                if PurePath(dp_str).name != 'zstddic':
                    pak_fullpath_map[full_path.lower()] = (dp_str, fname, full_path, entry_obj)
                    if mp_prefix:
                        pak_fullpath_map[f"{mp_prefix}/{full_path}".lower()] = (dp_str, fname, full_path, entry_obj)
                    if full_path.lower().startswith("content/"):
                        pak_fullpath_map[full_path[8:].lower()] = (dp_str, fname, full_path, entry_obj)
                    pak_name_map.setdefault(fname.lower(), []).append((dp_str, fname, full_path, entry_obj))

    if template_entry is None and pak_file._files:
        template_entry = pak_file._files[0]

    dominant_em = max(enc_method_counts, key=enc_method_counts.get) if enc_method_counts else 47
    dominant_cm = max(comp_method_counts, key=comp_method_counts.get) if comp_method_counts else (CM_ZSTD_DICT if pak_file._zstd_dict else CM_ZSTD)

    csv_lookup = _load_universal_csv_lookup()
    edited_by_entry_id = {}
    new_injected_items = []

    for p in custom_files:
        kind, info = _resolve_custom_file_internal_path(
            p,
            custom_root,
            pak_file,
            ordered_dirs,
            pak_fullpath_map,
            pak_name_map,
            default_internal_dir=default_internal_dir,
            csv_path_lookup=csv_lookup,
        )
        if kind == "existing":
            src_p, fp_s, ent = info
            edited_by_entry_id[id(ent)] = (src_p, fp_s, ent)
        else:
            new_injected_items.append(info)

    new_files = []
    out_buf = bytearray()
    expected_payloads = {}

    # Eğer mevcut hiçbir dosya değişmiyorsa (sadece yeni dosya enjekte ediliyorsa),
    # orijinal PAK veri bloğunu (0..index_offset) 1:1 koru ve yeni blokları sona ekle!
    if not edited_by_entry_id and new_injected_items:
        out_buf.extend(orig_fc[:pak_file._pak_info.index_offset])
        new_files = [_cp.copy(e) for e in pak_file._files]
    else:
        for idx, old_entry in enumerate(pak_file._files):
            if id(old_entry) in edited_by_entry_id:
                mod_p, full_path, template = edited_by_entry_id[id(old_entry)]
                _, target_fname, _ = entry_id_to_path.get(id(old_entry), ('', mod_p.name, full_path))
                new_raw = _prepare_mod_file_bytes(mod_p, target_fname, auto_compile_lua=auto_compile_lua)
                ne = _pack_single_entry_blocks(
                    pak_file, new_raw, target_fname, full_path, mp_str, template, force_em, out_buf, is_new_entry=False
                )
                expected_payloads[full_path] = new_raw
                print(f"✔ [MEVCUT DOSYA GÜNCELLENDİ] {full_path} ({len(new_raw):,} B, EM={ne.encryption_method}, CM={ne.compression_method})")
            else:
                ne = _cp.copy(old_entry)
                ne.compressed_blocks = [_cp.copy(b) for b in getattr(old_entry, 'compressed_blocks', [])]
                em = getattr(old_entry, 'encryption_method', 0)
                cm = getattr(old_entry, 'compression_method', 0)
                if cm == CM_NONE:
                    read_sz = PakCrypto.align_encrypted_content_size(old_entry.size, em) if old_entry.encrypted else old_entry.size
                    ne.offset = len(out_buf)
                    out_buf.extend(orig_fc[old_entry.offset: old_entry.offset + read_sz])
                elif old_entry.compressed_blocks:
                    phys_start = min(b.start for b in old_entry.compressed_blocks)
                    last_phys_blk = max(old_entry.compressed_blocks, key=lambda b: b.start)
                    last_blk_raw_len = max(0, last_phys_blk.end - last_phys_blk.start)
                    last_blk_disk_len = PakCrypto.align_encrypted_content_size(last_blk_raw_len, em) if old_entry.encrypted else last_blk_raw_len
                    phys_end = last_phys_blk.start + last_blk_disk_len

                    new_entry_offset = len(out_buf)
                    shift = new_entry_offset - phys_start
                    out_buf.extend(orig_fc[phys_start: phys_end])

                    ne.offset = old_entry.offset + shift
                    new_blks = []
                    for ob in old_entry.compressed_blocks:
                        nb = PakCompressedBlock.__new__(PakCompressedBlock)
                        nb.start = ob.start + shift
                        nb.end = ob.end + shift
                        new_blks.append(nb)
                    ne.compressed_blocks = new_blks
                else:
                    ne.offset = len(out_buf)

            new_files.append(ne)

    updated_ordered_dirs = [(dp_s, list(fpairs)) for dp_s, fpairs in ordered_dirs]
    dir_index_lookup = {dp_s.replace("\\", "/").strip("/").lower(): idx_d for idx_d, (dp_s, _) in enumerate(updated_ordered_dirs)}

    for src_p, target_dir_str, target_fname, target_full in new_injected_items:
        dir_lookup_key = target_dir_str.replace("\\", "/").strip("/").lower()
        ref_template = dir_template_map.get(dir_lookup_key, template_entry)
        synth_template = _cp.copy(ref_template)
        synth_template.encryption_method = force_em if force_em is not None else (ref_template.encryption_method if getattr(ref_template, "encrypted", False) else dominant_em)
        synth_template.encrypted = (synth_template.encryption_method != 0)
        synth_template.compression_method = getattr(ref_template, "compression_method", dominant_cm)
        if synth_template.compression_method == CM_NONE and dominant_cm != CM_NONE:
            synth_template.compression_method = dominant_cm

        new_raw = _prepare_mod_file_bytes(src_p, target_fname, auto_compile_lua=auto_compile_lua)
        ne = _pack_single_entry_blocks(
            pak_file, new_raw, target_fname, target_full, mp_str, synth_template, force_em, out_buf, is_new_entry=True
        )
        expected_payloads[target_full] = new_raw
        new_f_idx = len(new_files)
        new_files.append(ne)

        if dir_lookup_key in dir_index_lookup:
            d_i = dir_index_lookup[dir_lookup_key]
            # Aynı klasörde aynı dosya adı varsa üzerine yaz, yoksa ekle
            existing_fpairs = updated_ordered_dirs[d_i][1]
            replaced_in_dir = False
            for pair_i, (ex_fn, _, _) in enumerate(existing_fpairs):
                if ex_fn.lower() == target_fname.lower():
                    existing_fpairs[pair_i] = (ex_fn, new_f_idx, ne)
                    replaced_in_dir = True
                    break
            if not replaced_in_dir:
                existing_fpairs.append((target_fname, new_f_idx, ne))
        else:
            dir_index_lookup[dir_lookup_key] = len(updated_ordered_dirs)
            updated_ordered_dirs.append((target_dir_str, [(target_fname, new_f_idx, ne)]))

        mounted_display = f"{mp_prefix}/{target_full}" if mp_prefix else target_full
        print(f"✔ [YENİ DOSYA EKLENDİ] {target_full} (Oyun İçi Yol: {mounted_display}, {len(new_raw):,} B, EM={ne.encryption_method}, CM={ne.compression_method})")

    idx_buf = bytearray(_pw_string(mp_str))
    idx_buf.extend(struct.pack('<I', len(new_files)))
    for ne in new_files:
        idx_buf.extend(_pw_entry(ne, version))
    idx_buf.extend(struct.pack('<Q', len(updated_ordered_dirs)))
    for dp_str, file_pairs in updated_ordered_dirs:
        idx_buf.extend(_pw_string(dp_str))
        idx_buf.extend(struct.pack('<Q', len(file_pairs)))
        for fname, f_idx, _ in file_pairs:
            idx_buf.extend(_pw_string(fname))
            idx_buf.extend(struct.pack('<i', ~f_idx if 0 <= f_idx < len(new_files) else -1))
    idx_buf.extend(trailing_bytes)

    index_plain = bytes(idx_buf)
    new_sha1 = _sha1_digest(index_plain)

    if pak_file._pak_info.index_encrypted:
        key = None
        iv = None
        for mod in (RSA_MOD_1, RSA_MOD_2):
            k_cand = PakCrypto.rsa_extract(pak_file._pak_info.packed_key, mod)
            iv_cand = PakCrypto.rsa_extract(pak_file._pak_info.packed_iv, mod)
            if k_cand and iv_cand and len(k_cand) >= 16 and len(iv_cand) >= 16:
                key, iv = k_cand, iv_cand
                break
        if key and iv and AES is not None:
            aes = AES.new(key, MODE_CBC, iv[:16])
            pad_len = (-len(index_plain)) % 16 or 16
            index_bytes = aes.encrypt(index_plain + bytes([pad_len] * pad_len))
        else:
            index_bytes = bytes(PakCrypto._encrypt_simple1(index_plain))
    else:
        index_bytes = index_plain

    new_idx_offset = len(out_buf)
    new_idx_size = len(index_bytes)
    out_buf.extend(index_bytes)

    old_stem = Path(pak_file._file_path).stem
    new_stem = output_path.stem
    new_footer = _compute_updated_footer(
        orig_fc, version, old_stem, new_stem,
        pak_file._pak_info.index_offset, pak_file._pak_info.index_size, old_idx_sha1,
        new_idx_offset, new_idx_size, new_sha1
    )
    out_buf.extend(new_footer)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open_long(output_path, 'wb') as f:
        f.write(out_buf)
    v_ok, v_msg, _ = verify_pubg_pak(output_path, expected_payloads=expected_payloads, reference_pak_info=pak_file._pak_info)
    if not v_ok:
        raise RuntimeError(f"PUBG PAK Doğrulama Hatası: {v_msg}")
    return len(edited_by_entry_id), len(new_injected_items)

def build_custom_named_mini_pak(template_pak_path: Path, resolved_files: List[Tuple[Path, str]], output_pak_path: Path, force_em: int | None = None, auto_compile_lua: bool = True) -> Tuple[bool, str, int]:
    try:
        template_pak_obj = TencentPakFile(template_pak_path, is_od=True)
        version = template_pak_obj._pak_info.version
        orig_fc = template_pak_obj._file_content
        mp_str, _, ordered_dirs, trailing_bytes, old_index_plain = _parse_raw_index_exact(template_pak_obj)
        old_idx_sha1 = _sha1_digest(old_index_plain)

        template_entry = None
        zstd_dir_tuple = None
        existing_entry_map = {}

        for dp_str, file_pairs in ordered_dirs:
            if PurePath(dp_str).name == 'zstddic' and file_pairs:
                zstd_dir_tuple = (dp_str, file_pairs[0][0], file_pairs[0][2])
                continue
            for fname, _, e_obj in file_pairs:
                if e_obj is not None:
                    if template_entry is None:
                        template_entry = e_obj
                    full_p = str(PurePath(dp_str) / fname).replace('\\', '/')
                    existing_entry_map[full_p.lower()] = e_obj
                    existing_entry_map[fname.lower()] = e_obj

        if template_entry is None:
            return False, "Şablon PAK içinde geçerli dosya girdisi bulunamadı!", 0

        out_buf = bytearray()
        new_files = []
        new_ordered_dirs = []

        if zstd_dir_tuple is not None and template_pak_obj._zstd_dict is not None:
            z_dp, z_fname, z_old_e = zstd_dir_tuple
            if z_old_e is not None:
                z_ne = _cp.copy(z_old_e)
                z_em = getattr(z_old_e, 'encryption_method', 0)
                z_read_sz = PakCrypto.align_encrypted_content_size(z_old_e.size, z_em) if z_old_e.encrypted else z_old_e.size
                z_ne.offset = len(out_buf)
                out_buf.extend(orig_fc[z_old_e.offset: z_old_e.offset + z_read_sz])
                z_idx = len(new_files)
                new_files.append(z_ne)
                new_ordered_dirs.append((z_dp, [(z_fname, z_idx, z_ne)]))

        dir_to_files = {}
        expected_payloads = {}
        for src_p, target_rel_path in resolved_files:
            fp_clean = target_rel_path.replace('\\', '/').lstrip('/')
            raw_dir_part = str(PurePath(fp_clean).parent).replace('\\', '/')
            if raw_dir_part == '.':
                raw_dir_part = ''
            dir_key = _normalize_internal_pak_dir(raw_dir_part, template_pak_obj, ordered_dirs)
            fname = PurePath(fp_clean).name
            norm_full_p = f"{dir_key.rstrip('/')}/{fname}" if dir_key else fname

            ref_e = existing_entry_map.get(norm_full_p.lower()) or existing_entry_map.get(fp_clean.lower()) or existing_entry_map.get(fname.lower()) or template_entry
            new_raw = _prepare_mod_file_bytes(Path(src_p), fname, auto_compile_lua=auto_compile_lua)
            is_new = (norm_full_p.lower() not in existing_entry_map and fname.lower() not in existing_entry_map)
            ne = _pack_single_entry_blocks(
                template_pak_obj, new_raw, fname, norm_full_p, mp_str, ref_e, force_em, out_buf, is_new_entry=is_new
            )
            expected_payloads[norm_full_p] = new_raw

            f_idx = len(new_files)
            new_files.append(ne)
            dir_to_files.setdefault(dir_key, []).append((fname, f_idx, ne))

        for dp_str, fpairs in dir_to_files.items():
            new_ordered_dirs.append((dp_str, fpairs))

        idx_buf = bytearray(_pw_string(mp_str))
        idx_buf.extend(struct.pack('<I', len(new_files)))
        for ne in new_files:
            idx_buf.extend(_pw_entry(ne, version))
        idx_buf.extend(struct.pack('<Q', len(new_ordered_dirs)))
        for dp_str, fpairs in new_ordered_dirs:
            idx_buf.extend(_pw_string(dp_str))
            idx_buf.extend(struct.pack('<Q', len(fpairs)))
            for fname, f_idx, _ in fpairs:
                idx_buf.extend(_pw_string(fname))
                idx_buf.extend(struct.pack('<i', ~f_idx))
        idx_buf.extend(trailing_bytes)

        index_plain = bytes(idx_buf)
        new_sha1 = _sha1_digest(index_plain)

        if template_pak_obj._pak_info.index_encrypted:
            key = None
            iv = None
            for mod in (RSA_MOD_1, RSA_MOD_2):
                k_cand = PakCrypto.rsa_extract(template_pak_obj._pak_info.packed_key, mod)
                iv_cand = PakCrypto.rsa_extract(template_pak_obj._pak_info.packed_iv, mod)
                if k_cand and iv_cand and len(k_cand) >= 16 and len(iv_cand) >= 16:
                    key, iv = k_cand, iv_cand
                    break
            if key and iv and AES is not None:
                aes = AES.new(key, MODE_CBC, iv[:16])
                pad_len = (-len(index_plain)) % 16 or 16
                index_bytes = aes.encrypt(index_plain + bytes([pad_len] * pad_len))
            else:
                index_bytes = bytes(PakCrypto._encrypt_simple1(index_plain))
        else:
            index_bytes = index_plain

        new_idx_offset = len(out_buf)
        new_idx_size = len(index_bytes)
        out_buf.extend(index_bytes)

        old_stem = Path(template_pak_path).stem
        new_stem = Path(output_pak_path).stem
        new_footer = _compute_updated_footer(
            orig_fc, version, old_stem, new_stem,
            template_pak_obj._pak_info.index_offset, template_pak_obj._pak_info.index_size, old_idx_sha1,
            new_idx_offset, new_idx_size, new_sha1
        )
        out_buf.extend(new_footer)

        output_pak_path.parent.mkdir(parents=True, exist_ok=True)
        with open_long(output_pak_path, 'wb') as f:
            f.write(out_buf)
        v_ok, v_msg, _ = verify_pubg_pak(output_pak_path, expected_payloads=expected_payloads, reference_pak_info=template_pak_obj._pak_info)
        if not v_ok:
            return False, f"PUBG PAK Doğrulama Hatası: {v_msg}", 0
        return True, "OK", len(resolved_files)
    except Exception as e:
        return False, str(e), 0

def _serialize_string(s: str) -> bytes:
    encoded = s.encode('utf-8') + b'\x00'
    return struct.pack('<i', len(encoded)) + encoded

def _serialize_entry(buf: bytearray, entry: TencentPakEntry, version: int):
    buf.extend(entry.content_hash)
    buf.extend(struct.pack('<Q', entry.offset))
    buf.extend(struct.pack('<Q', entry.uncompressed_size))
    buf.extend(struct.pack('<I', entry.compression_method))
    buf.extend(struct.pack('<Q', entry.size))
    if version >= 5:
        buf.extend(struct.pack('B', entry.unk1))
        buf.extend(entry.unk2)
    if entry.compression_method != 0:
        buf.extend(struct.pack('<I', len(entry.compressed_blocks)))
        for blk in entry.compressed_blocks:
            buf.extend(struct.pack('<QQ', blk.start, blk.end))
    if version >= 4:
        buf.extend(struct.pack('<I', entry.compression_block_size))
        buf.extend(struct.pack('B', 1 if entry.encrypted else 0))
    if version >= 12:
        buf.extend(struct.pack('<I', entry.encryption_method))
        buf.extend(struct.pack('<I', entry.index_new_sep))

def _build_index_bytes(old_index_data: bytes, new_entries: list, version: int) -> bytes:
    buf = bytearray()
    reader = Reader(old_index_data)

    mount_len = reader.i4()
    mount_raw = old_index_data[reader._cursor - 4:reader._cursor + mount_len]
    reader._cursor += mount_len
    buf.extend(mount_raw)

    old_count = reader.u4()
    buf.extend(struct.pack('<I', old_count + len(new_entries)))

    entries_start = reader._cursor
    for _ in range(old_count):
        TencentPakEntry(reader, version)
    buf.extend(old_index_data[entries_start:reader._cursor])

    for entry, _, _ in new_entries:
        _serialize_entry(buf, entry, version)

    dir_table_raw = old_index_data[reader._cursor:]
    old_dir_count = struct.unpack_from('<Q', dir_table_raw, 0)[0]
    
    old_dir_entries = []
    dc = 8
    for _ in range(old_dir_count):
        dlen = struct.unpack_from('<i', dir_table_raw, dc)[0]
        dname_raw_bytes = dir_table_raw[dc:dc + 4 + dlen]
        dname_raw = dir_table_raw[dc+4:dc+4+dlen].decode('ascii', errors='replace').rstrip('\x00')
        dc += 4 + dlen
        dirname = PurePath(dname_raw).as_posix()
        if dname_raw.endswith('/'): dirname += '/'
        num_entries = struct.unpack_from('<Q', dir_table_raw, dc)[0]
        dc += 8
        entries_start = dc
        for _ in range(num_entries):
            flen = struct.unpack_from('<i', dir_table_raw, dc)[0]
            dc += 4 + flen + 4
        old_dir_entries.append((dname_raw_bytes, dirname, num_entries, entries_start, dc))
    
    new_dir_map = {}
    base_idx = old_count
    for idx, (_, dir_path, fname) in enumerate(new_entries):
        key = dir_path.as_posix() + '/'
        new_dir_map.setdefault(key, []).append((base_idx + idx, fname))
    
    existing_dirs = {d[1] for d in old_dir_entries}
    existing_additions = {}
    append_dirs = {}
    for key, entries in new_dir_map.items():
        if key in existing_dirs: existing_additions[key] = entries
        else: append_dirs[key] = entries
    
    buf.extend(struct.pack('<Q', old_dir_count + len(append_dirs)))
    
    for dname_raw_bytes, dirname, num_entries, entries_start, entries_end in old_dir_entries:
        additions = existing_additions.get(dirname, [])
        new_count = num_entries + len(additions)
        buf.extend(dname_raw_bytes)
        buf.extend(struct.pack('<Q', new_count))
        buf.extend(dir_table_raw[entries_start:entries_end])
        for idx, fname in additions:
            buf.extend(_serialize_string(fname))
            buf.extend(struct.pack('<i', ~idx))
    
    for dir_key, entries in append_dirs.items():
        buf.extend(_serialize_string(dir_key))
        buf.extend(struct.pack('<Q', len(entries)))
        for idx, fname in entries:
            buf.extend(_serialize_string(fname))
            buf.extend(struct.pack('<i', ~idx))

    return bytes(buf)

def _write_footer(outfh, pak_info: TencentPakInfo, index_data_encrypted: bytes, index_data_plain: bytes, data_end_offset: int, keystream: list, content_org_hash: bytes):
    version = pak_info.version
    index_offset = data_end_offset
    index_size = len(index_data_encrypted)
    if SHA1: index_hash = SHA1.new(index_data_plain).digest()
    else: index_hash = b'\x00'*20

    def enc_index_encrypted(x: int) -> int: return x ^ keystream[3] & 0xFF
    def enc_magic(x: int) -> int: return x ^ keystream[2]
    def enc_index_hash(x: bytes) -> bytes:
        key = struct.pack('<5I', *keystream[4:][:5])
        return bytes(a ^ b for a, b in zip(x, key))
    def enc_index_size(x: int) -> int: return x ^ ((keystream[10] << 32) | keystream[11])
    def enc_index_offset(x: int) -> int: return x ^ ((keystream[0] << 32) | keystream[1])
    def enc_unk(x: bytes) -> bytes:
        key = struct.pack('<8I', *keystream[7:][:8])
        return bytes(a ^ b for a, b in zip(x, key))
    def enc_stem_hash(x: int) -> int: return x ^ keystream[8]
    def enc_unk_hash(x: int) -> int: return x ^ keystream[9]

    fbuf = bytearray()
    if version >= 7: fbuf.extend(enc_unk(pak_info.unk1))
    if version >= 8:
        fbuf.extend(pak_info.packed_key)
        fbuf.extend(pak_info.packed_iv)
        fbuf.extend(pak_info.packed_index_hash)
    if version >= 9:
        fbuf.extend(struct.pack('<I', enc_stem_hash(pak_info.stem_hash)))
        fbuf.extend(struct.pack('<I', enc_unk_hash(pak_info.unk2)))
    if version >= 12: fbuf.extend(content_org_hash)
    
    fbuf.append(enc_index_encrypted(1))
    fbuf.extend(struct.pack('<I', enc_magic(pak_info.magic)))
    fbuf.extend(struct.pack('<I', version))
    fbuf.extend(enc_index_hash(index_hash))
    fbuf.extend(struct.pack('<Q', enc_index_size(index_size)))
    fbuf.extend(struct.pack('<Q', enc_index_offset(index_offset)))
    outfh.write(bytes(fbuf))

def pak_injection(pak_path: Path, inject_dir: Path, output_path: Path, target_path_prefix: str = "", compression_block_size: int = 0, show_ui: bool = False):
    pak = TencentPakFile(pak_path)
    version = pak._pak_info.version
    
    orig_idx_off = pak._pak_info.index_offset
    orig_idx_sz = pak._pak_info.index_size
    old_idx_enc = bytes(pak._file_content[orig_idx_off:][:orig_idx_sz])
    
    if pak._pak_info.index_encrypted:
        try: old_idx_dec = PakCrypto.decrypt_index(old_idx_enc, pak._pak_info)
        except: old_idx_dec = old_idx_enc
    else:
        old_idx_dec = old_idx_enc

    entry_path_map = {}
    for dir_path, files in pak._index.items():
        for name, entry in files.items():
            if entry is not None:
                for idx, fe in enumerate(pak._files):
                    if fe is entry:
                        entry_path_map[idx] = (dir_path, name)
                        break

    old_entries = []
    for idx, fe in enumerate(pak._files):
        if idx in entry_path_map:
            dp, nm = entry_path_map[idx]
            old_entries.append((fe, dp, nm))

    data_end = orig_idx_off

    enc_counts = {}
    comp_counts = {}
    for entry, _, _ in old_entries:
        if entry.encrypted:
            enc_counts[entry.encryption_method] = enc_counts.get(entry.encryption_method, 0) + 1
        comp_counts[entry.compression_method] = comp_counts.get(entry.compression_method, 0) + 1
        
    injection_enc_method = max(enc_counts, key=enc_counts.get) if enc_counts else EM_SM4_NEW_BASE
    injection_comp_method = max(comp_counts, key=comp_counts.get) if comp_counts else CM_ZSTD

    block_sizes = {}
    for entry, _, _ in old_entries:
        if entry.compression_block_size > 0:
            block_sizes[entry.compression_block_size] = block_sizes.get(entry.compression_block_size, 0) + 1
    if not compression_block_size:
        compression_block_size = max(block_sizes, key=block_sizes.get) if block_sizes else 65536

    inject_files = []
    for p in sorted(inject_dir.rglob("*")):
        if not p.is_file(): continue
        rel = p.relative_to(inject_dir)
        if target_path_prefix:
            target_entry = PurePath(target_path_prefix) / rel
        else:
            target_entry = rel
        inject_files.append((p, target_entry))

    if not inject_files: return

    new_data_blocks = []
    new_entries = []
    cursor = data_end

    for src_path, target_path in inject_files:
        name = target_path.name
        dir_path = target_path.parent
        
        if show_ui:
            panel_text = (
                f"[bold cyan]Repacking:[/] [bold white]{name}[/]\n"
                f"[bold yellow]Target Entry:[/] [bold green]{target_path.as_posix()}[/]\n"
                f"[bold bright_blue]Encryption Method Applied:[/] [bold cyan]{0 if injection_enc_method == 0 else injection_enc_method}[/]"
            )
            console.print(Panel(panel_text, border_style=get_banner_color(), box=box.SQUARE))

        file_content = src_path.read_bytes()
        file_size = len(file_content)

        if file_size <= compression_block_size:
            block_size = file_size if injection_comp_method != CM_NONE else 0
            num_blocks = 1
        else:
            block_size = compression_block_size
            num_blocks = (file_size + block_size - 1) // block_size

        blocks = []
        total_encrypted = 0
        for i in range(num_blocks):
            chunk_start = i * block_size if injection_comp_method != CM_NONE else 0
            chunk_end = min(chunk_start + block_size, file_size) if injection_comp_method != CM_NONE else file_size
            chunk = file_content[chunk_start:chunk_end]

            compressed = PakCompression.compress_block(chunk, injection_comp_method, pak._zstd_dict, None)

            if injection_enc_method != 0:
                cipher = pak._apply_encrypt_for_entry(compressed, target_path, injection_enc_method)
                aligned_size = PakCrypto.align_encrypted_content_size(len(cipher), injection_enc_method)
                if aligned_size > len(cipher):
                    cipher += b'\x00' * (aligned_size - len(cipher))
            else:
                cipher = compressed

            blk_start = cursor + total_encrypted
            blk_end = blk_start + len(cipher)
            blk = PakCompressedBlock.__new__(PakCompressedBlock)
            blk.start = blk_start
            blk.end = blk_end
            blocks.append(blk)
            total_encrypted += len(cipher)
            new_data_blocks.append(cipher)

        all_encrypted = b''.join(new_data_blocks[-len(blocks):])
        entry = TencentPakEntry.__new__(TencentPakEntry)
        if SHA1: entry.content_hash = SHA1.new(all_encrypted).digest()
        else: entry.content_hash = b'\x00'*20
        entry.offset = cursor
        entry.uncompressed_size = file_size
        entry.compression_method = injection_comp_method
        entry.size = total_encrypted
        entry.unk1 = 0
        entry.unk2 = b'\x00' * 20
        entry.compressed_blocks = blocks
        entry.compression_block_size = block_size
        entry.encrypted = injection_enc_method != 0
        entry.encryption_method = injection_enc_method
        entry.index_new_sep = 0

        new_entries.append((entry, dir_path, name))
        cursor += total_encrypted

    index_plain = _build_index_bytes(old_idx_dec, new_entries, version)

    if pak._pak_info.index_encrypted:
        key = PakCrypto.rsa_extract(pak._pak_info.packed_key, RSA_MOD_1)
        iv = PakCrypto.rsa_extract(pak._pak_info.packed_iv, RSA_MOD_1)
        aes = AES.new(key, MODE_CBC, iv[:16])
        pad_len = (-len(index_plain)) % 16 or 16
        index_encrypted = aes.encrypt(index_plain + bytes([pad_len] * pad_len))
    else:
        index_encrypted = index_plain

    content_org_hash = pak._pak_info.content_org_hash

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, 'wb') as outfh:
        outfh.write(bytes(pak._file_content[:data_end]))
        for blk in new_data_blocks:
            outfh.write(blk)
        index_offset = outfh.tell()
        outfh.write(index_encrypted)
        _write_footer(outfh, pak._pak_info, index_encrypted, index_plain, index_offset, PakCrypto.zuc_keystream(), content_org_hash)

def human_size(num_bytes: int) -> str:
    if num_bytes is None:
        return "N/A"
    num_bytes = int(num_bytes)
    for unit in ("B", "KB", "MB", "GB", "TB"):
        if abs(num_bytes) < 1024.0:
            if unit == "B":
                return f"{num_bytes} B"
            return f"{num_bytes:,.2f} {unit}"
        num_bytes /= 1024.0
    return f"{num_bytes:,.2f} PB"

def _lua_obf_string(s: str) -> str:
    if not s:
        return '""'
    return "_._0x1(" + ").._._0x1(".join(str(ord(ch)) for ch in s) + ")"

def _lua_obfuscate_code(code: str) -> str:
    def _repl_dq(m):
        return _lua_obf_string(m.group(1))
    def _repl_sq(m):
        return _lua_obf_string(m.group(1))
    code = re.sub(r'"((?:[^"\\]|\\.)*)"', _repl_dq, code)
    code = re.sub(r"'((?:[^'\\]|\\.)*)'", _repl_sq, code)
    code = code.replace("print(", "_G[_._0x1(112).._._0x1(114).._._0x1(105).._._0x1(110).._._0x1(116)](")
    return code

def _lua_wrap_header(obf_code: str) -> str:
    header = (
        "local _ = {}\n"
        "_._0x1 = string.char\n\n"
    )
    return header + obf_code + "\n"

def _lua_encrypt_file(in_path, out_path):
    try:
        with open(in_path, "r", encoding="utf-8", errors="replace") as f:
            code = f.read()
    except Exception as e:
        return False, str(e)
    try:
        obf = _lua_obfuscate_code(code)
        result = _lua_wrap_header(obf)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(result)
        return True, ""
    except Exception as e:
        return False, str(e)

def _lua_decrypt_file(in_path, out_path):
    try:
        with open(in_path, "r", encoding="utf-8", errors="replace") as f:
            code = f.read()
    except Exception as e:
        return False, str(e)
    lines = code.split("\n")
    clean_lines = []
    for ln in lines:
        if ln.startswith("local _ = {}"):
            continue
        if ln.startswith("local _ = {}"):
            continue
        if ln.startswith("_._0x1 = string.char"):
            continue
        clean_lines.append(ln)
    code = "\n".join(clean_lines)
    def _repl_chunks(m):
        nums = re.findall(r'_\._0x1\((\d+)\)', m.group(0))
        try:
            s = "".join(chr(int(n)) for n in nums)
        except Exception:
            return m.group(0)
        s = s.replace("\\", "\\\\").replace('"', '\\"')
        return '"' + s + '"'
    code = code.replace(
        '_G[_._0x1(112).._._0x1(114).._._0x1(105).._._0x1(110).._._0x1(116)]', 'print')
    code = re.sub(r'_\._0x1\(\d+\)(?:\.\._\._0x1\(\d+\))*', _repl_chunks, code)
    code = re.sub(r'\n{3,}', '\n\n', code).strip() + "\n"
    try:
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(code)
        return True, ""
    except Exception as e:
        return False, str(e)

@security_guard
def run_lua_enc_dec():
    b_color = get_banner_color()
    lenc_base = Path(BASE_DIR_NAME) / "Lua-Tools"
    lua_dir = lenc_base / "Editted-Lua-File"
    enc_dir = lenc_base / "Lua-Encrypted"
    dec_dir = lenc_base / "Lua-Decrypted"
    reports_dir = lenc_base / "Reports"
    for _d in [lua_dir, enc_dir, dec_dir, reports_dir]:
        os.makedirs(to_long_path(_d), exist_ok=True)

    def _do_encrypt():
        files = [f for f in lua_dir.rglob("*.lua") if f.is_file()]
        if not files:
            console.print(Panel("[bold red]❌ No .lua files found in 'Lua/' folder[/bold red]", border_style="red", box=box.ROUNDED))
            return
        console.clear()
        print_banner_and_header()
        report_lines = []
        ok_count = 0
        for filepath in files:
            fname = os.path.basename(filepath)
            out_path = enc_dir / fname
            in_size = os.path.getsize(filepath)
            t0 = time.time()
            success, err = _lua_encrypt_file(str(filepath), str(out_path))
            elapsed = time.time() - t0
            if success:
                ok_count += 1
                report_lines.append(f"  OK {fname}  {in_size/1024:.1f}K -> {os.path.getsize(out_path)/1024:.1f}K  {elapsed:.2f}s")
                console.print(f"[bold green]✔ ENCRYPTED:[/] [bold white]{fname}[/]")
            else:
                report_lines.append(f"  ERR {fname}  {err}")
                console.print(f"[bold red]✘ FAILED:[/] [bold white]{fname}[/] [dim]{err[:40]}[/]")
        console.print(Align.center(Panel(
            f"[bold green]✅ ENCRYPT COMPLETE[/bold green]\n"
            f"[white]Success: {ok_count}  Failed: {len(files)-ok_count}[/white]\n"
            f"[dim]Output: {enc_dir}[/dim]",
            title=f"[#555555 on {b_color}] 𝕃𝕌𝔸 𝔼ℕℂ𝕐ℙ𝕋𝕀𝕆ℕ [/]", title_align="center",
            border_style=b_color, box=box.ROUNDED, style="on #1a0810", width=76
        ), vertical="middle"))
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        with open(reports_dir / f'report_encrypt_{ts}.txt', 'w', encoding='utf-8') as f:
            f.write("ATTC Obfuscator - Encrypt Report\n")
            f.write(''.join(report_lines) + f"\nTotal: {ok_count}/{len(files)} success\n")

    def _do_decrypt():
        files = [f for f in enc_dir.rglob("*.lua") if f.is_file()]
        src_label = "ENC_Lua"
        if not files:
            files = [f for f in lua_dir.rglob("*.lua") if f.is_file()]
            src_label = "Lua"
        if not files:
            console.print(Panel("[bold red]❌ No .lua files found in 'ENC_Lua/' or 'Lua/' folder[/bold red]", border_style="red", box=box.ROUNDED))
            return
        console.clear()
        print_banner_and_header()
        report_lines = []
        ok_count = 0
        for filepath in files:
            fname = os.path.basename(filepath)
            out_path = dec_dir / fname
            in_size = os.path.getsize(filepath)
            t0 = time.time()
            success, err = _lua_decrypt_file(str(filepath), str(out_path))
            elapsed = time.time() - t0
            if success:
                ok_count += 1
                report_lines.append(f"  OK {fname}  {in_size/1024:.1f}K -> {os.path.getsize(out_path)/1024:.1f}K  {elapsed:.2f}s")
                console.print(f"[bold green]✔ DECRYPTED:[/] [bold white]{fname}[/]")
            else:
                report_lines.append(f"  ERR {fname}  {err}")
                console.print(f"[bold red]✘ FAILED:[/] [bold white]{fname}[/] [dim]{err[:40]}[/]")
        console.print(Align.center(Panel(
            f"[bold green]✅ DECRYPT COMPLETE[/bold green]\n"
            f"[white]Success: {ok_count}  Failed: {len(files)-ok_count}[/white]\n"
            f"[dim]Output: {dec_dir}[/dim]",
            title=f"[#555555 on {b_color}] 𝕃𝕌𝔸 𝔻𝔼ℂ𝕐ℙ𝕋𝕀𝕆ℕ [/]", title_align="center",
            border_style=b_color, box=box.ROUNDED, style="on #1a0810", width=76
        ), vertical="middle"))
        ts = datetime.now().strftime('%Y%m%d_%H%M%S')
        with open(reports_dir / f'report_decrypt_{ts}.txt', 'w', encoding='utf-8') as f:
            f.write("ATTC Obfuscator - Decrypt Report\n")
            f.write(''.join(report_lines) + f"\nTotal: {ok_count}/{len(files)} success\n")

    while True:
        console.clear()
        print_banner_and_header()
        print_user_profile()
        enc_menu = Table(show_header=True, header_style=f"bold black on {b_color}", box=box.DOUBLE_EDGE,
                         title=f"[reverse] 📜 LUA ENC / DEC - ATTC OBFUSCATOR [/]", border_style=b_color, expand=True)
        enc_menu.add_column("𝐎𝐏𝐓", style="bold yellow", justify="center", width=5)
        enc_menu.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}", width=24)
        enc_menu.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="bold white", ratio=1)
        enc_menu.add_row(f"[bold yellow]1[/]", f"[bold {b_color}]LUA ENCRYPT[/]", "Lua/ -> ENC_Lua (Obfuscated)")
        enc_menu.add_row(f"[bold yellow]2[/]", f"[bold {b_color}]LUA DECRYPT[/]", "ENC_Lua -> DEC_Lua (Source)")
        enc_menu.add_row("[bold red]0[/]", "[bold red]BACK[/]", "Return to Lua Menu")
        console.print(Align.center(Panel(
            enc_menu,
            title=f"[#555555 on {b_color}] 🚨 𝕃𝕌𝔸 𝕄𝕆𝔻𝕀𝔽𝕀𝔼ℝ [/]",
            border_style=b_color, box=box.ROUNDED, padding=(1, 2), width=76, style="on #1a0810",
        )))
        ch = Prompt.ask(f"[bold {b_color}]{to_fancy('SELECT OPTION')}[/]")
        if ch == "1":
            _do_encrypt()
            Prompt.ask("\n[bold bright_blue]Press Enter to continue...[/]", default="")
        elif ch == "2":
            _do_decrypt()
            Prompt.ask("\n[bold bright_blue]Press Enter to continue...[/]", default="")
        elif ch == "0":
            return

@security_guard
def run_lua_encrypt_tool():
    run_lua_enc_dec()

def _format_custom_pak_filename(user_input: str, template_pak_name: str = "") -> str:
    raw = user_input.strip()
    if not raw:
        raw = "attc"
    if raw.lower().endswith(".pak"):
        return raw
    ver_match = re.search(r'(\d+\.\d+\.\d+\.\d+)', template_pak_name)
    ver_str = ver_match.group(1) if ver_match else "4.6.0.21525"
    if re.search(r'\d+\.\d+\.\d+\.\d+', raw):
        return raw + ".pak"
    clean_tag = re.sub(r'^res_|^game_patch_', '', raw, flags=re.I).strip('_')
    return f"res_{clean_tag}_{ver_str}.pak"

def _collect_candidate_paks() -> List[Path]:
    base = Path(BASE_DIR_NAME)
    search_dirs = [
        base / "Pak-Tools" / ORGNAL_DIR,
    ]
    seen = set()
    paks = []
    for d in search_dirs:
        if d.exists():
            for f in sorted(d.iterdir()):
                if f.is_file() and f.suffix.lower() in ('.pak', '.obb'):
                    rp = str(f.resolve())
                    if rp not in seen:
                        seen.add(rp)
                        paks.append(f)
    return paks

def _collect_candidate_mod_files() -> List[Path]:
    base = Path(BASE_DIR_NAME)
    search_dirs = [
        base / "Pak-Tools" / EDITED_DIR,
        base / "Lua-Tools" / "Editted-Lua-File",
        base / "Lua-Tools" / "Repack-Lua-Result",
    ]
    seen = set()
    mods = []
    for d in search_dirs:
        if d.exists():
            for f in sorted(d.rglob('*')):
                if f.is_file():
                    rp = str(f.resolve())
                    if rp not in seen:
                        seen.add(rp)
                        mods.append(f)
    return mods

@security_guard
def run_original_1to1_repack_tool():
    b_color = get_banner_color()
    base = Path(BASE_DIR_NAME)
    out_dir_main = base / "Pak-Tools" / REPACK_DIR
    out_dir_lua  = base / "LUA_TOOL" / "LUA_ANY_SIZE" / "REPACK_MOD"
    os.makedirs(to_long_path(out_dir_main), exist_ok=True)
    os.makedirs(to_long_path(out_dir_lua), exist_ok=True)

    while True:
        console.clear()
        print_banner_and_header()
        print_user_profile()

        info_panel = Panel(
            f"[bold {b_color}]⚡ ATTC 1:1 ORİJİNAL REPACK MOTORU (GAME NATIVE REPACK) ⚡[/bold {b_color}]\\n"
            "[white]• Orijinal _files indeks sırasını (0..N-1) ve [bold cyan]zstddic[/bold cyan] sözlüğünü birebir korur.\\n"
            "• UE4 ZSTD/ZLIB standardına uygun [bold green]unpadded block.end[/bold green] ve [bold green]SM4 LCG blok permütasyonu[/bold green] uygular.\\n"
            "• Footer [bold yellow]stem_hash (UTF-32LE CRC32)[/bold yellow], [bold yellow]index_hash (SHA-1)[/bold yellow] ve [bold yellow]AES-256-CBC[/bold yellow] indeksini 1:1 imzalar.[/white]",
            title=f"[bold black on {b_color}] 🛠️ 1:1 ORİJİNAL REPACK SİSTEMİ [/]",
            border_style=b_color,
            box=box.HEAVY
        )
        console.print(info_panel)

        paks = _collect_candidate_paks()
        if not paks:
            console.print(Panel(
                "[bold red]❌ Hiçbir klasörde Orijinal .pak / .obb bulunamadı![/bold red]\\n"
                f"[yellow]Lütfen orijinal .pak dosyanızı şu klasörlerden birine koyun:[/yellow]\\n"
                f"  • [cyan]{(base / 'LUA_TOOL' / 'LUA_ANY_SIZE' / 'ORGNAL_PAK').resolve()}[/cyan]\\n"
                f"  • [cyan]{(base / 'Pak-Tools' / ORGNAL_DIR).resolve()}[/cyan]",
                border_style="red", box=box.HEAVY
            ))
            Prompt.ask("\\n[bold white]Geri dönmek için Enter'a basın...[/bold white]", default="")
            return

        mod_files = _collect_candidate_mod_files()
        if not mod_files:
            console.print(Panel(
                "[bold red]❌ Paketlenecek düzenlenmiş (modlu) dosya bulunamadı![/bold red]\\n"
                f"[yellow]Lütfen modlu dosyalarınızı (ör. file_util.lua) şu klasörlerden birine koyun:[/yellow]\\n"
                f"  • [cyan]{(base / 'LUA_TOOL' / 'LUA_ANY_SIZE' / 'EDIT_LUA').resolve()}[/cyan]\\n"
                f"  • [cyan]{(base / 'Pak-Tools' / EDITED_DIR).resolve()}[/cyan]",
                border_style="red", box=box.HEAVY
            ))
            Prompt.ask("\\n[bold white]Geri dönmek için Enter'a basın...[/bold white]", default="")
            return

        console.print(files_available_panel(paks, folder_label="1:1 Orijinal Repack İçin Taban PAK Seçin"))
        pak_pick = Prompt.ask(
            f"[bold {b_color}]Taban PAK numarasını seçin (0 = Geri)[/bold {b_color}]",
            choices=["0"] + [str(i) for i in range(1, len(paks) + 1)],
            default="1"
        )
        if pak_pick == "0":
            return
        target_pak = paks[int(pak_pick) - 1]

        mod_tbl = Table(box=box.SQUARE, expand=True, border_style="cyan")
        mod_tbl.add_column("No.", style="bold cyan", width=4, justify="right")
        mod_tbl.add_column("Modlu Dosya Adı", style="bold white")
        mod_tbl.add_column("Boyut", style="bold yellow", justify="right")
        mod_tbl.add_column("Kaynak Klasör", style="dim white")
        for i, mf in enumerate(mod_files, 1):
            mod_tbl.add_row(str(i), mf.name, f"{mf.stat().st_size:,} B", mf.parent.name)
        console.print(Panel(mod_tbl, title="[bold cyan]📂 Paketlenecek Modlu Dosyalar[/bold cyan]", border_style="cyan", box=box.HEAVY))

        sel = Prompt.ask(
            f"[bold {b_color}]Paketlenecek dosya numarası (ör: 1,2), 'all' (tümü) veya '0' (İptal)[/bold {b_color}]",
            default="all"
        )
        if sel.strip() == "0":
            continue
        selected_mods = []
        if sel.strip().lower() == "all":
            selected_mods = mod_files
        else:
            for part in sel.split(","):
                if part.strip().isdigit():
                    idx = int(part.strip()) - 1
                    if 0 <= idx < len(mod_files):
                        selected_mods.append(mod_files[idx])
        if not selected_mods:
            continue

        mode_choice = Prompt.ask(
            f"[bold {b_color}]Mod Seçin: [1] 1:1 Tam Yeniden İnşa | [2] Yuva İçi (In-Place) | [3] EM=47 İle 1:1 Repack (SM4 EM=47)[/bold {b_color}]",
            choices=["1", "2", "3"],
            default="3"
        )
        prefer_inplace = (mode_choice == "2")
        force_em_val = 47 if mode_choice == "3" else None

        temp_dir = base / "LUA_TOOL" / "Temp_1to1_Repack"
        if temp_dir.exists():
            shutil.rmtree(to_long_path(temp_dir))
        temp_dir.mkdir(parents=True, exist_ok=True)
        for mf in selected_mods:
            shutil.copy2(to_long_path(mf), to_long_path(temp_dir / mf.name))

        out_pak_1 = out_dir_lua / target_pak.name
        out_pak_2 = out_dir_main / target_pak.name

        try:
            with console.status(f"[bold cyan]⚙️ {target_pak.name} 1:1 Orijinal Motorla Paketleniyor...[/bold cyan]"):
                pak_obj = TencentPakFile(target_pak)
                repacked_cnt = repack_any_size(pak_obj, temp_dir, out_pak_1, prefer_inplace=prefer_inplace, force_em=force_em_val)
                if repacked_cnt > 0:
                    shutil.copy2(to_long_path(out_pak_1), to_long_path(out_pak_2))
        except Exception as e:
            console.print(Panel(f"[bold red]❌ 1:1 Repack Hatası: {e}[/bold red]", border_style="red", box=box.HEAVY))
            repacked_cnt = 0
        finally:
            if temp_dir.exists():
                shutil.rmtree(to_long_path(temp_dir))

        if repacked_cnt > 0:
            stem_crc = zlib.crc32(out_pak_1.stem.encode('utf-32le')) & 0xFFFFFFFF
            console.print(Panel(
                f"[bold green]✅ 1:1 ORİJİNAL REPACK BAŞARIYLA TAMAMLANDI![/bold green]\\n\\n"
                f"[bold cyan]❖ Taban PAK        :[/bold cyan] [bold white]{target_pak.name}[/bold white]\\n"
                f"[bold cyan]❖ Paketlenen Dosya :[/bold cyan] [bold yellow]{repacked_cnt} adet[/bold yellow]\\n"
                f"[bold cyan]❖ Stem Hash (CRC32):[/bold cyan] [bold green]0x{stem_crc:08X} (Doğrulandı)[/bold green]\\n"
                f"[bold cyan]❖ Çıktı Konumu 1   :[/bold cyan] [white]{out_pak_1.resolve()}[/white]\\n"
                f"[bold cyan]❖ Çıktı Konumu 2   :[/bold cyan] [white]{out_pak_2.resolve()}[/white]",
                title="[bold black on green] ⚡ 1:1 ORİJİNAL REPACK BAŞARILI ⚡ [/]",
                border_style="green",
                box=box.HEAVY
            ))
        else:
            console.print(Panel(
                "[bold red]❌ Seçilen modlu dosyalar taban PAK içindeki hiçbir dosya adıyla eşleşmedi![/bold red]\\n"
                "[yellow]İpucu: PAK içinde olmayan yeni dosyaları eklemek veya özel isimli mini PAK yapmak için 'Özel İsimli PAK Sistemi'ni kullanın.[/yellow]",
                border_style="red", box=box.HEAVY
            ))

        Prompt.ask("\\n[bold white]Devam etmek için Enter'a basın...[/bold white]", default="")
        return

@security_guard
def run_custom_named_pak_tool():
    b_color = get_banner_color()
    base = Path(BASE_DIR_NAME)
    custom_out_dir = base / "CUSTOM_NAMED_PAKS"
    lua_mod_repack = base / "LUA_TOOL" / "LUA_ANY_SIZE" / "REPACK_MOD"
    os.makedirs(to_long_path(custom_out_dir), exist_ok=True)
    os.makedirs(to_long_path(lua_mod_repack), exist_ok=True)

    while True:
        console.clear()
        print_banner_and_header()
        print_user_profile()

        sub_tbl = Table(
            show_header=True,
            header_style=f"bold black on {b_color}",
            box=box.DOUBLE_EDGE,
            border_style=b_color,
            expand=True,
            title=f"[reverse]  🏷️ ATTC ÖZEL İSİMLİ PAK SİSTEMİ (CUSTOM PAK ENGINE)  [/]"
        )
        sub_tbl.add_column("OPT", style="bold yellow", justify="center", width=5)
        sub_tbl.add_column("İŞLEM MODU", style=f"bold {b_color}", width=34)
        sub_tbl.add_column("AÇIKLAMA", style="bold white", ratio=1)

        sub_tbl.add_row(
            "1",
            "ÖZEL İSİMLİ TAM REPACK",
            "Taban PAK + Modlu Dosyaları 1:1 paketler ve özel isminizi (ör: res_attc_...) footer stem_hash'e imzalar"
        )
        sub_tbl.add_row(
            "2",
            "ÖZEL İSİMLİ MİNİ PAK ÜRETİCİ",
            "Sadece modlu dosyalarınızdan (+ zstddic sözlüğünden) sıfırdan özel isimli hafif PAK üretir"
        )
        sub_tbl.add_row(
            "3",
            "MEVCUT PAK İSMİNİ DEĞİŞTİR & İMZALA",
            "Hazır bir .pak dosyasının adını değiştirip UTF-32LE CRC32 stem_hash imzasını günceller (.corrupted önler)"
        )
        sub_tbl.add_row(
            "0",
            "[bold red]GERİ DÖN[/bold red]",
            "[dim red]Önceki menüye dön[/dim red]"
        )

        console.print(Panel(sub_tbl, border_style=b_color, box=box.HEAVY))
        choice = Prompt.ask(f"[bold {b_color}]Seçiminiz (1-3, 0 = Geri)[/bold {b_color}]", choices=["0", "1", "2", "3"], default="1")

        if choice == "0":
            return

        paks = _collect_candidate_paks()
        if choice == "3":
            extra_dirs = [
                lua_mod_repack,
                base / "LUA_TOOL" / "MOD_REPACK",
                base / "Pak-Tools" / REPACK_DIR,
                custom_out_dir,
            ]
            seen = {str(p.resolve()) for p in paks}
            for ed in extra_dirs:
                if ed.exists():
                    for f in sorted(ed.iterdir()):
                        if f.is_file() and f.suffix.lower() in ('.pak', '.obb'):
                            rp = str(f.resolve())
                            if rp not in seen:
                                seen.add(rp)
                                paks.append(f)

        if not paks:
            console.print(Panel(
                "[bold red]❌ İşlem yapılacak .pak dosyası bulunamadı![/bold red]\\n"
                f"[yellow]Lütfen .pak dosyanızı şu klasöre koyun:[/yellow] [cyan]{(base / 'LUA_TOOL' / 'LUA_ANY_SIZE' / 'ORGNAL_PAK').resolve()}[/cyan]",
                border_style="red", box=box.HEAVY
            ))
            Prompt.ask("\\n[bold white]Devam etmek için Enter'a basın...[/bold white]", default="")
            continue

        console.print(files_available_panel(paks, folder_label="Şablon / Kaynak PAK Dosyasını Seçin"))
        pak_pick = Prompt.ask(
            f"[bold {b_color}]PAK numarasını seçin (0 = İptal)[/bold {b_color}]",
            choices=["0"] + [str(i) for i in range(1, len(paks) + 1)],
            default="1"
        )
        if pak_pick == "0":
            continue
        target_pak = paks[int(pak_pick) - 1]

        ver_match = re.search(r'(\\d+\\.\\d+\\.\\d+\\.\\d+)', target_pak.name)
        detected_ver = ver_match.group(1) if ver_match else "4.6.0.21525"
        default_custom_name = f"res_attc_{detected_ver}.pak"

        console.print(Panel(
            f"[bold cyan]💡 ÖZEL İSİM FORMATI İPUCU:[/bold cyan]\\n"
            f"• Sadece kendi kodunuzu (ör: [bold yellow]attc[/bold yellow]) yazarsanız otomatik olarak [bold green]{default_custom_name}[/bold green] yapılır.\\n"
            f"• Veya tam dosya adını (ör: [bold green]res_attc_4.6.0.21525.pak[/bold green] ya da [bold green]res_attc_4.6.1.21594.pak[/bold green]) doğrudan yazabilirsiniz.",
            border_style="cyan", box=box.ROUNDED
        ))
        raw_name_input = Prompt.ask(
            f"[bold {b_color}]Yeni Özel PAK İsmini Girin[/bold {b_color}]",
            default=default_custom_name
        )
        final_pak_name = _format_custom_pak_filename(raw_name_input, target_pak.name)
        out_pak_custom = custom_out_dir / final_pak_name
        out_pak_lua    = lua_mod_repack / final_pak_name

        if choice == "3":
            ok, msg, old_crc, new_crc = rename_pak_with_stem_hash(target_pak, out_pak_custom)
            if ok:
                shutil.copy2(to_long_path(out_pak_custom), to_long_path(out_pak_lua))
                console.print(Panel(
                    f"[bold green]✅ ÖZEL İSİMLİ PAK İMZALANDI VE OLUŞTURULDU![/bold green]\\n\\n"
                    f"[bold cyan]❖ Eski PAK Adı     :[/bold cyan] [white]{target_pak.name}[/white] [dim](CRC32: 0x{old_crc:08X})[/dim]\\n"
                    f"[bold cyan]❖ Yeni Özel PAK Adı:[/bold cyan] [bold yellow]{final_pak_name}[/bold yellow] [bold green](CRC32: 0x{new_crc:08X})[/bold green]\\n"
                    f"[bold cyan]❖ Footer Stem-Hash :[/bold cyan] [bold green]UTF-32LE CRC32 ^ ZUC Keystream[8] İmzalandı (.corrupted Korumalı)[/bold green]\\n"
                    f"[bold cyan]❖ Çıktı Konumu 1   :[/bold cyan] [white]{out_pak_custom.resolve()}[/white]\\n"
                    f"[bold cyan]❖ Çıktı Konumu 2   :[/bold cyan] [white]{out_pak_lua.resolve()}[/white]",
                    title="[bold black on green] 🏷️ ÖZEL İSİM & STEM-HASH BAŞARILI 🏷️ [/]",
                    border_style="green", box=box.HEAVY
                ))
            else:
                console.print(Panel(f"[bold red]❌ İsim değiştirme hatası: {msg}[/bold red]", border_style="red", box=box.HEAVY))
            Prompt.ask("\\n[bold white]Devam etmek için Enter'a basın...[/bold white]", default="")
            continue

        mod_files = _collect_candidate_mod_files()
        if not mod_files:
            console.print(Panel(
                "[bold red]❌ Paketlenecek modlu dosya bulunamadı![/bold red]\\n"
                f"[yellow]Lütfen modlu dosyalarınızı (ör: file_util.lua) şu klasöre atın:[/yellow]\\n"
                f"[cyan]{(base / 'LUA_TOOL' / 'LUA_ANY_SIZE' / 'EDIT_LUA').resolve()}[/cyan]",
                border_style="red", box=box.HEAVY
            ))
            Prompt.ask("\\n[bold white]Devam etmek için Enter'a basın...[/bold white]", default="")
            continue

        mod_tbl = Table(box=box.SQUARE, expand=True, border_style="cyan")
        mod_tbl.add_column("No.", style="bold cyan", width=4, justify="right")
        mod_tbl.add_column("Modlu Dosya Adı", style="bold white")
        mod_tbl.add_column("Boyut", style="bold yellow", justify="right")
        mod_tbl.add_column("Klasör", style="dim white")
        for i, mf in enumerate(mod_files, 1):
            mod_tbl.add_row(str(i), mf.name, f"{mf.stat().st_size:,} B", mf.parent.name)
        console.print(Panel(mod_tbl, title="[bold cyan]📂 Özel İsimli PAK İçine Gömülecek Dosyalar[/bold cyan]", border_style="cyan", box=box.HEAVY))

        sel = Prompt.ask(
            f"[bold {b_color}]Dosya numarası (ör: 1,2), 'all' (tümü) veya '0' (İptal)[/bold {b_color}]",
            default="all"
        )
        if sel.strip() == "0":
            continue
        selected_mods = []
        if sel.strip().lower() == "all":
            selected_mods = mod_files
        else:
            for part in sel.split(","):
                if part.strip().isdigit():
                    idx = int(part.strip()) - 1
                    if 0 <= idx < len(mod_files):
                        selected_mods.append(mod_files[idx])
        if not selected_mods:
            continue

        if choice == "1":
            temp_dir = base / "LUA_TOOL" / "Temp_Custom_Full"
            if temp_dir.exists():
                shutil.rmtree(to_long_path(temp_dir))
            temp_dir.mkdir(parents=True, exist_ok=True)
            for mf in selected_mods:
                shutil.copy2(to_long_path(mf), to_long_path(temp_dir / mf.name))

            try:
                with console.status(f"[bold cyan]⚙️ {final_pak_name} 1:1 Orijinal Repack + Özel İsim İmzasıyla Oluşturuluyor...[/bold cyan]"):
                    pak_obj = TencentPakFile(target_pak)
                    cnt = repack_any_size(pak_obj, temp_dir, out_pak_custom, custom_pak_name=final_pak_name, prefer_inplace=False)
                    if cnt > 0:
                        shutil.copy2(to_long_path(out_pak_custom), to_long_path(out_pak_lua))
            except Exception as e:
                console.print(Panel(f"[bold red]❌ Özel İsimli Tam Repack Hatası: {e}[/bold red]", border_style="red", box=box.HEAVY))
                cnt = 0
            finally:
                if temp_dir.exists():
                    shutil.rmtree(to_long_path(temp_dir))

            if cnt > 0:
                new_crc = zlib.crc32(out_pak_custom.stem.encode('utf-32le')) & 0xFFFFFFFF
                console.print(Panel(
                    f"[bold green]✅ ÖZEL İSİMLİ TAM PAK BAŞARIYLA OLUŞTURULDU![/bold green]\\n\\n"
                    f"[bold cyan]❖ Özel PAK Adı     :[/bold cyan] [bold yellow]{final_pak_name}[/bold yellow]\\n"
                    f"[bold cyan]❖ Gömülen Dosya    :[/bold cyan] [bold green]{cnt} adet[/bold green]\\n"
                    f"[bold cyan]❖ Stem-Hash İmza   :[/bold cyan] [bold green]0x{new_crc:08X} (UTF-32LE CRC32 ^ ZUC Keystream[8])[/bold green]\\n"
                    f"[bold cyan]❖ Çıktı Konumu 1   :[/bold cyan] [white]{out_pak_custom.resolve()}[/white]\\n"
                    f"[bold cyan]❖ Çıktı Konumu 2   :[/bold cyan] [white]{out_pak_lua.resolve()}[/white]",
                    title="[bold black on green] ⚡ ÖZEL İSİMLİ TAM PAK HAZIR ⚡ [/]",
                    border_style="green", box=box.HEAVY
                ))
            else:
                console.print(Panel("[bold red]❌ Seçilen dosyalar şablon PAK içinde bulunamadı! Mod 2 (Mini PAK) deneyin.[/bold red]", border_style="red", box=box.HEAVY))
            Prompt.ask("\\n[bold white]Devam etmek için Enter'a basın...[/bold white]", default="")
            continue

        if choice == "2":
            try:
                pak_obj = TencentPakFile(target_pak, is_od=True)
                _, _, ordered_dirs, _, _ = _parse_raw_index_exact(pak_obj)
                pak_path_lookup = {}
                for dp_str, fpairs in ordered_dirs:
                    if PurePath(dp_str).name == 'zstddic':
                        continue
                    for fname, _, _ in fpairs:
                        full_p = str(PurePath(dp_str) / fname).replace('\\', '/')
                        pak_path_lookup.setdefault(fname.lower(), full_p)

                csv_lookup = {}
                csv_dir = base / "LUA_TOOL" / "LUA_CUSTOM" / "PUBG_CSV"
                if csv_dir.exists():
                    for cf in csv_dir.glob("*.csv"):
                        try:
                            with open(cf, "r", encoding="utf-8", errors="ignore") as f:
                                for line in f:
                                    for part in line.strip().split(","):
                                        part = part.strip()
                                        if part:
                                            csv_lookup.setdefault(Path(part).name.lower(), part)
                        except Exception:
                            _ = False

                resolved_files = []
                for mf in selected_mods:
                    fn_low = mf.name.lower()
                    if fn_low in pak_path_lookup:
                        resolved_files.append((mf, pak_path_lookup[fn_low]))
                    elif fn_low in csv_lookup:
                        resolved_files.append((mf, csv_lookup[fn_low]))
                    elif mf.suffix.lower() in ('.lua', '.luac'):
                        resolved_files.append((mf, f"ShadowTrackerExtra/Content/Script/client/{mf.name}"))
                    else:
                        resolved_files.append((mf, mf.name))

                with console.status(f"[bold cyan]⚙️ {final_pak_name} Özel İsimli Mini PAK Olarak İnşa Ediliyor...[/bold cyan]"):
                    ok, msg, built_cnt = build_custom_named_mini_pak(target_pak, resolved_files, out_pak_custom)
                    if ok:
                        shutil.copy2(to_long_path(out_pak_custom), to_long_path(out_pak_lua))

                if ok:
                    new_crc = zlib.crc32(out_pak_custom.stem.encode('utf-32le')) & 0xFFFFFFFF
                    console.print(Panel(
                        f"[bold green]✅ ÖZEL İSİMLİ MİNİ PAK BAŞARIYLA İNŞA EDİLDİ![/bold green]\\n\\n"
                        f"[bold cyan]❖ Özel PAK Adı     :[/bold cyan] [bold yellow]{final_pak_name}[/bold yellow]\\n"
                        f"[bold cyan]❖ İnşa Edilen Dosya:[/bold cyan] [bold green]{built_cnt} adet (+ zstddic sözlüğü korundu)[/bold green]\\n"
                        f"[bold cyan]❖ Stem-Hash İmza   :[/bold cyan] [bold green]0x{new_crc:08X} (UTF-32LE CRC32 ^ ZUC Keystream[8])[/bold green]\\n"
                        f"[bold cyan]❖ Boyut            :[/bold cyan] [bold white]{human_size(out_pak_custom.stat().st_size)}[/bold white]\\n"
                        f"[bold cyan]❖ Çıktı Konumu 1   :[/bold cyan] [white]{out_pak_custom.resolve()}[/white]\\n"
                        f"[bold cyan]❖ Çıktı Konumu 2   :[/bold cyan] [white]{out_pak_lua.resolve()}[/white]",
                        title="[bold black on green] 🚀 ÖZEL İSİMLİ MİNİ PAK HAZIR 🚀 [/]",
                        border_style="green", box=box.HEAVY
                    ))
                else:
                    console.print(Panel(f"[bold red]❌ Mini PAK İnşa Hatası: {msg}[/bold red]", border_style="red", box=box.HEAVY))
            except Exception as e:
                console.print(Panel(f"[bold red]❌ Mini PAK Hatası: {e}[/bold red]", border_style="red", box=box.HEAVY))

            Prompt.ask("\\n[bold white]Devam etmek için Enter'a basın...[/bold white]", default="")

def run_lua_tool():
    global SERVER_LUA_XOR_KEY_HEX

    console.clear()
    print_banner_and_header()
    print_user_profile()
    b_color = get_banner_color()
    
    console.print(Panel(f"[bold {b_color}]🔥 LUA DECOMPILER & RECOMPILER 🔥[/bold {b_color}]\n"
                        f"[dim]Extract, Edit, and Repack BGMI Lua Bytecode[/dim]", border_style=b_color))

    lua_base = Path(BASE_DIR_NAME) / "Lua-Tools"
    lua_org = lua_base / "Original-Lua"
    lua_dec = lua_base / "Unpack-Lua"
    lua_res = lua_base / "Repack-Lua-Result"
    
    re_lua_any_size = Path(BASE_DIR_NAME) / "Pak-Tools"
    lua_edit = lua_base / "Editted-Lua-File"
    lua_org_pak = Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR
    lua_mod_repack = Path(BASE_DIR_NAME) / "Pak-Tools" / REPACK_DIR

    lua_custom = lua_base / "LUA_CUSTOM" 
    lua_custom_edit = lua_custom / "EDIT" 
    lua_custom_pak  = lua_custom / "NEW_PAK"
    lua_custom_result = lua_custom / "RESULT"
    
    BGMI_CSV_folder = lua_custom / "BGMI_CSV"

    for d in [lua_org, lua_dec, lua_res, lua_edit, lua_org_pak, lua_mod_repack, lua_custom, lua_custom_edit, lua_custom_pak, lua_custom_result]:
        os.makedirs(to_long_path(d), exist_ok=True)

        unluac_path = lua_base / "unluac.jar"
    ljd_path    = lua_base / "ljd.jar"

    UNLUAC_URL = "https://github.com/sellacountvinay-creator/jaar-lovely/raw/refs/heads/main/unluac.jar"
    LJD_URL    = "https://github.com/marsinator358/luajit-decompiler-v2"

    def _download_jar(url, dest):
        try:
            console.print(f"[yellow][*] Downloading {dest.name}...[/yellow]")
            urllib.request.urlretrieve(url, to_long_path(dest))
            if dest.stat().st_size < 1000:
                dest.unlink(missing_ok=True)
                raise RuntimeError("Downloaded file too small — likely a redirect page")
        except Exception as e:
            console.print(f"[red]❌ Failed to download {dest.name}: {e}[/red]")

    def _detect_lua_version(path):
        try:
            with open(path, 'rb') as fh:
                magic = fh.read(5)
            if magic[:4] == b'\x1bLua':
                vb = magic[4]
                return vb, False
            with open(path, 'rb') as fh:
                magic2 = fh.read(3)
            if magic2 == b'\x1bLJ':
                return None, True
        except Exception:
            _ = False
        return None, False

    def _ensure_jar_for_file(luac_path):
        vb, is_luajit = _detect_lua_version(luac_path)
        if is_luajit:
            if not ljd_path.exists():
                _download_jar(LJD_URL, ljd_path)
            return ljd_path if ljd_path.exists() else None
        else:
            if not unluac_path.exists():
                _download_jar(UNLUAC_URL, unluac_path)
            return unluac_path if unluac_path.exists() else None

    if not unluac_path.exists():
        _download_jar(UNLUAC_URL, unluac_path)

    if subprocess.call("command -v luac5.3", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL) != 0:
        console.print(f"[yellow][*] Installing Lua 5.3 Compiler via pkg...[/yellow]")
        subprocess.call("pkg install lua53 -y", shell=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    lua_key_file = lua_base / "lua_xor_key.txt"
    LUA_XOR_KEY = b""
    if SERVER_LUA_XOR_KEY_HEX:
        try:
            LUA_XOR_KEY = bytes.fromhex(SERVER_LUA_XOR_KEY_HEX.strip())
        except ValueError:
            LUA_XOR_KEY = b""
    elif lua_key_file.exists():
        try:
            local_key_hex = lua_key_file.read_text(encoding="utf-8").strip()
            LUA_XOR_KEY = bytes.fromhex(local_key_hex)
        except (OSError, ValueError):
            LUA_XOR_KEY = b""

    BGMI_STD = dict(BGMI_STD_OP_MAP)
    STD_BGMI = dict(STD_BGMI_OP_MAP)
    STD_FMT = list(LUA53_STD_FMT)
    
    def process_lua_file(data, is_encrypt=False):
        return process_bgmi_lua_bytecode(data, is_encrypt=is_encrypt, xor_key=LUA_XOR_KEY)

    def _legacy_process_lua_file_unused(data, is_encrypt=False):
        class RW:
            def __init__(self): self.b = bytearray()
            def byte(self, v): self.b.append(v & 0xFF)
            def u32(self, v): self.b.extend(struct.pack('<I', v))
            def i32(self, v): self.b.extend(struct.pack('<i', v))
            def raw(self, d): self.b.extend(d)
        class R:
            def __init__(self, d): self.d = d; self.p = 0
            def byte(self): v = self.d[self.p]; self.p += 1; return v
            def u32(self): v = struct.unpack_from('<I', self.d, self.p)[0]; self.p += 4; return v
            def i32(self): v = struct.unpack_from('<i', self.d, self.p)[0]; self.p += 4; return v
            def raw(self, n): v = self.d[self.p:self.p+n]; self.p += n; return v
            
        r, w = R(data), RW()
        hdr = bytearray(data[:33])
        if is_encrypt:
            if hdr[12:16] == b'\x04\x08\x04\x08': hdr[12:16] = b'\x04\x04\x04\x08'
        else:
            hdr[13] = 8
        w.raw(bytes(hdr))
        r.p = 33
        w.byte(r.byte())

        def tg_str_read():
            sz = r.byte()
            if sz == 0xFF: sz = r.u32()
            if sz == 0: return None
            enc = r.raw(sz - 1)
            key_len = len(LUA_XOR_KEY)
            if not is_encrypt:
                if key_len == 0:
                    return enc.decode('utf-8', 'replace')
                xored = bytes(enc[i] ^ LUA_XOR_KEY[i % key_len] for i in range(len(enc)))
                try:
                    decoded = xored.decode('utf-8')
                    if all(c >= ' ' or c in '\t\n\r' for c in decoded):
                        return decoded
                except UnicodeDecodeError:
                    _ = False
                return enc.decode('utf-8', 'replace')
            return enc.decode('utf-8', 'replace')

        def tg_str_write(s):
            if s is None: w.byte(0); return
            e = s.encode('utf-8') if isinstance(s, str) else s
            key_len = len(LUA_XOR_KEY)
            if is_encrypt and key_len > 0: e = bytes(e[i] ^ LUA_XOR_KEY[i % key_len] for i in range(len(e)))
            sz = len(e) + 1
            if sz < 0xFF: w.byte(sz)
            else: w.byte(0xFF); w.u32(sz)
            w.raw(e)

        def convert(r, w):
            tg_str_write(tg_str_read()); w.i32(r.i32()); ldef = r.i32(); w.i32(ldef)
            w.byte(r.byte()); w.byte(r.byte()); w.byte(r.byte()); n = r.u32(); w.u32(n)
            for _ in range(n):
                raw = r.u32()
                op, A, B, C, Bx, Ax = raw & 0x3F, (raw>>6)&0xFF, (raw>>23)&0x1FF, (raw>>14)&0x1FF, (raw>>14)&0x3FFFF, (raw>>6)&0x3FFFFFF
                sBx = Bx - 131071
                sop = STD_BGMI.get(op, op) if is_encrypt else BGMI_STD.get(op, op)
                fmt = STD_FMT[op] if is_encrypt else (STD_FMT[sop] if sop < len(STD_FMT) else 0)
                if fmt == 0: res = (sop & 0x3F) | (A << 6) | (C << 14) | (B << 23)
                elif fmt == 1: res = (sop & 0x3F) | (A << 6) | (Bx << 14)
                elif fmt == 2: res = (sop & 0x3F) | (A << 6) | ((sBx + 131071) << 14)
                else: res = (sop & 0x3F) | (Ax << 6)
                w.u32(res)
            nk = r.u32(); w.u32(nk)
            for _ in range(nk):
                t = r.byte(); w.byte(t)
                if t == 1: w.byte(r.byte())
                elif t in (3, 19): w.raw(r.raw(8))
                elif t in (4, 20): tg_str_write(tg_str_read())
            nups = r.u32(); w.u32(nups)
            for _ in range(nups): w.byte(r.byte()); w.byte(r.byte())
            npt = r.u32(); w.u32(npt)
            for _ in range(npt): convert(r, w)
            nln = r.u32(); lines = []
            if is_encrypt:
                lines = [r.i32() for _ in range(nln)]; w.u32(nln); prev = ldef
                for ln in lines:
                    diff = ln - prev; prev = ln
                    if diff < 0: diff += 256
                    w.byte(diff & 0xFF)
                w.u32(0)
            else:
                cur = ldef
                for _ in range(nln):
                    d = r.byte(); cur += d if d <= 127 else d - 256; lines.append(cur)
                w.u32(len(lines))
                for ln in lines: w.i32(ln)
            if not is_encrypt: nab = r.u32(); [r.raw(8) for _ in range(nab)]
            nloc = r.u32(); w.u32(nloc)
            for _ in range(nloc): tg_str_write(tg_str_read()); w.i32(r.i32()); w.i32(r.i32())
            nupn = r.u32(); w.u32(nupn)
            for _ in range(nupn): tg_str_write(tg_str_read())
        convert(r, w)
        return bytes(w.b)

    while True:
        console.clear()
        print_banner_and_header()
        print_user_profile()
        menu_table = Table(show_header=True, header_style=f"bold black on {b_color}", box=box.DOUBLE_EDGE, title=f"[reverse]  📜 LUA MODDING TOOL ANY SIZE [/]", border_style=b_color, expand=True)
        if CURRENT_SESSION_COLOR == "rainbow":
            menu_table.add_column(rainbow_text("𝐎𝐏𝐓"), justify="center", width=4)
            menu_table.add_column(rainbow_text("𝐂𝐎𝐌𝐌𝐀𝐍𝐃"))
            menu_table.add_column(rainbow_text("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍"))
        else:
            menu_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
            menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
            menu_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")
        menu_table.add_row(menu_item("1", 0), menu_item("LUA DECOMPIL", 1), menu_item("Org -> Decript (.lua)", 5))
        menu_table.add_row(menu_item("2", 2), menu_item("LUA RECOMPIL", 3), menu_item("Edited -> Rueslt (.lua)", 7))
        menu_table.add_row(menu_item("3", 4), menu_item("REPACK LUA ANY SIZE ", 5), menu_item("EDIT_LUA -> MOD_REPACK (Pak)", 9))
        menu_table.add_row(menu_item("4", 6), menu_item("ADD COSTUM FILE IN PAK", 7), menu_item("Costum File -> MOD_REPACK (Pak)", 11))
        menu_table.add_row(menu_item("5", 8), menu_item("BUILD NEW PAK", 9), menu_item("Build fresh PAK from template + MODIFIED files", 13))
        menu_table.add_row(menu_item("6", 10), menu_item("LUA ENC / DEC", 11), menu_item("Encode & Decode Lua Source (Obfuscator)", 15))
        menu_table.add_row(menu_item("7", 12), menu_item("ORJINAL 1:1 REPACK", 13), menu_item("Oyun Motoru Birebir 1:1 Repack Sistemi", 17))
        menu_table.add_row(menu_item("8", 14), menu_item("OZEL ISIMLI PAK YAPICI", 15), menu_item("Paklara Özel İsim Ver (res_attc_...) & Stem-Hash İmzala", 19))
        if CURRENT_SESSION_COLOR == "rainbow":
            rainbow_row(menu_table, "0", "BACK", "Return to Main Menu")
        else:
            menu_table.add_row("0", f"[red]{to_fancy('BACK')}[/red]", to_fancy("Return to Main Menu"))
        
        console.print(Panel(menu_table, border_style=b_color, box=box.HEAVY))
        
        choice = Prompt.ask(f"[bold bright_blue]{to_fancy('SELECT OPTION')}[/bold bright_blue]")
        
        if choice not in ["1", "2", "3", "4", "5", "6", "7", "8", "0"]:
            continue

        if choice == "2" and not LUA_XOR_KEY:
            console.print(Panel(
                "[bold yellow]⚠️ Lua XOR key is not available.[/bold yellow]\n\n"
                f"Create this file and put the key as HEX on one line:\n[cyan]{lua_key_file}[/cyan]\n\n"
                "Options 3 and 4 remain available without the key.",
                title="[bold yellow] LOCAL LUA KEY REQUIRED [/bold yellow]",
                border_style="yellow", box=box.HEAVY
            ))
            Prompt.ask("\n[bold bright_blue]Press Enter to return to Lua Menu...[/bold bright_blue]", default="")
            continue
            
        _raw_mode = False
        if choice == "1" and not LUA_XOR_KEY:
            console.print(Panel(
                "[bold yellow]⚠️ Lua XOR key not found — BGMI decrypt layer will be skipped.[/bold yellow]\n\n"
                "[dim white]RAW MODE: feeds the original .luac directly to unluac.\n"
                "Strings stay encrypted but structure decompiles clean.\n"
                "Useful to confirm if the file is decompilable at all.[/dim white]",
                title="[bold cyan] RAW MODE — NO KEY [/bold cyan]",
                border_style="cyan", box=box.HEAVY
            ))
            _raw_mode = True

        if choice == "1":
            console.clear()
            print_banner_and_header()
            console.print(Panel(f"[bold bright_blue][*] Scanning Directory:[/bold bright_blue] [bold green]'{lua_org.name}'...[/bold green]", border_style=b_color, box=box.ROUNDED))
            files = [f for f in lua_org.iterdir() if f.is_file() and f.suffix in ['.lua', '.luac']]
            if not files: 
                console.print(Panel(f"[red]❌ No files found in {lua_org.resolve()}[/red]", border_style="red", box=box.HEAVY))
            else:
                file_list = "\n".join([f"  [bold green]{i}.[/bold green] [bold white]{f.name}[/bold white]" for i, f in enumerate(files, 1)])
                console.print(Panel(file_list, title="[bold cyan]📂 Available Files[/bold cyan]", border_style="cyan", box=box.DOUBLE_EDGE))
                sel = Prompt.ask(f"\n[bold bright_blue]👉 Select file number(s) (e.g. 1, 2), 'all', or '0' to Back[/bold bright_blue]", default="all")
                selected_files = []
                if sel.strip() == '0': continue 
                elif sel.lower() == 'all': selected_files = files
                else:
                    for x in sel.split(','):
                        if x.strip().isdigit():
                            idx = int(x.strip()) - 1
                            if 0 <= idx < len(files):
                                selected_files.append(files[idx])
                if not selected_files:
                    console.print(Panel("[red]❌ Invalid selection![/red]", border_style="red", box=box.HEAVY))
                else:
                    console.print("")
                    for f in selected_files:
                        try:
                            progress = Progress(
                                SpinnerColumn("bouncingBar", style="bold cyan"),
                                TextColumn("[bold bright_blue]{task.description}"),
                                TextColumn("{task.fields[my_bar]}"),
                                TextColumn("[bold white]{task.percentage:>3.0f}%")
                            )
                            progress_panel = Panel(progress, title="[blink bold white on blue] ⚙ PROCESSING ENGINE [/]", border_style="bright_blue", box=box.HEAVY)
                            with Live(progress_panel, console=console, refresh_per_second=20):
                                short_name = f.name if len(f.name) < 20 else f.name[:17] + "..."
                                initial_bar = "[bold bright_blue]\\[[/bold bright_blue][bold blue]" + "-"*25 + "[/bold blue][bold bright_blue]][/bold bright_blue]"
                                task = progress.add_task(f"Decrypting: {short_name}", total=100, my_bar=initial_bar)
                                for i in range(1, 101):
                                    time.sleep(0.015) 
                                    filled = int((i / 100) * 25)
                                    current_bar = "[bold bright_blue]\\[[/bold bright_blue][bold cyan]" + "█" * filled + "[/bold cyan][bold blue]" + "-" * (25 - filled) + "[/bold blue][bold bright_blue]][/bold bright_blue]"
                                    progress.update(task, advance=1, my_bar=current_bar)
                            
                            with open(f, 'rb') as fp: data = fp.read()
                            std_path = lua_dec / f"{f.stem}.std.luac"
                            out_path = lua_dec / f"{f.stem}.lua"
                            if _raw_mode:
                                with open(std_path, 'wb') as fp: fp.write(data)
                            else:
                                std_data = process_lua_file(data, is_encrypt=False)
                                with open(std_path, 'wb') as fp: fp.write(std_data)
                            _jar = _ensure_jar_for_file(std_path)
                            _decompile_ok = False
                            _err_detail   = ""
                            if _jar is None:
                                _err_detail = "Could not download a compatible decompiler JAR. Check internet connection."
                            else:
                                with tempfile.TemporaryDirectory(prefix='unluac_') as _tdir:
                                    _safe_jar  = os.path.join(_tdir, _jar.name)
                                    _safe_luac = os.path.join(_tdir, 'target.luac')
                                    shutil.copy2(str(_jar),      _safe_jar)
                                    shutil.copy2(str(std_path),  _safe_luac)
                                    _stderr_buf = tempfile.NamedTemporaryFile(mode='w', suffix='.err', delete=False)
                                    with open(out_path, 'w', encoding='utf-8', errors='replace') as out_f:
                                        subprocess.run(
                                            ['java', '-jar', _safe_jar, _safe_luac],
                                            stdout=out_f, stderr=_stderr_buf
                                        )
                                    _stderr_buf.close()
                                    if out_path.exists() and out_path.stat().st_size > 10:
                                        _decompile_ok = True
                                    else:
                                        try:
                                            with open(_stderr_buf.name, 'r') as _ef:
                                                _err_detail = _ef.read(300).strip() or "Empty output — version mismatch or obfuscated bytecode."
                                        except Exception:
                                            _err_detail = "Empty output — version mismatch or obfuscated bytecode."
                                    try: os.unlink(_stderr_buf.name)
                                    except Exception: _ = False

                            if std_path.exists(): std_path.unlink()

                            if _decompile_ok:
                                success_msg = (
                                    f"[bold bright_blue]❖ Target File :[/bold bright_blue] [bold white]{f.name}[/bold white]\n"
                                    f"[bold bright_blue]❖ Operation   :[/bold bright_blue] [bold green]Decompiled Successfully[/bold green]\n"
                                    f"[bold bright_blue]❖ Output Path :[/bold bright_blue] [dim yellow]Lua_Decript/{out_path.name}[/dim yellow]"
                                )
                                console.print(Panel(success_msg, title="[bold white on green] ⚡ DECRYPTION SUCCESS ⚡ [/]", border_style=get_banner_color(), box=box.HEAVY))
                            else:
                                fail_msg = (
                                    f"[bold bright_blue]❖ Target File :[/bold bright_blue] [bold white]{f.name}[/bold white]\n"
                                    f"[bold bright_blue]❖ Operation   :[/bold bright_blue] [bold red]Decompile Failed — 0 bytes written[/bold red]\n"
                                    f"[bold bright_blue]❖ Reason      :[/bold bright_blue] [dim yellow]{_err_detail}[/dim yellow]"
                                )
                                console.print(Panel(fail_msg, title="[bold white on red] ⚠ DECOMPILE FAILED ⚠ [/]", border_style="red", box=box.HEAVY))
                                if out_path.exists(): out_path.unlink()
                            console.print("") 
                        except Exception as e: 
                            console.print(Panel(f"[bold red]❌ Error Processing {f.name}: {e}[/bold red]", border_style="red", box=box.HEAVY))
            Prompt.ask("\n[bold bright_blue]Press Enter to return to Lua Menu...[/bold bright_blue]", default="")

        elif choice == "2":
            console.clear()
            print_banner_and_header()
            console.print(Panel(f"[bold bright_blue][*] Scanning Directory:[/bold bright_blue] [bold green]'{lua_edit.name}'...[/bold green]", border_style=b_color, box=box.ROUNDED))
            files = [f for f in lua_edit.iterdir() if f.is_file() and f.suffix in ['.lua', '.luac']]
            if not files: 
                console.print(Panel(f"[red]❌ No files found in {lua_edit.resolve()}[/red]", border_style="red", box=box.HEAVY))
            else:
                file_list = "\n".join([f"  [bold green]{i}.[/bold green] [bold white]{f.name}[/bold white]" for i, f in enumerate(files, 1)])
                console.print(Panel(file_list, title="[bold cyan]📂 Available Files[/bold cyan]", border_style="cyan", box=box.DOUBLE_EDGE))
                sel = Prompt.ask(f"\n[bold bright_blue]👉 Select file number(s) (e.g. 1, 2), 'all', or '0' to Back[/bold bright_blue]", default="all")
                selected_files = []
                if sel.strip() == '0': continue 
                elif sel.lower() == 'all': selected_files = files
                else:
                    for x in sel.split(','):
                        if x.strip().isdigit():
                            idx = int(x.strip()) - 1
                            if 0 <= idx < len(files):
                                selected_files.append(files[idx])
                if not selected_files:
                    console.print(Panel("[red]❌ Invalid selection![/red]", border_style="red", box=box.HEAVY))
                else:
                    console.print("")
                    for f in selected_files:
                        try:
                            progress = Progress(
                                SpinnerColumn("bouncingBar", style="bold cyan"),
                                TextColumn("[bold bright_blue]{task.description}"),
                                TextColumn("{task.fields[my_bar]}"),
                                TextColumn("[bold white]{task.percentage:>3.0f}%")
                            )
                            progress_panel = Panel(progress, title="[blink bold white on blue] ⚙ PROCESSING ENGINE [/]", border_style="bright_blue", box=box.HEAVY)
                            with Live(progress_panel, console=console, refresh_per_second=20):
                                short_name = f.name if len(f.name) < 20 else f.name[:17] + "..."
                                initial_bar = "[bold bright_blue]\\[[/bold bright_blue][bold blue]" + "-"*25 + "[/bold blue][bold bright_blue]][/bold bright_blue]"
                                task = progress.add_task(f"Compiling : {short_name}", total=100, my_bar=initial_bar)
                                for i in range(1, 101):
                                    time.sleep(0.015) 
                                    filled = int((i / 100) * 25)
                                    current_bar = "[bold bright_blue]\\[[/bold bright_blue][bold cyan]" + "█" * filled + "[/bold cyan][bold blue]" + "-" * (25 - filled) + "[/bold blue][bold bright_blue]][/bold bright_blue]"
                                    progress.update(task, advance=1, my_bar=current_bar)
                            
                            raw_in = f.read_bytes()
                            bgmi_data, comp_ok, comp_msg = _auto_compile_lua_source_bytes(raw_in, f.name)
                            if not comp_ok:
                                raise RuntimeError(comp_msg)
                            final_out = lua_res / f"{f.stem}.lua"
                            with open(final_out, 'wb') as fp: fp.write(bgmi_data)
                            
                            success_msg = (
                                f"[bold bright_blue]❖ Target File :[/bold bright_blue] [bold white]{f.name}[/bold white]\n"
                                f"[bold bright_blue]❖ Operation   :[/bold bright_blue] [bold green]Encrypted Successfully[/bold green]\n"
                                f"[bold bright_blue]❖ Output Path :[/bold bright_blue] [dim yellow]Lua_Rueslt/{final_out.name}[/dim yellow]"
                            )
                            console.print(Panel(success_msg, title="[bold white on green] ⚡ ENCRYPTION SUCCESS ⚡ [/]", border_style=get_banner_color(), box=box.HEAVY))
                            console.print("") 
                            _ = False
                        except Exception as e: 
                            console.print(Panel(f"[bold red]❌ Error Processing {f.name}: {e}[/bold red]", border_style="red", box=box.HEAVY))
            Prompt.ask("\n[bold bright_blue]Press Enter to return to Lua Menu...[/bold bright_blue]", default="")

        elif choice == "3":
            console.clear()
            print_banner_and_header()
            console.print(Panel(f"[bold bright_blue][*] Scanning Original PAK in:[/bold bright_blue] [bold green]'{lua_org_pak.name}'...[/bold green]", border_style=b_color, box=box.ROUNDED))
            
            pak_files = [f for f in lua_org_pak.iterdir() if f.is_file() and f.suffix.lower() in ['.pak', '.obb']]
            if not pak_files:
                console.print(Panel(f"[red]❌ No Original PAK found in {lua_org_pak.resolve()}[/red]\n[white]Bhai ORGNAL_PAK folder me apna original pak rakho pehle![/white]", border_style="red", box=box.HEAVY))
                Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                continue
                
            target_pak = pak_files[0]
            if len(pak_files) > 1:
                console.print(f"[yellow]⚠️ Multiple PAKs found. Auto-selecting first one: {target_pak.name}[/yellow]")

            out_pak = lua_mod_repack / target_pak.name
            
            mod_luas = [f for f in lua_edit.iterdir() if f.is_file()]
            if not mod_luas:
                console.print(Panel(f"[red]❌ No edited Lua files found in {lua_edit.resolve()}[/red]\n[white]Pehle EDIT_LUA me modify ki hui files daalo![/white]", border_style="red", box=box.HEAVY))
                Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                continue

            file_list_str = ""
            for i, f in enumerate(mod_luas, 1):
                size_bytes = f.stat().st_size
                file_list_str += f"  [bold green]{i}.[/bold green] [bold white]{f.name}[/bold white] [dim yellow]({size_bytes} Bytes)[/dim yellow]\n"
            
            console.print(Panel(file_list_str.strip(), title="[bold cyan]📂 Available Lua Files (EDIT_LUA)[/bold cyan]", border_style="cyan", box=box.DOUBLE_EDGE))
            
            sel = Prompt.ask(f"\n[bold bright_blue]👉 Select file number(s) to Repack (e.g. 1, 2), 'all', or '0' to Back[/bold bright_blue]", default="all")
            
            if sel.strip() == '0':
                continue
                
            selected_luas = []
            if sel.lower() == 'all':
                selected_luas = mod_luas
            else:
                for x in sel.split(','):
                    if x.strip().isdigit():
                        idx = int(x.strip()) - 1
                        if 0 <= idx < len(mod_luas):
                            selected_luas.append(mod_luas[idx])
            
            if not selected_luas:
                console.print(Panel("[red]❌ Invalid selection![/red]", border_style="red", box=box.HEAVY))
                Prompt.ask("\n[bold bright_blue]Press Enter to continue...[/bold bright_blue]", default="")
                continue

            temp_repack_dir = lua_base / "Temp_Lua_Inject"
            if temp_repack_dir.exists():
                shutil.rmtree(to_long_path(temp_repack_dir))
            temp_repack_dir.mkdir(exist_ok=True)
            
            for f in selected_luas:
                shutil.copy2(to_long_path(f), to_long_path(temp_repack_dir / f.name))

            with console.status(f"[bold cyan]Injecting {len(selected_luas)} Lua file(s) into {target_pak.name} (ANY SIZE)...[/bold cyan]"):
                pak_editor = TencentPakFile(target_pak)
                try:
                    success_count = repack_any_size(pak_editor, temp_repack_dir, out_pak)
                    success = success_count > 0
                except Exception as e:
                    console.print(f"[bold red]❌ Repack Error: {e}[/bold red]")
                    success = False
                
                shutil.rmtree(to_long_path(temp_repack_dir))
                    
            if success:
                success_msg = (
                    f"[bold bright_blue]❖ Target PAK  :[/bold bright_blue] [bold white]{target_pak.name}[/bold white]\n"
                    f"[bold bright_blue]❖ Action      :[/bold bright_blue] [bold green]{len(selected_luas)} LUA Files Repacked Successfully (Full Rebuild)[/bold green]\n"
                    f"[bold bright_blue]❖ Output Path :[/bold bright_blue] [dim yellow]RE_LUA ANY SIZE/MOD_REPACK/{out_pak.name}[/dim yellow]"
                )
                console.print(Panel(success_msg, title="[bold white on green] ⚡ ANY-SIZE REPACK SUCCESS ⚡ [/]", border_style=get_banner_color(), box=box.HEAVY))
            else:
                console.print(Panel(f"[red]❌ Repack Failed. Either files didn't match the index or pak structure is invalid![/red]", border_style="red", box=box.HEAVY))
                if out_pak.exists(): out_pak.unlink()
            
            Prompt.ask("\n[bold bright_blue]Press Enter to return to Lua Menu...[/bold bright_blue]", default="")

        elif choice == "4":
            from rich.progress import TransferSpeedColumn
            
            console.clear()
            print_banner_and_header()
            print_user_profile()
            
            BGMI_CSV_folder = lua_custom / "PUBG_CSV"
            
            if not BGMI_CSV_folder.exists():
                console.print(Panel(
                    f"[bold yellow]⚠️ PUBG_CSV folder not found in LUA_CUSTOM![/]\n"
                    f"[dim]Downloading CSV files from GitHub...[/]",
                    title="[bold black on bright_yellow] 📥 DOWNLOADING 📥 [/]",
                    border_style="bright_yellow",
                    box=box.HEAVY
                ))
                
                csv_urls = {
                    "PUBG.csv": "https://raw.githubusercontent.com/sellacountvinay-creator/BGMI_CSV/main/PUBG.csv",
                    "BGMI.csv": "https://raw.githubusercontent.com/sellacountvinay-creator/BGMI_CSV/main/BGMI.csv"
                }
                
                try:
                    BGMI_CSV_folder.mkdir(parents=True, exist_ok=True)
                    
                    for filename, url in csv_urls.items():
                        with Progress(
                            TextColumn("[bold cyan]⬇️ {task.description}"),
                            BarColumn(bar_width=50, complete_style=f"bold {get_banner_color()}", finished_style="bold green"),
                            TextColumn("[bold white]{task.percentage:>3.0f}%"),
                            TextColumn("[dim]({task.fields[file_size]})"),
                            TransferSpeedColumn(),
                            TimeElapsedColumn(),
                            console=console
                        ) as progress:
                            task = progress.add_task(
                                f"Downloading {filename} from GitHub...",
                                total=100,
                                file_size=""
                            )
                            
                            response = requests.get(url, stream=True, timeout=30)
                            if response.status_code == 200:
                                total_size = int(response.headers.get('content-length', 0))
                                file_path = BGMI_CSV_folder / filename
                                downloaded = 0
                                
                                with open(file_path, 'wb') as f:
                                    for chunk in response.iter_content(chunk_size=8192):
                                        if chunk:
                                            f.write(chunk)
                                            downloaded += len(chunk)
                                            if total_size > 0:
                                                percent = int((downloaded / total_size) * 100)
                                                file_size_mb = downloaded / (1024 * 1024)
                                                progress.update(
                                                    task, 
                                                    completed=percent,
                                                    file_size=f"{file_size_mb:.2f} MB"
                                                )
                                
                                console.print(f"[bold green]✔ Downloaded:[/] [cyan]{filename}[/]")
                            else:
                                console.print(f"[bold red]❌ Failed:[/] {filename} (Status: {response.status_code})")
                    
                    csv_files = [f for f in BGMI_CSV_folder.iterdir() if f.suffix.lower() == '.csv']
                    if not csv_files:
                        console.print(Panel(
                            f"[red]❌ Download completed but no CSV files found![/]\n",
                            border_style="red",
                            box=box.HEAVY
                        ))
                        Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                        continue
                            
                except Exception as e:
                    console.print(Panel(
                        f"[red]❌ Download Error: {e}[/]",
                        border_style="red",
                        box=box.HEAVY
                    ))
                    Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                    continue
                
                console.print("\n[bold bright_blue]Press Enter to continue...[/bold bright_blue]")
                input()
                console.clear()
                print_banner_and_header()
                print_user_profile()
            
            csv_files = [f for f in BGMI_CSV_folder.iterdir() if f.suffix.lower() == '.csv']
            
            if not csv_files:
                console.print(Panel(
                    f"[red]❌ No CSV files found in BGMI_CSV folder![/]\n\n"
                    f"[yellow]📂 Expected files: BGMI.csv, PUBG.csv[/]",
                    title="[bold red] ⚠️ CSV MISSING ⚠️ [/]",
                    border_style="red",
                    box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                continue
            
            csv_table = Table(box=box.SQUARE, expand=True, border_style=get_banner_color())
            csv_table.add_column("NO.", style="bold cyan", justify="center", width=4)
            csv_table.add_column("FILE NAME", style="bold white")
            csv_table.add_column("SIZE", style="bold yellow", justify="right")
            
            display_names = {
                "PUBG.csv": "PUBG 4.5",
                "BGMI.csv": "BGMI 4.5"
            }
            
            for i, f in enumerate(csv_files, 1):
                size = f.stat().st_size
                size_str = f"{size:,} bytes" if size < 1024*1024 else f"{size/(1024*1024):.2f} MB"
                display_name = display_names.get(f.name, f.name)
                csv_table.add_row(str(i), display_name, size_str)
            
            csv_table.add_row("0", "[bold red] BACK[/bold red]", "[dim]-[/dim]")
            
            console.print(Panel(csv_table, border_style=get_banner_color(), box=box.HEAVY))
            
            choices = [str(i) for i in range(1, len(csv_files)+1)] + ["0"]
            csv_choice = Prompt.ask(f"\n[bold bright_blue]👉 Select OPTION [0-{len(csv_files)}][/bold bright_blue]", 
                                    choices=choices)
            
            if csv_choice == "0":
                continue
            
            selected_csv = csv_files[int(csv_choice) - 1]
            selected_csv_name = selected_csv.name
            
            is_bgmi = selected_csv_name == "BGMI.csv"
            is_pubg = selected_csv_name == "PUBG.csv"
            
            if not is_bgmi and not is_pubg:
                console.print(Panel(
                    f"[red]❌ Unsupported CSV file: {selected_csv_name}[/]\n"
                    f"[yellow]Only BGMI.csv and PUBG.csv are supported.[/]",
                    border_style="red",
                    box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to continue...[/]", default="")
                continue
            
            spinner_frames = ["⠋", "⠙", "⠹", "⠸", "⠼", "⠴", "⠦", "⠧", "⠇", "⠏"]
            stop_animation = False
            
            def run_animation():
                idx = 0
                with Live(console=console, refresh_per_second=15, transient=True) as live:
                    while not stop_animation:
                        frame = spinner_frames[idx % len(spinner_frames)]
                        live.update(Text(f"👉 Loading {selected_csv_name} {frame}", style="bold bright_blue"))
                        idx += 1
                        time.sleep(0.1)
            
            anim_thread = threading.Thread(target=run_animation)
            anim_thread.daemon = True
            anim_thread.start()
            
            file_path_map = {}
            total_entries = 0
            
            with open(selected_csv, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    parts = line.split(',')
                    for part in parts:
                        part = part.strip()
                        if not part:
                            continue
                        filename = Path(part).name
                        file_path_map[filename] = part
                        total_entries += 1
            
            stop_animation = True
            time.sleep(0.2)
            
            if not file_path_map:
                console.print(Panel(
                    f"[red]❌ CSV file is empty or invalid![/]\n",
                    border_style="red",
                    box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                continue
            
            pak_files = [f for f in lua_custom_pak.iterdir() if f.suffix.lower() in ['.pak', '.obb']]
            if not pak_files:
                console.print(Panel(
                    f"[red]❌ No PAK file found in LUA_CUSTOM/NEW_PAK![/]\n",
                    border_style="red",
                    box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                continue
            
            target_pak = pak_files[0]
            out_pak = lua_custom_result / target_pak.name
            
            root_files = [f for f in lua_custom_edit.iterdir() if f.is_file()]
            ingame_csv_folder = lua_custom_edit / "InGame" / "EvoBase" / "CSV"
            ingame_files = []
            if ingame_csv_folder.exists():
                for root, dirs, files in os.walk(ingame_csv_folder):
                    for file in files:
                        ingame_files.append(Path(root) / file)
            
            ingame_found = []
            for mod_file in ingame_files:
                filename = mod_file.name
                if is_bgmi:
                    target_path = f"Content/MultiRegion/Content/IN/CSV/InGame/EvoBase/CSV/{filename}"
                elif is_pubg:
                    target_path = f"Content/CSV/InGame/EvoBase/CSV/{filename}"
                else:
                    continue
                ingame_found.append((mod_file, filename, target_path))
            
            root_found = []
            for mod_file in root_files:
                target_filename = mod_file.name
                matching_files = [f for f in file_path_map.keys() if f.lower() == target_filename.lower()]
                if not matching_files:
                    matching_files = [f for f in file_path_map.keys() if target_filename.lower() in f.lower()]
                if matching_files:
                    target_path = file_path_map[matching_files[0]]
                    root_found.append((mod_file, matching_files[0], target_path))
            
            found_files = ingame_found + root_found
            
            if not found_files:
                console.print(Panel(
                    f"[red]❌ No matching files found to inject![/]\n",
                    border_style="red",
                    box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                continue
            
            match_lines = []
            
            game_display = "BGMI" if is_bgmi else "PUBG"
            match_lines.append(f"[bold bright_yellow]📌 Selected: {game_display} ({selected_csv_name})[/bold bright_yellow]")
            match_lines.append("")
            
            if ingame_found:
                match_lines.append("[bold cyan]📁 InGame/EvoBase/CSV Files (Direct Repack)[/bold cyan]")
                for mod_file, filename, target_path in ingame_found:
                    match_lines.append(f"  [bold green]✔[/] [bold white]{filename}[/] [dim]→[/] [dim yellow]{target_path}[/dim yellow]")
                match_lines.append("")
            
            if root_found:
                match_lines.append("[bold cyan]📁 Root EDIT Files (CSV Match)[/bold cyan]")
                for mod_file, filename, target_path in root_found:
                    match_lines.append(f"  [bold green]✔[/] [bold white]{filename}[/] [dim]→[/] [dim yellow]{target_path}[/dim yellow]")
                match_lines.append("")
            
            match_lines.append(f"[bold {get_banner_color()}]📊 Total: {len(found_files)} files will be injected[/bold {get_banner_color()}]")
            
            resolver_panel = Panel(
                "\n".join(match_lines),
                title= f"[bold white on {get_banner_color()}] ⚡ INTERNAL UNREAL ENGINE ADDRESS RESOLVER ⚡ [/bold white on {get_banner_color()}]",
                border_style=get_banner_color(),
                box=box.HEAVY
            )
            console.print(resolver_panel)
            
            confirm = Prompt.ask(f"\n[bold {get_banner_color()}]Proceed with Universal CSV Repack?[/bold {get_banner_color()}] [bold white](y/n)[/bold white]", default="y")
            if confirm.lower() != 'y':
                continue
            
            temp_inject_dir = lua_base / "Temp_Bulk_Inject"
            if temp_inject_dir.exists():
                shutil.rmtree(to_long_path(temp_inject_dir))
            temp_inject_dir.mkdir(exist_ok=True)
            
            injected_count = 0
            for mod_file, filename, target_path in found_files:
                try:
                    target_parts = Path(target_path).parts
                    temp_target_path = temp_inject_dir / Path(*target_parts)
                    os.makedirs(to_long_path(temp_target_path.parent), exist_ok=True)
                    shutil.copy2(to_long_path(mod_file), to_long_path(temp_target_path))
                    injected_count += 1
                except Exception as e:
                    _ = False
            
            if injected_count > 0:
                try:
                    with console.status(f"[bold cyan]📦 Repacking {injected_count} file(s) into {target_pak.name}...[/bold cyan]"):
                        pak_injection(target_pak, temp_inject_dir, out_pak, target_path_prefix="", show_ui=True)
                        success = True
                except Exception as e:
                    console.print(f"[bold red]❌ Injection Error: {e}[/bold red]")
                    success = False
            else:
                success = False
            
            shutil.rmtree(to_long_path(temp_inject_dir))
            
            if success and injected_count > 0:
                summary_content = (
                    f"[bold bright_blue]▶ TARGET PAK[/bold bright_blue]        [bold white]{target_pak.name}[/bold white]\n"
                    f"[bold bright_blue]▶ CSV SOURCE[/bold bright_blue]        [bold white]{selected_csv_name}[/bold white]\n"
                    f"[bold bright_blue]▶ PATH MODE[/bold bright_blue]         [bold green]AUTO CSV PATH ({injected_count}/{injected_count} Matched)[/bold green]\n"
                    f"[bold bright_blue]▶ FILES TO ADD[/bold bright_blue]      [bold yellow]{injected_count}[/bold yellow]\n"
                    f"[bold bright_blue]▶ CLEAN PAK MODE[/bold bright_blue]    [bold green]ACTIVE (Old Assets Stripped)[/bold green]"
                )
                
                summary_panel = Panel(
                    summary_content,
                    title= f"[bold black on {get_banner_color()}] 📄 CSV SMART INJECTOR SUMMARY [/bold black on {get_banner_color()}]",
                    border_style=get_banner_color(),
                    box=box.HEAVY
                )
                console.print(summary_panel)
            else:
                console.print(Panel(
                    f"[bold red]❌ BULK INJECTION FAILED![/bold red]",
                    title="[bold red] ⚠️ INJECTION FAILED ⚠️ [/bold red]",
                    border_style="red",
                    box=box.HEAVY
                ))
            
            console.print("\n[bold bright_blue]Press Enter to continue...[/bold bright_blue]")
            input()
            continue

        elif choice == "5":
            from rich.progress import TransferSpeedColumn

            console.clear()
            print_banner_and_header()
            print_user_profile()

            BGMI_CSV_folder = lua_custom / "PUBG_CSV"
            if not BGMI_CSV_folder.exists():
                console.print(Panel(
                    f"[bold yellow]⚠️ PUBG_CSV folder not found!\n[dim]Downloading CSV files from GitHub...[/dim]",
                    title="[bold black on bright_yellow] 📥 DOWNLOADING 📥 [/]",
                    border_style="bright_yellow", box=box.HEAVY
                ))
                csv_urls = {
                    "PUBG.csv": "https://raw.githubusercontent.com/sellacountvinay-creator/BGMI_CSV/main/PUBG.csv",
                    "BGMI.csv": "https://raw.githubusercontent.com/sellacountvinay-creator/BGMI_CSV/main/BGMI.csv"
                }
                try:
                    BGMI_CSV_folder.mkdir(parents=True, exist_ok=True)
                    for filename, url in csv_urls.items():
                        with Progress(
                            TextColumn("[bold cyan]⬇️ {task.description}"),
                            BarColumn(bar_width=50, complete_style=f"bold {get_banner_color()}", finished_style="bold green"),
                            TextColumn("[bold white]{task.percentage:>3.0f}%"),
                            TextColumn("[dim]({task.fields[file_size]})"),
                            TransferSpeedColumn(), TimeElapsedColumn(), console=console
                        ) as progress:
                            task = progress.add_task(f"Downloading {filename}...", total=100, file_size="")
                            response = requests.get(url, stream=True, timeout=30)
                            if response.status_code == 200:
                                total_size = int(response.headers.get('content-length', 0))
                                file_path  = BGMI_CSV_folder / filename
                                downloaded = 0
                                with open(file_path, 'wb') as f:
                                    for chunk in response.iter_content(chunk_size=8192):
                                        if chunk:
                                            f.write(chunk)
                                            downloaded += len(chunk)
                                            if total_size > 0:
                                                percent = int((downloaded / total_size) * 100)
                                                progress.update(task, completed=percent, file_size=f"{downloaded/(1024*1024):.2f} MB")
                                console.print(f"[bold green]✔ Downloaded:[/] [cyan]{filename}[/]")
                            else:
                                console.print(f"[bold red]❌ Failed:[/] {filename} (Status: {response.status_code})")
                    csv_files = [f for f in BGMI_CSV_folder.iterdir() if f.suffix.lower() == '.csv']
                    if not csv_files:
                        console.print(Panel("[red]❌ Download completed but no CSV files found![/]", border_style="red", box=box.HEAVY))
                        Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                        continue
                except Exception as e:
                    console.print(Panel(f"[red]❌ Download Error: {e}[/]", border_style="red", box=box.HEAVY))
                    Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                    continue
                console.print("\n[bold bright_blue]Press Enter to continue...[/bold bright_blue]")
                input()
                console.clear()
                print_banner_and_header()
                print_user_profile()

            csv_files = [f for f in BGMI_CSV_folder.iterdir() if f.suffix.lower() == '.csv']
            if not csv_files:
                console.print(Panel(
                    "[red]❌ No CSV files found!\n[yellow]Expected: BGMI.csv, PUBG.csv[/yellow]",
                    title="[bold red] ⚠️ CSV MISSING ⚠️ [/]", border_style="red", box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                continue

            csv_table = Table(box=box.SQUARE, expand=True, border_style=get_banner_color())
            csv_table.add_column("NO.", style="bold cyan", justify="center", width=4)
            csv_table.add_column("FILE NAME", style="bold white")
            csv_table.add_column("SIZE", style="bold yellow", justify="right")
            display_names = {"PUBG.csv": "PUBG 4.5", "BGMI.csv": "BGMI 4.5"}
            for i, f in enumerate(csv_files, 1):
                size = f.stat().st_size
                size_str = f"{size:,} bytes" if size < 1024*1024 else f"{size/(1024*1024):.2f} MB"
                csv_table.add_row(str(i), display_names.get(f.name, f.name), size_str)
            csv_table.add_row("0", "[bold red] BACK[/bold red]", "[dim]-[/dim]")
            console.print(Panel(csv_table, border_style=get_banner_color(), box=box.HEAVY))
            choices = [str(i) for i in range(1, len(csv_files)+1)] + ["0"]
            csv_choice = Prompt.ask(f"\n[bold bright_blue]👉 Select OPTION [0-{len(csv_files)}][/bold bright_blue]", choices=choices)
            if csv_choice == "0":
                continue

            selected_csv      = csv_files[int(csv_choice) - 1]
            selected_csv_name = selected_csv.name
            is_bgmi = selected_csv_name == "BGMI.csv"
            is_pubg = selected_csv_name == "PUBG.csv"

            if not is_bgmi and not is_pubg:
                console.print(Panel(
                    f"[red]❌ Unsupported CSV: {selected_csv_name}\n[yellow]Only BGMI.csv and PUBG.csv are supported.[/yellow]",
                    border_style="red", box=box.HEAVY
                ))
                Prompt.ask("\n[bold cyan]Press Enter to continue...[/]", default="")
                continue

            file_path_map  = {}
            total_entries  = 0
            stop_animation = False

            def _csv_loading_anim():
                frames = ["⠋","⠙","⠹","⠸","⠼","⠴","⠦","⠧","⠇","⠏"]
                i = 0
                while not stop_animation:
                    console.print(f"\r[bold cyan]{frames[i % len(frames)]} Loading CSV...[/bold cyan]", end="")
                    time.sleep(0.08); i += 1

            anim_thread = threading.Thread(target=_csv_loading_anim, daemon=True)
            anim_thread.start()
            with open(selected_csv, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line: continue
                    for part in line.split(','):
                        part = part.strip()
                        if part:
                            file_path_map[Path(part).name] = part
                            total_entries += 1
            stop_animation = True
            time.sleep(0.2)

            if not file_path_map:
                console.print(Panel("[red]❌ CSV file is empty or invalid![/]", border_style="red", box=box.HEAVY))
                Prompt.ask("\n[bold cyan]Press Enter to return...[/]", default="")
                continue

            pak_dir_5 = lua_base / "PAK"
            pak_dir_5.mkdir(parents=True, exist_ok=True)
            pak_files_5 = [f for f in pak_dir_5.iterdir() if f.suffix.lower() in ['.pak', '.obb']]
            if not pak_files_5:
                console.print(Panel(
                    f"[red]❌ No PAK file found in {pak_dir_5.resolve()}[/red]\n"
                    "[white]Place a template .pak / .obb in the PAK folder first.[/white]",
                    border_style="red", box=box.HEAVY
                ))
                Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                continue

            if len(pak_files_5) == 1:
                template_pak_path = pak_files_5[0]
                console.print(Panel(f"[bold green]✅ Template PAK:[/] [bold white]{template_pak_path.name}[/]", border_style=b_color, box=box.ROUNDED))
            else:
                file_list_str = "\n".join([f"  [bold green]{i}.[/bold green] [bold white]{f.name}[/bold white]" for i, f in enumerate(pak_files_5, 1)])
                console.print(Panel(file_list_str, title="[bold cyan]📂 Select Template PAK[/bold cyan]", border_style="cyan", box=box.DOUBLE_EDGE))
                sel = Prompt.ask("[bold bright_blue]👉 Select file number[/bold bright_blue]")
                if not sel.strip().isdigit() or not (1 <= int(sel.strip()) <= len(pak_files_5)):
                    console.print(Panel("[red]❌ Invalid selection![/red]", border_style="red", box=box.HEAVY))
                    Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                    continue
                template_pak_path = pak_files_5[int(sel.strip()) - 1]

            edit_files_5 = [p for p in lua_edit.rglob('*') if p.is_file()]
            if not edit_files_5:
                console.print(Panel(
                    f"[red]❌ No files in EDIT_LUA: {lua_edit.resolve()}[/red]",
                    border_style="red", box=box.HEAVY
                ))
                Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                continue

            resolved_files = []
            unresolved     = []

            ingame_csv_folder = lua_edit / "InGame" / "EvoBase" / "CSV"
            for p in edit_files_5:
                filename = p.name
                try:
                    p.relative_to(ingame_csv_folder)
                    in_ingame = True
                except ValueError:
                    in_ingame = False

                if in_ingame:
                    if is_bgmi:
                        resolved_path = f"Content/MultiRegion/Content/IN/CSV/InGame/EvoBase/CSV/{filename}"
                    else:
                        resolved_path = f"Content/CSV/InGame/EvoBase/CSV/{filename}"
                    resolved_files.append((p, resolved_path))
                else:
                    matches = [k for k in file_path_map if k.lower() == filename.lower()]
                    if not matches:
                        matches = [k for k in file_path_map if filename.lower() in k.lower()]
                    if matches:
                        resolved_files.append((p, file_path_map[matches[0]]))
                    else:
                        unresolved.append(p)

            if not resolved_files:
                console.print(Panel(
                    "[red]❌ No files matched the CSV paths! Check your EDIT_LUA file names.[/red]",
                    border_style="red", box=box.HEAVY
                ))
                Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                continue

            game_display  = "BGMI" if is_bgmi else "PUBG"
            match_lines   = [f"[bold bright_yellow]📌 CSV: {game_display} ({selected_csv_name})[/bold bright_yellow]", ""]
            match_lines  += [f"  [bold green]✔[/] [bold white]{p.name}[/] [dim]→[/] [dim yellow]{rp}[/]" for p, rp in resolved_files]
            if unresolved:
                match_lines += ["", f"[bold red]⚠ {len(unresolved)} file(s) had no CSV match (skipped):[/bold red]"]
                match_lines += [f"  [dim red]✘ {p.name}[/]" for p in unresolved]
            match_lines.append("")
            match_lines.append(f"[bold {get_banner_color()}]📊 Total: {len(resolved_files)} files will be built into new PAK[/bold {get_banner_color()}]")
            console.print(Panel("\n".join(match_lines),
                title= f"[bold white on {get_banner_color()}] ⚡ CSV PATH RESOLVER ⚡ [/]",
                border_style=get_banner_color(), box=box.HEAVY))

            confirm = Prompt.ask("\n[bold {get_banner_color()}]Proceed with BUILD NEW PAK?[/bold {get_banner_color()}] [bold white](y/n)[/bold white]", default="y")
            if confirm.lower() != 'y':
                continue

            result_dir_5 = lua_base / "MOD_REPACK"
            result_dir_5.mkdir(parents=True, exist_ok=True)
            custom_name_5 = Prompt.ask(
                f"\n[bold {get_banner_color()}]Yeni PAK için Özel İsim girin (Şablon adıyla bırakmak için Enter)[/bold {get_banner_color()}]",
                default=template_pak_path.name
            )
            final_name_5 = _format_custom_pak_filename(custom_name_5, template_pak_path.name) if custom_name_5.strip() != template_pak_path.name else template_pak_path.name
            output_pak_5 = result_dir_5 / final_name_5

            try:
                template_pak_obj = TencentPakFile(template_pak_path, is_od=True)
                version_5   = template_pak_obj._pak_info.version
                keystream_5 = PakCrypto.zuc_keystream()
                mp_str_5, _ = _get_all_dirs_and_mp(template_pak_obj)

                template_entry_5 = None
                for _dp, _files in template_pak_obj._index.items():
                    for _n, _e in _files.items():
                        template_entry_5 = _e; break
                    if template_entry_5: break

                if template_entry_5 is None:
                    console.print(Panel("[red]❌ Template PAK has no entries![/red]", border_style="red", box=box.HEAVY))
                    Prompt.ask("\n[bold bright_blue]Press Enter to return...[/bold bright_blue]", default="")
                    continue

                out_buf_5   = bytearray()
                new_files_5 = []
                all_dirs_5  = {}
                file_rows_5 = []

                with Progress(
                    SpinnerColumn(),
                    TextColumn("[bold cyan][BUILD][/bold cyan] {task.description}"),
                    BarColumn(), TimeElapsedColumn(), console=console
                ) as progress:
                    task = progress.add_task("Building...", total=len(resolved_files))
                    for p, fp_5 in resolved_files:
                        dir_key = str(PurePath(fp_5).parent).replace('\\', '/') + '/'
                        if dir_key == './': dir_key = ''

                        ne      = _cp.copy(template_entry_5)
                        new_raw = p.read_bytes()
                        pak_rel_5 = PurePath(fp_5)

                        ne.uncompressed_size  = len(new_raw)
                        ne.compression_method = template_entry_5.compression_method
                        ne.encryption_method  = template_entry_5.encryption_method
                        ne.encrypted          = template_entry_5.encrypted
                        ne.unk1               = template_entry_5.unk1
                        ne.unk2               = SHA1.new((mp_str_5 + fp_5).lower().encode('utf-8')).digest()
                        ne.index_new_sep      = template_entry_5.index_new_sep
                        ne.compressed_blocks  = []

                        if ne.compression_method == CM_NONE:
                            cipher = (template_pak_obj._apply_encrypt_for_entry(
                                          new_raw, pak_rel_5, ne.encryption_method)
                                      if ne.encrypted else new_raw)
                            ne.offset  = len(out_buf_5)
                            ne.size    = len(new_raw)
                            out_buf_5 += cipher
                        else:
                            cs     = (template_entry_5.compression_block_size
                                      if template_entry_5.compression_block_size > 0 else 65536)
                            chunks = [new_raw[i:i + cs] for i in range(0, len(new_raw), cs)]
                            order  = PakCrypto.generate_block_indices(len(chunks), ne.encryption_method)
                            inv    = [0] * len(chunks)
                            for logical_i, phys_i in enumerate(order):
                                inv[phys_i] = logical_i

                            cipher_by_logical = []
                            for chunk in chunks:
                                compressed = PakCompression.compress_block(
                                    chunk,
                                    ne.compression_method,
                                    template_pak_obj._zstd_dict,
                                    None,
                                )
                                cipher = (template_pak_obj._apply_encrypt_for_entry(
                                              compressed, pak_rel_5, ne.encryption_method)
                                          if ne.encrypted else compressed)
                                cipher_by_logical.append(cipher)

                            new_blks = []
                            for phys_i in range(len(chunks)):
                                blk_data  = cipher_by_logical[inv[phys_i]]
                                blk       = PakCompressedBlock.__new__(PakCompressedBlock)
                                blk.start = len(out_buf_5)
                                blk.end   = blk.start + len(blk_data)
                                out_buf_5 += blk_data
                                new_blks.append(blk)
                            ne.compressed_blocks = new_blks
                            ne.offset = new_blks[0].start if new_blks else len(out_buf_5)
                            ne.size   = sum(b.end - b.start for b in new_blks)

                        ne.content_hash = SHA1.new(bytes(out_buf_5[ne.offset:ne.offset+ne.size])).digest()
                        new_files_5.append(ne)
                        all_dirs_5.setdefault(dir_key, {})[p.name] = ne
                        file_rows_5.append((fp_5, ne.uncompressed_size, ne.size))
                        progress.update(task, advance=1, description=p.name)

                summary_5 = Table(title="Files Built into New PAK", box=box.ROUNDED, border_style="cyan")
                summary_5.add_column("Path in PAK",   style=f"bold {get_banner_color()}")
                summary_5.add_column("Original Size", justify="right", style="dim")
                summary_5.add_column("Stored Size",   justify="right", style="dim")
                for fp_5, orig_sz, stored_sz in file_rows_5:
                    summary_5.add_row(fp_5, human_size(orig_sz), human_size(stored_sz))
                console.print(summary_5)

                id_to_idx_5 = {id(ne): i for i, ne in enumerate(new_files_5)}
                idx_5  = bytearray(_pw_string(mp_str_5))
                idx_5 += struct.pack('<I', len(new_files_5))
                for ne in new_files_5:
                    idx_5 += _pw_entry(ne, version_5)
                idx_5 += struct.pack('<Q', len(all_dirs_5))
                for dp_str, dir_files in all_dirs_5.items():
                    idx_5 += _pw_string(dp_str)
                    idx_5 += struct.pack('<Q', len(dir_files))
                    for name, e in dir_files.items():
                        idx_5 += _pw_string(name)
                        idx_5 += struct.pack('<i', ~id_to_idx_5[id(e)])

                index_plain_5 = bytes(idx_5)
                new_sha1_5    = SHA1.new(index_plain_5).digest()

                if template_pak_obj._pak_info.index_encrypted:
                    try:
                        key = PakCrypto.rsa_extract(template_pak_obj._pak_info.packed_key, RSA_MOD_1)
                        iv  = PakCrypto.rsa_extract(template_pak_obj._pak_info.packed_iv,  RSA_MOD_1)
                        if key and iv and len(key) == 32 and len(iv) >= 16:
                            aes = AES.new(key, MODE_CBC, iv[:16])
                            pad = (-len(index_plain_5)) % AES.block_size or AES.block_size
                            index_bytes_5 = aes.encrypt(index_plain_5 + bytes([pad]*pad))
                        else:
                            index_bytes_5 = index_plain_5
                    except:
                        index_bytes_5 = index_plain_5
                else:
                    index_bytes_5 = index_plain_5

                new_idx_offset_5 = len(out_buf_5)
                out_buf_5       += index_bytes_5

                orig_fc_5 = template_pak_obj._file_content
                _, _, _, _, old_idx_plain_5 = _parse_raw_index_exact(template_pak_obj)
                new_footer_5 = _compute_updated_footer(
                    orig_fc_5, version_5, template_pak_path.stem, output_pak_5.stem,
                    template_pak_obj._pak_info.index_offset, template_pak_obj._pak_info.index_size, _sha1_digest(old_idx_plain_5),
                    new_idx_offset_5, len(index_bytes_5), new_sha1_5
                )
                out_buf_5 += new_footer_5

                with open(output_pak_5, 'wb') as f:
                    f.write(out_buf_5)

                console.print(Panel(
                    f"[bold bright_blue]▶ CSV SOURCE[/bold bright_blue]      [bold white]{selected_csv_name}[/bold white]\n"
                    f"[bold bright_blue]▶ TEMPLATE PAK[/bold bright_blue]    [bold white]{template_pak_path.name}[/bold white]\n"
                    f"[bold bright_blue]▶ FILES BUILT[/bold bright_blue]     [bold yellow]{len(new_files_5)}[/bold yellow]\n"
                    f"[bold bright_blue]▶ OUTPUT[/bold bright_blue]          [bold green]{output_pak_5}[/bold green]\n"
                    f"[bold bright_blue]▶ PATH MODE[/bold bright_blue]       [bold green]AUTO CSV PATH RESOLVER[/bold green]",
                    title= f"[bold white on {get_banner_color()}] ⚡ BUILD NEW PAK SUCCESS ⚡ [/]",
                    border_style=get_banner_color(), box=box.HEAVY
                ))

                try:
                    TencentPakFile(output_pak_5, is_od=True)
                    console.print(Panel("[bold green]✅ VERIFICATION PASSED[/bold green]", border_style="green", box=box.ROUNDED))
                except Exception as ve:
                    console.print(Panel(f"[bold yellow]⚠ Verification note: {ve}[/bold yellow]", border_style="yellow", box=box.ROUNDED))

            except Exception as e:
                console.print(Panel(f"[bold red]❌ Build failed: {e}[/bold red]", border_style="red", box=box.HEAVY))
                import traceback; traceback.print_exc()

            Prompt.ask("\n[bold bright_blue]Press Enter to return to Lua Menu...[/bold bright_blue]", default="")

        elif choice == "6":
            run_lua_enc_dec()

        elif choice == "7":
            run_original_1to1_repack_tool()

        elif choice == "8":
            run_custom_named_pak_tool()

        elif choice == "0":
            return

def goodbye_glacier_light_effect():
    console.clear()
    cols, rows = shutil.get_terminal_size()
    W, H = cols, rows
    particles = ["·", "•", "°", "*", "×", "■"]
    b_color = get_banner_color()

    with Live(console=console, screen=True, refresh_per_second=24) as live:
        for step in range(12):
            lines = ["".join(random.choice(particles) if random.random() < 0.05 else " " for _ in range(W)) for _ in range(H-1)]
            live.update(Text("\n".join(lines), style=b_color))
            time.sleep(0.04)

    console.clear()
    console.print("\n" * rows, style="on white") 
    time.sleep(0.15) 
    console.clear()

    def make_exit_panel(style_main, style_sub, style_off):
        msg = Text.assemble(
            (to_fancy("GOOD BYE BABYY\n\n"), style_main),
            (to_fancy("SYSTEM DISCONNECTED\n"), style_sub),
            (to_fancy("OFFLINE NOW"), style_off)
        )
        return Panel(Align.center(msg), border_style=style_main, box=box.DOUBLE, padding=(2, 5))

    stages = [
        ("dim", "dim", "dim"),
        ("bold black", "dim", "dim"),
        (f"bold {b_color}", "bold black", "dim"),
        (f"bold white on {b_color}", f"bold {b_color}", "bold black"),
        ("bold bright_white", "bold bright_white", "bold bright_white")
    ]

    with Live(console=console, screen=True, refresh_per_second=12) as live:
        for s1, s2, s3 in stages:
            content = Align.center(make_exit_panel(s1, s2, s3), vertical="middle")
            live.update(content)
            time.sleep(0.2)
        time.sleep(0.6)

    console.clear()
    final_panel = make_exit_panel(f"blink bold {b_color}", "bold white", "bold red")
    console.print("\n" * (rows // 4))
    console.print(final_panel)
    time.sleep(2)
    sys.exit()

def print_banner_and_header():
    console.clear()
    console.print(get_neon_header())

def print_user_profile():
    from datetime import datetime
    b_color = get_banner_color()
    now = datetime.now()
    grid = Table.grid(expand=True)
    grid.add_column(justify="left")
    grid.add_column(justify="right")
    grid.add_row(
        f"[bold {b_color}]🔑 {to_fancy('Key')}:[/bold {b_color}] [bold white][/]",
        f"[bold {b_color}]{to_fancy('Valid for')}:[/bold {b_color}] [bold yellow]{to_fancy('LIFETIME')}[/]"
    )
    grid.add_row(
        f"[bold {b_color}]⏳ {to_fancy('Expiry')}:[/bold {b_color}] [bold white]{to_fancy('NEVER')}[/]",
        f"[bold {b_color}]🚀 {to_fancy('Version')}:[/bold {b_color}] [bold white]{to_fancy('V1.0 (LATEST)')}[/]"
    )
    console.print(Panel(
        grid,
        title=f"[bold black on {b_color}] 💎 {to_fancy('VIP ACCOUNT INFO')} 💎 [/]",
        border_style=b_color,
        box=box.HEAVY,
        padding=(0, 1)
    ))
    console.print(Panel(
        Align.center(Text(f" ● {to_fancy('SECURE CONNECTION ESTABLISHED')} ● ", style=f"bold black on {b_color}")),
        border_style=b_color, box=box.SIMPLE, padding=(0,0)
    ))


def mini_clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def get_terminal_width():
    try:
        return os.get_terminal_size().columns
    except (AttributeError, OSError):
        return 80

def mini_display_tool_name():
    mini_clear_screen()
    width = get_terminal_width()
    
    Y = "\033[1;33m"
    W = "\033[1;37m"
    G = "\033[1;32m"
    C = "\033[1;36m"
    RESET = "\033[0m"
    
    banner_lines = [
        r"   _____ __ __  ____   _  __  ______ ____   ____   __ ",
        r"  / ___// //_/ /  _/  / |/ /  /_  __// __ \ / __ \ / / ",
        r"  \__ \/ ,<    / /   /  |/ /    / /  / / / // / / // /  ",
        r" ___/ / /| | _/ /   / /|  /    / /  / /_/ // /_/ // /___",
        r"/____/_/ |_|/___/  /_/ |_/    /_/   \____/ \____//_____/"
    ]
    
    for line in banner_lines:
        print((G + line + RESET).center(width + len(G) + len(RESET)))
    
    print("\n")
    
    box_lines = []
    
    for line in box_lines:
        ansi_len = line.count('\033') * 9
        print(line.center(width + ansi_len))
        
    print("\n")

def mini_mark_block_as_modified(file_path, byte_offset):
    block_idx = byte_offset // mini_BLOCK_SIZE
    if file_path not in mini_modified_blocks_map:
        mini_modified_blocks_map[file_path] = set()
    mini_modified_blocks_map[file_path].add(block_idx)
    if block_idx > 0:
        mini_modified_blocks_map[file_path].add(block_idx - 1)
    mini_modified_blocks_map[file_path].add(block_idx + 1)

def mini_load_all_skins_data():
    skins_by_id = {}
    if not os.path.exists(mini_ALL_TXT_PATH):
        print(f"{colorama.Fore.RED}🚨 {to_fancy('ALL.txt not found at')} {mini_ALL_TXT_PATH}")
        return skins_by_id
    with open(mini_ALL_TXT_PATH, "r", encoding="utf-8", errors='ignore') as f:
        for line in f:
            parts = line.strip().split("|")
            if len(parts) >= 2:
                skin_id = parts[0].strip()
                hex_val = parts[1].strip().lower()
                skin_name = parts[2].strip() if len(parts) >= 3 else ""
                skins_by_id[skin_id] = {'hex': hex_val, 'name': skin_name}
    return skins_by_id

def mini_load_index_data():
    index_data = {}
    if not os.path.exists(mini_INDEX_FILE_PATH):
        print(f"{colorama.Fore.YELLOW}⚠️ {to_fancy('index.txt not found at')} {mini_INDEX_FILE_PATH}")
        return index_data
    with open(mini_INDEX_FILE_PATH, 'r', encoding='utf-8', errors='ignore') as file:
        for line in file:
            parts = line.strip().split('|')
            if len(parts) >= 4:
                name = parts[2].strip()
                index_hex = parts[3].strip().lower()
                index_data.setdefault(name, []).append(index_hex)
    return index_data

def mini_load_modskin_pairs():
    pairs = []
    if not os.path.exists(mini_MODSKIN_FILE):
        print(f"{colorama.Fore.RED}🚨 {to_fancy('modskin.txt not found at')} {mini_MODSKIN_FILE}")
        return pairs
    with open(mini_MODSKIN_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'): continue
            parts = re.split(r'[,\s\->]+', line)
            if len(parts) >= 2:
                pairs.append((parts[0].strip(), parts[1].strip()))
    return pairs

def mini_write_changelog():
    os.makedirs(mini_OUTPUT_DIR, exist_ok=True)
    with open(mini_CHANGELOG_PATH, "w", encoding="utf-8") as f:
        f.write(f"🌟 {to_fancy('Combined Mod Tool Changelog')} 🌟\n")
        f.write("==============================\n\n")
        for idx, entry in enumerate(mini_changelog_entries, 1):
            f.write("==============================\n")
            f.write(f"{idx}. {to_fancy('ID PAIR')}: {entry['id_pair']}\n")
            f.write(f"{to_fancy('FILE NAME')}: {entry['file_name']}\n")
            f.write(f"{to_fancy('Source Item')}: {entry['source_item']}\n")
            f.write(f"{to_fancy('Target Item')}: {entry['target_item']}\n")
            f.write(f"{to_fancy('CHANGED HEX FROM')}: {entry['source_hex']} {to_fancy('TO')}: {entry['target_hex']}\n")
            if entry.get('index_occurrences', 0) > 0:
                f.write(f"{to_fancy('INDEX CHANGED FROM')}: {entry['source_index']} {to_fancy('TO')}: {entry['target_index']} ({entry['index_occurrences']} occurrence(s))\n")
            elif entry.get('index_failure_reason'):
                f.write(f"{to_fancy('Index replacement note')}: {entry['index_failure_reason']}\n")
            f.write("==============================\n\n")

def mini_remove_readonly(func, path, excinfo):
    try:
        os.chmod(path, stat.S_IWRITE)
        func(path)
    except Exception: _ = False

def mini_copy_files_to_output():
    print(f"\n{colorama.Fore.CYAN}📁 {to_fancy('Step 1: Copying files from INPUT to OUTPUT...')}")
    if not os.path.exists(mini_INPUT_DIR):
        print(f"{colorama.Fore.RED}🚨 {to_fancy('INPUT directory not found')}: {mini_INPUT_DIR}")
        return False
    if os.path.exists(mini_OUTPUT_DIR):
        max_retries = 3
        for attempt in range(max_retries):
            try:
                shutil.rmtree(mini_OUTPUT_DIR, onerror=mini_remove_readonly)
                break
            except PermissionError:
                if attempt < max_retries - 1:
                    print(f"{colorama.Fore.YELLOW}⚠️ {to_fancy('OUTPUT folder is locked. Retrying in 1s...')}")
                    time.sleep(1)
                else:
                    print(f"\n{colorama.Fore.RED}❌ {to_fancy('ERROR: Cannot delete OUTPUT folder. It is open in another program.')}")
                    input(f"{colorama.Fore.YELLOW}{to_fancy('Press Enter after closing to try again...')}{colorama.Style.RESET_ALL}")
                    try: shutil.rmtree(mini_OUTPUT_DIR, onerror=mini_remove_readonly)
                    except Exception as e:
                        print(f"{colorama.Fore.RED}❌ {to_fancy('Failed to clean OUTPUT')}: {e}")
                        return False
            except Exception as e:
                print(f"{colorama.Fore.RED}❌ {to_fancy('Error cleaning OUTPUT')}: {e}")
                return False
    try:
        shutil.copytree(mini_INPUT_DIR, mini_OUTPUT_DIR)
        file_count = sum(len(files) for _, _, files in os.walk(mini_OUTPUT_DIR))
        print(f"{colorama.Fore.GREEN}✅ {to_fancy(f'Copied {file_count} files to OUTPUT directory')}")
        return True
    except Exception as e:
        print(f"{colorama.Fore.RED}❌ {to_fancy('Error copying files')}: {e}")
        return False

def mini_process_mod_skin():
    global mini_modified_blocks_map
    mini_modified_blocks_map = {}
    print(f"\n{colorama.Fore.LIGHTBLUE_EX}🔧 {to_fancy('Step 2: Processing Mod Skin replacements...')}")
    
    is_swap = False
    mode_str = "REPLACE (One-Way)"
    print(f"{colorama.Fore.CYAN}{to_fancy('Mode')}: {colorama.Fore.LIGHTGREEN_EX}{to_fancy(mode_str)} [AUTO SELECTED]")
    
    skins_data = mini_load_all_skins_data()
    index_data = mini_load_index_data()
    id_pairs = mini_load_modskin_pairs()
    if not id_pairs:
        print(f"{colorama.Fore.RED}⚠️ {to_fancy('No ID pairs found in modskin.txt')}")
        return
        
    print(f"{colorama.Fore.LIGHTGREEN_EX}✅ {to_fancy(f'Found {len(id_pairs)} ID pairs to process')}")
    resolved_ops = []
    missing_ids = set()
    for s_id, t_id in id_pairs:
        if s_id not in skins_data:
            missing_ids.add(s_id)
            continue
        if t_id not in skins_data:
            missing_ids.add(t_id)
            continue
        s_hex = skins_data[s_id]['hex']
        s_name = skins_data[s_id]['name']
        t_hex = skins_data[t_id]['hex']
        t_name = skins_data[t_id]['name']
        resolved_ops.append({
            'search_hex': t_hex, 'replace_hex': s_hex,
            'search_name': t_name, 'replace_name': s_name,
            'label': f"{s_id} -> {t_id}",
            'op_type': "REPLACE"
        })
        
    if missing_ids:
        print(f"{colorama.Fore.LIGHTBLUE_EX}⚠️ {to_fancy(f'Warning: {len(missing_ids)} IDs not found in ALL.txt:')} {colorama.Fore.CYAN}{', '.join(sorted(missing_ids))}")
    if not resolved_ops:
        print(f"{colorama.Fore.RED}❌ {to_fancy('Empty operational queue. Nothing to process.')}")
        return
        
    modified_files = 0
    for root, dirs, files in os.walk(mini_OUTPUT_DIR):
        for file_name in files:
            file_path = os.path.join(root, file_name)
            if file_name.lower().endswith('.txt'): continue
            try:
                with open(file_path, 'rb') as f:
                    content_bytes = f.read()
            except Exception as e:
                print(f"{colorama.Fore.RED}❌ {to_fancy('Error reading')} {file_name}: {e}")
                continue
            hex_data = content_bytes.hex()
            file_modified = False
            for op in resolved_ops:
                s_hex = op['search_hex']
                r_hex = op['replace_hex']
                s_name = op['search_name']
                r_name = op['replace_name']
                if s_hex not in hex_data: continue
                occ = hex_data.count(s_hex)
                if occ >= 2:
                    first_pos = hex_data.find(s_hex)
                    second_pos = hex_data.find(s_hex, first_pos + len(s_hex))
                    if second_pos != -1:
                        hex_data = hex_data[:second_pos] + r_hex + hex_data[second_pos+len(s_hex):]
                        file_modified = True
                        mini_mark_block_as_modified(file_path, second_pos // 2)
                        idx_occ = 0
                        idx_reason = ""
                        mod_idx_from = "N/A"
                        mod_idx_to = "N/A"
                        if s_name in index_data and r_name in index_data:
                            search_candidates = index_data[s_name]
                            replacement_index = index_data[r_name][0]
                            window_start = max(0, first_pos - 60)
                            window = hex_data[window_start:first_pos]
                            found = False
                            for candidate in search_candidates:
                                if candidate in window:
                                    mod_idx_from = candidate
                                    mod_idx_to = replacement_index
                                    window_replaced = window.replace(candidate, replacement_index, 1)
                                    local_idx = window.find(candidate)
                                    real_idx = window_start + local_idx
                                    hex_data = hex_data[:window_start] + window_replaced + hex_data[first_pos:]
                                    idx_occ = 1
                                    found = True
                                    mini_mark_block_as_modified(file_path, real_idx // 2)
                                    break
                            if not found: idx_reason = "Index hex not found in window"
                        else: idx_reason = "Index names missing"
                        rel_path = os.path.relpath(file_path, mini_OUTPUT_DIR)
                        mini_changelog_entries.append({
                            'id_pair': f"{op['label']} ({op['op_type']})",
                            'file_name': rel_path,
                            'source_item': f"{s_name} [Found]",
                            'target_item': f"{r_name} [Applied]",
                            'source_hex': s_hex,
                            'target_hex': r_hex,
                            'source_index': mod_idx_from,
                            'target_index': mod_idx_to,
                            'index_occurrences': idx_occ,
                            'index_failure_reason': idx_reason
                        })
            if file_modified:
                try:
                    with open(file_path, 'wb') as f:
                        f.write(bytes.fromhex(hex_data))
                    modified_files += 1
                except Exception as e:
                    print(f"{colorama.Fore.RED}❌ {to_fancy('Error writing')} {file_name}: {e}")
    print(f"{colorama.Fore.LIGHTGREEN_EX}✅ {to_fancy(f'Modified {modified_files} files')}")

def mini_build_pattern_groups(hex_list):
    groups = {}
    for hx in hex_list:
        try: b = bytes.fromhex(hx)
        except ValueError: continue
        if not b: continue
        groups.setdefault(len(b), set()).add(b)
    return groups

def mini_null_bytes_in_file(file_path, pattern_groups, dirty_blocks, target_counts={2}):
    try: data = Path(file_path).read_bytes()
    except: return 0
    ba = bytearray(data)
    total_hits = 0
    modified = False
    file_size = len(ba)
    for block_idx in dirty_blocks:
        start_offset = block_idx * mini_BLOCK_SIZE
        if start_offset >= file_size: continue
        end_offset = min(start_offset + mini_BLOCK_SIZE, file_size)
        block_len = end_offset - start_offset
        block_mv = memoryview(ba)[start_offset:end_offset]
        for L, patterns in pattern_groups.items():
            if L <= 0 or block_len < L: continue
            zero = b"\x00" * L
            occurrences = {}
            i = 0
            end = block_len - L
            while i <= end:
                chunk = bytes(block_mv[i:i+L])
                if chunk in patterns:
                    if chunk not in occurrences: occurrences[chunk] = []
                    occurrences[chunk].append(i)
                    i += L
                else: i += 1
            for pat, positions in occurrences.items():
                count = len(positions)
                if count in target_counts:
                    for pos in positions:
                        abs_pos = start_offset + pos
                        ba[abs_pos:abs_pos+L] = zero
                    total_hits += count
                    modified = True
    if modified:
        Path(file_path).write_bytes(ba)
    return total_hits

def mini_process_size_fix():
    skins_data = mini_load_all_skins_data()
    if not skins_data:
        return
        
    protected_ids = set()
    protected_hexes_from_ids = set()
    if os.path.exists(mini_MODSKIN_FILE):
        with open(mini_MODSKIN_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'): continue
                parts = re.split(r'[,\s\->]+', line)
                for part in parts:
                    part = part.strip()
                    if part: protected_ids.add(part)
    for skin_id in protected_ids:
        if skin_id in skins_data:
            protected_hex = skins_data[skin_id]['hex']
            protected_hexes_from_ids.add(protected_hex.lower())
    
    valid_entries = []
    skipped_count_name = 0
    skipped_count_zeros = 0
    skipped_count_id = 0
    exclude_keywords = {"face", "hair", "head", "male", "female"}
    for skin_id, info in skins_data.items():
        hex_code = info['hex']
        skin_name = info['name'].lower()
        if skin_id in protected_ids:
            skipped_count_id += 1
            continue
        if any(keyword in skin_name for keyword in exclude_keywords):
            skipped_count_name += 1
            continue
        if "0000" in hex_code:
            skipped_count_zeros += 1
            continue
        valid_entries.append((hex_code, skin_name))
    
    exclude_hexes = set()
    for entry in mini_changelog_entries:
        exclude_hexes.add(entry.get('source_hex', '').lower())
        exclude_hexes.add(entry.get('target_hex', '').lower())
        if entry.get('source_index', "N/A") != "N/A": 
            exclude_hexes.add(entry['source_index'].lower())
        if entry.get('target_index', "N/A") != "N/A": 
            exclude_hexes.add(entry['target_index'].lower())
    
    exclude_txt_path = os.path.join(mini_BASE_DIR, "exclude.txt")
    os.makedirs(os.path.dirname(exclude_txt_path), exist_ok=True)
    
    with open(exclude_txt_path, 'w', encoding='utf-8') as f:
        if exclude_hexes:
            
            f.write(" ".join(sorted(exclude_hexes)))
        else:
            f.write("")
    
    exclude_hexes.update(protected_hexes_from_ids)

    print(f"{colorama.Fore.CYAN}{to_fancy('Nulling Mode:')} {colorama.Fore.LIGHTGREEN_EX}AUTO NULL SYSTEM [AUTO SELECTED]")
    
    target_counts = {2}
    
    final_hexes = []
    for hx, name in valid_entries:
        if hx in exclude_hexes: continue
        final_hexes.append(hx)
        
    pattern_groups = mini_build_pattern_groups(final_hexes)
    files_to_process = []
    for root, dirs, files in os.walk(mini_OUTPUT_DIR):
        for file_name in files:
            if not file_name.lower().endswith('.txt'):
                files_to_process.append(os.path.join(root, file_name))
    
    total_nulled = 0
    files_modified = 0
    
    with console.status("[bold cyan]Scanning and Nulling Hex values...[/]", spinner="dots"):
        for file_idx, file_path in enumerate(files_to_process, 1):
            dirty_blocks = mini_modified_blocks_map.get(file_path, set())
            if not dirty_blocks: continue
            hits = mini_null_bytes_in_file(file_path, pattern_groups, dirty_blocks, target_counts)
            if hits > 0:
                files_modified += 1
                total_nulled += hits
    
    print()
    with open(mini_NULLED_TXT_PATH, 'w', encoding='utf-8') as f:
        f.write("Nulled Hex Values Report\n========================\n")
        f.write(f"Files modified: {files_modified}\nUnique hex values nulled: {len(final_hexes)}\nTotal occurrences replaced: {total_nulled}\n")
    print(f"{colorama.Fore.LIGHTGREEN_EX}✅ {to_fancy('Size fix processing complete.')}")
    
def mini_run_auto_theme():
    DEFAULT_HEX = "7480100C"
    b_color = get_banner_color()
    
    while True:
        mini_display_tool_name()
        
        menu_table = Table(show_header=False, box=box.SIMPLE, expand=True)
        menu_table.add_column("𝐎𝐏𝐓", style=f"bold {get_banner_color()}", justify="center", width=4)
        menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
        
        menu_table.add_row("1", f"[bold cyan]▶[/] [bold {get_banner_color()}]{to_fancy('SWAP LOBBY INDEX')}[/]")
        menu_table.add_row("2", f"[bold red]▶[/] [bold {get_banner_color()}]{to_fancy('BACK TO MAIN MENU')}[/]")
        
        console.print(Panel(
            menu_table, 
            border_style=b_color, 
            box=box.HEAVY, 
            title=f"[bold black on {b_color}] 👑 {to_fancy('AUTO THEME CHANGER')} 👑 [/]"
        ))

        choice = Prompt.ask(f"[bold {b_color}]{to_fancy('ENTER COMMAND')} >[/bold {b_color}]", choices=["1", "2"])
        
        if choice == "1":
            lobbies = []
            try:
                with open(mini_LOBBY_FILE, "r") as file:
                    for line in file:
                        parts = line.strip().split("|")
                        if len(parts) == 3: lobbies.append((parts[1].strip(), parts[2].strip()))
            except FileNotFoundError: _ = False
            
            if not lobbies:
                console.print(f"[red]❌ {to_fancy('lobby.txt not found or empty.')}[/red]")
                time.sleep(1); continue

            console.print(f"\n[bold {b_color}]── {to_fancy('AVAILABLE LOBBIES')} ──[/bold {b_color}]\n")
            for i, (_, name) in enumerate(lobbies, 1):
                console.print(f"[bold bright_blue]{i:02d}.[/] [bold {get_banner_color()}]{to_fancy(name)}[/]")
            
            lobby_choice = Prompt.ask(f"\n[bold {b_color}]{to_fancy('Select a lobby theme ID')}[/bold {b_color}]")
            try:
                lobby_idx = int(lobby_choice) - 1
                if 0 <= lobby_idx < len(lobbies):
                    target_hex, lobby_name = lobbies[lobby_idx]
                    
                    with console.status(f"[bold {b_color}]Applying {lobby_name} theme...[/]"):
                        default_hex_bytes = bytes.fromhex(DEFAULT_HEX)
                        target_hex_bytes = bytes.fromhex(target_hex)
                        for filename in os.listdir(mini_AUTO_THEME_FILES):
                            file_path = os.path.join(mini_AUTO_THEME_FILES, filename)
                            with open(file_path, "rb") as file: file_data = file.read()
                            updated_data = bytearray(file_data)
                            
                            default_pos = target_pos = None
                            for i in range(len(file_data) - len(default_hex_bytes), 7, -1):
                                if file_data[i:i + len(default_hex_bytes)] == default_hex_bytes:
                                    default_index = file_data[i - 8]; default_pos = i - 8; break
                            for i in range(len(file_data) - len(target_hex_bytes), 7, -1):
                                if file_data[i:i + len(target_hex_bytes)] == target_hex_bytes:
                                    target_index = file_data[i - 8]; target_pos = i - 8; break
                                    
                            if default_pos is not None and target_pos is not None:
                                updated_data[default_pos] = target_index
                                updated_data[target_pos] = default_index
                                result_path = os.path.join(mini_AUTO_THEME_RESULT, filename)
                                os.makedirs(mini_AUTO_THEME_RESULT, exist_ok=True)
                                with open(result_path, "wb") as file: file.write(updated_data)
                    
                    console.print(f"[bold {get_banner_color()}]✔ SUCCESS: Lobby Swap Applied![/bold {get_banner_color()}]")
                else: console.print(f"[red]❌ {to_fancy('Invalid ID.')}[/red]")
            except ValueError: console.print(f"[red]❌ {to_fancy('Invalid input.')}[/red]")
        elif choice == "2": break
        time.sleep(1)

def mini_run_hit_loot_tool():
    mini_display_tool_name()
    
    zsdic_console.print(Panel(
        f"[bold bright_blue]🌟 HIT EFFECT & LOOTCRATES TOOL[/bold bright_blue]\n"
        f"[dim]ID pairs from ZSDIC/modskin.txt | Files from MINI[/dim]",
        border_style="bright_blue",
        box=box.HEAVY
    ))
    
    global game_key, BASE_DIR
    
    if 'game_key' not in globals() or game_key not in ["BGMI", "PUBG"]:
        game_key = "BGMI"
    
    game_folder = f"{game_key}_SKIN"
    game_base = os.path.join(BASE_DIR, game_folder)
    
    zsdic_base = os.path.join(game_base, "ZSDIC")
    zsdic_modskin = os.path.join(zsdic_base, "modskin.txt")
    
    mini_base = os.path.join(game_base, "MINI")
    mini_icon = os.path.join(mini_base, "MINI_ICON")
    mini_txts = os.path.join(mini_icon, "TXTS")
    mini_all = os.path.join(mini_txts, "ALL.txt")
    
    mini_HIT_ORIG = os.path.join(mini_base, "HIT EFFECT", "org")
    mini_HIT_MODIFIED = os.path.join(mini_base, "HIT EFFECT", "modified")
    mini_LOOT_ORIG = os.path.join(mini_base, "LOOTCRATES", "org")
    mini_LOOT_MODIFIED = os.path.join(mini_base, "LOOTCRATES", "modified")
    
    if not os.path.exists(mini_all):
        zsdic_console.print(Panel(
            f"[red]❌ ALL.txt not found![/red]\n"
            f"[dim]Expected: {mini_all}[/dim]",
            border_style="red",
            box=box.ROUNDED
        ))
        return
    
    id_pairs = []
    
    if os.path.exists(zsdic_modskin):
        with open(zsdic_modskin, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                parts = re.split(r'[,\s]+', line.strip())
                if len(parts) >= 2:
                    id_pairs.append((parts[0].strip(), parts[1].strip()))
        
        zsdic_console.print(Panel(
            f"[bold bright_blue]✔ Loaded {len(id_pairs)} pairs from ZSDIC/modskin.txt[/bold bright_blue]",
            border_style="bright_blue",
            box=box.ROUNDED
        ))
    else:
        zsdic_console.print(Panel(
            f"[red]❌ ZSDIC/modskin.txt not found![/red]",
            border_style="red",
            box=box.ROUNDED
        ))
        return
    
    if not id_pairs:
        zsdic_console.print(Panel(
            f"[yellow]⚠ No ID pairs found in ZSDIC/modskin.txt[/yellow]",
            border_style="yellow",
            box=box.ROUNDED
        ))
        return
    
    id_to_entry = {}
    by_name = {}
    
    with open(mini_all, encoding="utf-8", errors="ignore") as fh:
        for line in fh:
            parts = line.strip().split("|")
            if len(parts) >= 3:
                idv = parts[0].strip()
                hx = parts[1].strip().lower()
                name = parts[2].strip()
                id_to_entry[idv] = {"hex": hx, "name": name, "base": name}
                by_name.setdefault(name, {})[0] = hx
    
    zsdic_console.print(Panel(
        f"[bold bright_blue]✔ Loaded {len(id_to_entry)} entries from MINI/MINI_ICON/TXTS/ALL.txt[/bold bright_blue]",
        border_style="bright_blue",
        box=box.ROUNDED
    ))
    
    pairs_hit, pairs_loot = [], []
    
    for a_raw, b_raw in id_pairs:
        if a_raw not in id_to_entry:
            continue
        
        first_hex = id_to_entry[a_raw]["hex"]
        
        if b_raw in id_to_entry:
            hit_hex = id_to_entry[b_raw]["hex"]
            loot_hex = id_to_entry[b_raw]["hex"]
        else:
            hit_hex = b_raw
            loot_hex = b_raw
        
        pairs_hit.append((first_hex, hit_hex))
        if len(first_hex) == len(loot_hex):
            pairs_loot.append((first_hex, loot_hex))
    
    with Live(refresh_per_second=30, console=zsdic_console) as live:
        for i in range(101):
            if i % 5 == 0:
                bar_length = 30
                filled = int((i / 100) * bar_length)
                bar = "█" * filled + "░" * (bar_length - filled)
                
                progress_text = (
                    f"[bold bright_blue]⏳ Processing...[/bold bright_blue]\n\n"
                    f"[bold bright_blue]{bar}[/bold bright_blue] [bold white]{i}%[/bold white]\n"
                    f"[dim]{i}% complete[/dim]"
                )
                
                live.update(Panel(
                    progress_text,
                    title="[bold black on bright_blue] ⚙ PROCESSING ⚙ [/]",
                    border_style="bright_blue",
                    box=box.HEAVY
                ))
            time.sleep(0.02)
    
    for path in [mini_HIT_MODIFIED, mini_LOOT_MODIFIED]:
        if os.path.exists(path):
            try:
                shutil.rmtree(path)
            except:
                _ = False
        os.makedirs(path, exist_ok=True)
    
    def process_files(orig_dir, mod_dir, pairs):
        if not os.path.exists(orig_dir):
            return 0
        
        files = []
        for r, _, fs in os.walk(orig_dir):
            for fn in fs:
                files.append(os.path.join(r, fn))
        
        if not files:
            return 0
        
        count = 0
        for src in files:
            try:
                with open(src, 'rb') as fh:
                    data = fh.read()
            except:
                continue
            
            orig = data
            for first_hex, second_hex in pairs:
                try:
                    to_b = bytes.fromhex(second_hex)
                    from_raw = bytes.fromhex(first_hex)
                except:
                    continue
                
                if len(from_raw) < len(to_b):
                    replacement = from_raw + b'\x00' * (len(to_b) - len(from_raw))
                elif len(from_raw) > len(to_b):
                    replacement = from_raw[:len(to_b)]
                else:
                    replacement = from_raw
                
                if data.count(to_b):
                    data = data.replace(to_b, replacement)
                if data.count(to_b[::-1]):
                    data = data.replace(to_b[::-1], replacement[::-1])
            
            if data != orig:
                rel = os.path.relpath(src, orig_dir)
                outp = os.path.join(mod_dir, rel)
                os.makedirs(os.path.dirname(outp), exist_ok=True)
                with open(outp, 'wb') as outfh:
                    outfh.write(data)
                count += 1
        
        return count

    hit_count = process_files(mini_HIT_ORIG, mini_HIT_MODIFIED, pairs_hit)
    loot_count = process_files(mini_LOOT_ORIG, mini_LOOT_MODIFIED, pairs_loot)
    
    zsdic_console.print(Panel(
        f"[bold bright_blue]✅ Modified {hit_count} HIT files & {loot_count} LOOT files.[/bold bright_blue]",
        border_style="bright_blue",
        box=box.HEAVY
    ))
    
import colorama
from rich import box
from rich.panel import Panel
from rich.table import Table

def mini_full_flow():
    console.print(
        Panel(
            f"[bold bright_cyan]🚀 REPSHMET & SIZE-FIX MASTER ENGINE 🚀[/]\n\n"
            f"[bold blue]M A S T E R   A U T O M A T E D   P I P E L I N E[/]\n"
            f"[dim cyan]──────────────────────────────────────────────[/]\n"
            f"[bold white]Pipeline Status : [bold {get_banner_color()}]READY FOR EXECUTION[/][/bold white]",
            expand=True,
            border_style="bright_blue",
            box=box.HEAVY,
            padding=(1, 2),
            title="[bold black on bright_blue] MASTER ENGINE INITIALIZED [/]",
            title_align="center"
        )
    )

    file_changes = {}

    if not mini_copy_files_to_output(): 
        console.print(Panel("[bold bright_red]✖ SYNC FAILED[/]", border_style="red", expand=True))
        return
        
    res = mini_process_mod_skin()
    
    if isinstance(res, dict):
        file_changes = res
    
    mini_write_changelog()
    mini_process_size_fix()

    if file_changes:
        pair_table = Table(
            title= f"[bold black on {get_banner_color()}] 🔄 REPLACED ID PAIRS DETAILS 🔄 [/]",
            border_style=get_banner_color(),
            box=box.HEAVY,
            expand=True,
            show_lines=True
        )
        pair_table.add_column("📁 TARGET ASSET FILE", style="bold cyan", ratio=2)
        pair_table.add_column("🔄 REPLACED ID PAIR (FROM ➔ TO)", style=f"bold {get_banner_color()}", ratio=2)
        pair_table.add_column("⚡ MATCH MODE", style="bold yellow", ratio=1, justify="center")

        for rel_file, pairs_info in file_changes.items():
            for pair, pinfo in pairs_info.items():
                pair_table.add_row(
                    rel_file,
                    f"[bold white]{pair[0]}[/] ➔ [bold {get_banner_color()}]{pair[1]}[/]",
                    str(pinfo.get('mode', 'REPLACE'))
                )
        console.print(pair_table)

    console.print(Panel(
        f"[bold {get_banner_color()}]✔ MASTER PIPELINE EXECUTED SUCCESSFULLY![/]\n\n"
        f"  [dim white]• Pipeline Status      :[/dim white] [bold {get_banner_color()}]SYSTEM FULLY OPTIMIZED[/]\n"
        f"  [dim white]• Asset Verification   :[/dim white] [bold cyan]ALL ASSETS VERIFIED & PATCHED[/]", 
        border_style=get_banner_color(), 
        box=box.HEAVY,
        expand=True,
        title= f"[bold black on {get_banner_color()}] 📊 EXECUTION COMPLETED [/]",
        padding=(1, 2)
    ))
    
    input(f"\n{colorama.Fore.YELLOW}{to_fancy('Press Enter to continue...')}{colorama.Style.RESET_ALL}")

def mini_menu():
    while True:
        mini_display_tool_name()
        b_color = get_banner_color()
        menu_table = Table(show_header=True, header_style=f"bold black on {b_color}", 
                           box=box.DOUBLE_EDGE, title=f"[reverse]  👑 {to_fancy('MINI SKIN TOOL')} 👑  [/]", 
                           border_style=b_color, expand=True)
        if CURRENT_SESSION_COLOR == "rainbow":
            menu_table.add_column(rainbow_text("𝐎𝐏𝐓"), justify="center", width=4)
            menu_table.add_column(rainbow_text("𝐂𝐎𝐌𝐌𝐀𝐍𝐃"))
            menu_table.add_column(rainbow_text("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍"))
        else:
            menu_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
            menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
            menu_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")
        
        menu_table.add_row(menu_item("1", 0), menu_item("MOD SKIN & SIZE FIX", 1), menu_item("VIP Mod Skin & Size Fix", 5))
        menu_table.add_row(menu_item("2", 2), menu_item("HIT EFFECT & LOOTCRATES", 3), menu_item("Change hit effects", 7))
        menu_table.add_row(menu_item("3", 4), menu_item("AUTO THEME CHANGER", 5), menu_item("Swap lobby index", 9))
        menu_table.add_row(menu_item("0", 6), menu_item("BACK", 7), menu_item("Return to Combined Menu", 11))
        
        console.print(Panel(menu_table, border_style=b_color, box=box.HEAVY))
        
        choice = Prompt.ask(f"[bold {b_color}]{to_fancy('ENTER 𝐂𝐎𝐌𝐌𝐀𝐍𝐃 >')} [/]")
        
        if choice == "1": 
            mini_full_flow()
        elif choice == "2": 
            mini_run_hit_loot_tool()
            Prompt.ask(f"\n[bold {b_color}]{to_fancy('Press Enter to continue...')}[/bold {b_color}]")
        elif choice == "3": 
            mini_run_auto_theme()
        elif choice == "0": 
            break
        else:
            console.print("[red]❌ Invalid! Enter 0, 1, 2, or 3[/red]")
            time.sleep(0.0)

def zsdic_build_safe_pattern(ascii_bytes: bytes):
    return re.compile(rb"(?<![0-9])" + re.escape(ascii_bytes) + rb"(?![0-9])")

def zsdic_pad_pattern(src: bytes, target_len: int) -> bytes:
    cur = bytearray(src)
    to_insert = target_len - len(cur)
    idx = cur.find(0x00)
    if idx < 0:
        cur.extend(b"\x00" * to_insert)
    else:
        for _ in range(to_insert): cur.insert(idx, 0x00)
    return bytes(cur)

def zsdic_truncate_pattern(src: bytes, target_len: int) -> bytes:
    cur = bytearray(src)
    to_remove = len(cur) - target_len
    while to_remove > 0:
        idx = cur.find(0x00)
        if idx < 0: break
        del cur[idx]
        to_remove -= 1
    if to_remove > 0: del cur[-to_remove:]
    return bytes(cur)

def zsdic_iter_files(root_dir: str):
    for r, _, files in os.walk(root_dir):
        for fn in files:
            abs_path = os.path.join(r, fn)
            if os.path.isfile(abs_path):
                yield abs_path, os.path.relpath(abs_path, root_dir)

def zsdic_parse_id_pairs(path: str):
    pairs = []
    with open(path, encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.strip()
            if not line or line.startswith(("#", "//", ";")): continue
            parts = [p for p in re.split(r"[,\s]+", line) if p]
            if len(parts) >= 2: pairs.append((parts[0].strip(), parts[1].strip()))
    return pairs

def zsdic_op_regex(pat: bytes):
    return re.compile(rb"(?<![0-9])" + re.escape(pat) + rb"(?![0-9])")

def zsdic_load_null_id_set(null_txt_path: str) -> set[str]:
    ids = set()
    if not os.path.isfile(null_txt_path): return ids
    with open(null_txt_path, encoding="utf-8", errors="ignore") as f:
        for line in f:
            for m in re.finditer(r"\b(\d{3,})\b", line): ids.add(m.group(1))
    return ids

def zsdic_load_swap_offsets(path: str):
    if not os.path.isfile(path): return None
    out = {}
    current_file = None
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.strip()
            if not line: continue
            if line.startswith("FILE|"):
                current_file = line.split("|", 1)[1]
                out.setdefault(current_file, [])
            elif line.startswith("OFFSETS|") and current_file is not None:
                rest = line.split("|", 1)[1].strip()
                if rest:
                    parts = [p.strip() for p in rest.split(",") if p.strip().isdigit()]
                    out[current_file].extend(int(p) for p in parts)
    for k in list(out.keys()):
        out[k] = sorted(set(out[k]))
    return out

def zsdic_write_swap_offsets(path: str, offsets_map: dict):
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write("=== SWAP OFFSETS LOG ===\nGenerated by Mod Skin.\n\n")
            for rel in sorted(offsets_map.keys()):
                offs = sorted(set(offsets_map[rel]))
                f.write(f"FILE|{rel}\nOFFSETS|" + ",".join(str(x) for x in offs) + "\n\n")
    except Exception as e:
        zsdic_console.print(f"[yellow]⚠ Failed writing {path}: {e}[/]")

def zsdic_nearest_distance(pos: int, sorted_offsets: list[int]) -> int:
    i = bisect.bisect_left(sorted_offsets, pos)
    best = 10**18
    if i < len(sorted_offsets): best = min(best, abs(sorted_offsets[i] - pos))
    if i > 0: best = min(best, abs(sorted_offsets[i - 1] - pos))
    return best

def zsdic_find_ascii_id_candidates(orig_bytes: bytes, swap_offsets: list[int], null_id_set: set[str], mod_ids: set[str]):
    candidates = []
    if not swap_offsets: return candidates
    swap_offsets = sorted(swap_offsets)
    for m in zsdic_ID_ASCII_RE.finditer(orig_bytes):
        start, end = m.start(), m.end()
        if end + 5 > len(orig_bytes): continue
        id_str = orig_bytes[start:end].decode("ascii", errors="ignore")
        if not id_str or id_str in mod_ids or id_str.startswith("40") or id_str not in null_id_set: continue
        longhex = orig_bytes[start:end + 5]
        dist = zsdic_nearest_distance(start, swap_offsets)
        candidates.append((dist, start, id_str, longhex))
    return candidates

def zsdic_find_utf16le_id_candidates(orig_bytes: bytes, swap_offsets: list[int], null_id_set: set[str], mod_ids: set[str]):
    candidates = []
    if not swap_offsets: return candidates
    swap_offsets = sorted(swap_offsets)
    for m in zsdic_ID_UTF16LE_RE.finditer(orig_bytes):
        start, end = m.start(), m.end()
        if end + 5 > len(orig_bytes): continue
        id_str = orig_bytes[start:end][0::2].decode("ascii", errors="ignore")
        if not id_str or len(id_str) < 3 or id_str in mod_ids or id_str.startswith("40") or id_str not in null_id_set: continue
        longhex = orig_bytes[start:end + 5]
        dist = zsdic_nearest_distance(start, swap_offsets)
        candidates.append((dist, start, id_str, longhex))
    return candidates

def zsdic_apply_nulling_nearest(orig_bytes: bytes, swap_offsets: list[int], null_id_set: set[str], mod_ids: set[str], max_nulls: int):
    if not swap_offsets: return orig_bytes, []
    candidates = zsdic_find_ascii_id_candidates(orig_bytes, swap_offsets, null_id_set, mod_ids)
    if zsdic_ENABLE_UTF16LE_ID_SCAN: candidates += zsdic_find_utf16le_id_candidates(orig_bytes, swap_offsets, null_id_set, mod_ids)
    if not candidates: return orig_bytes, []
    candidates.sort(key=lambda x: (x[0], x[1]))
    data = bytearray(orig_bytes)
    nulled = []; used_spans = []

    def overlaps(a0: int, a1: int) -> bool:
        return any(not (a1 <= b0 or a0 >= b1) for b0, b1 in used_spans)

    for dist, start, id_str, longhex in candidates:
        if len(nulled) >= max_nulls: break
        end = start + len(longhex)
        if end > len(data) or overlaps(start, end): continue
        before = data[start - 1:start] if start > 0 else None
        after = data[end:end + 1] if end < len(data) else None
        if (before and before in b"0123456789") or (after and after in b"0123456789"): continue
        data[start:end] = b"\x00" * (end - start)
        used_spans.append((start, end))
        nulled.append((start, id_str, longhex.hex(), dist))
    return bytes(data), nulled

def zsdic_find_ascii_global_candidates(orig_bytes: bytes, null_id_set: set[str], mod_ids: set[str]):
    candidates = []
    for m in zsdic_ID_ASCII_RE.finditer(orig_bytes):
        start, end = m.start(), m.end()
        if end + 5 > len(orig_bytes): continue
        id_str = orig_bytes[start:end].decode("ascii", errors="ignore")
        if not id_str or id_str in mod_ids or id_str.startswith("40") or id_str not in null_id_set: continue
        candidates.append((start, id_str, orig_bytes[start:end + 5]))
    return candidates

def zsdic_find_utf16le_global_candidates(orig_bytes: bytes, null_id_set: set[str], mod_ids: set[str]):
    candidates = []
    for m in zsdic_ID_UTF16LE_RE.finditer(orig_bytes):
        start, end = m.start(), m.end()
        if end + 5 > len(orig_bytes): continue
        id_str = orig_bytes[start:end][0::2].decode("ascii", errors="ignore")
        if not id_str or len(id_str) < 3 or id_str in mod_ids or id_str.startswith("40") or id_str not in null_id_set: continue
        candidates.append((start, id_str, orig_bytes[start:end + 5]))
    return candidates

def zsdic_apply_nulling_global(orig_bytes: bytes, null_id_set: set[str], mod_ids: set[str], max_nulls: int):
    candidates = zsdic_find_ascii_global_candidates(orig_bytes, null_id_set, mod_ids)
    if zsdic_ENABLE_UTF16LE_ID_SCAN: candidates += zsdic_find_utf16le_global_candidates(orig_bytes, null_id_set, mod_ids)
    if not candidates: return orig_bytes, []
    candidates.sort(key=lambda x: x[0])
    data = bytearray(orig_bytes); nulled = []; used_spans = []

    def overlaps(a0: int, a1: int) -> bool:
        return any(not (a1 <= b0 or a0 >= b1) for b0, b1 in used_spans)

    for start, id_str, longhex in candidates:
        if len(nulled) >= max_nulls: break
        end = start + len(longhex)
        if end > len(data) or overlaps(start, end): continue
        before = data[start - 1:start] if start > 0 else None
        after = data[end:end + 1] if end < len(data) else None
        if (before and before in b"0123456789") or (after and after in b"0123456789"): continue
        data[start:end] = b"\x00" * (end - start)
        used_spans.append((start, end))
        nulled.append((start, id_str, longhex.hex(), -1))
    return bytes(data), nulled

def zsdic_apply_nulling_even_parts(orig_bytes: bytes, null_id_set: set[str], mod_ids: set[str], max_nulls: int, part_size: int = 65536):
    if max_nulls < 1: return orig_bytes, []
    if part_size <= 0: part_size = 65536
    candidates = zsdic_find_ascii_global_candidates(orig_bytes, null_id_set, mod_ids)
    if zsdic_ENABLE_UTF16LE_ID_SCAN: candidates += zsdic_find_utf16le_global_candidates(orig_bytes, null_id_set, mod_ids)
    if not candidates: return orig_bytes, []
    candidates.sort(key=lambda x: x[0])
    
    file_len = len(orig_bytes)
    num_full = file_len // part_size
    remainder = file_len % part_size
    num_parts = num_full + (1 if remainder else 0)
    if num_parts <= 0: num_parts = 1

    buckets = [[] for _ in range(num_parts)]
    for start, id_str, longhex in candidates:
        part_idx = start // part_size
        if part_idx >= num_parts: part_idx = num_parts - 1
        buckets[part_idx].append((start, id_str, longhex))

    data = bytearray(orig_bytes)
    nulled = []; used_spans = []

    def overlaps(a0: int, a1: int) -> bool:
        return any(not (a1 <= b0 or a0 >= b1) for b0, b1 in used_spans)

    ptrs = [0] * num_parts
    progress_made = True
    while len(nulled) < max_nulls and progress_made:
        progress_made = False
        for part_idx in range(num_parts):
            if len(nulled) >= max_nulls: break
            bucket = buckets[part_idx]
            if not bucket: continue
            while ptrs[part_idx] < len(bucket) and len(nulled) < max_nulls:
                start, id_str, longhex = bucket[ptrs[part_idx]]
                ptrs[part_idx] += 1
                end = start + len(longhex)
                if end > len(data) or overlaps(start, end): continue
                before = data[start - 1:start] if start > 0 else None
                after = data[end:end + 1] if end < len(data) else None
                if (before and before in b"0123456789") or (after and after in b"0123456789"): continue
                data[start:end] = b"\x00" * (end - start)
                used_spans.append((start, end))
                nulled.append((start, id_str, longhex.hex(), -2))
                progress_made = True
                break
    return bytes(data), nulled

def zsdic_get_pair_ops(pairs, cache):
    pair_ops = {}
    for id1, id2 in pairs:
        a1, a2 = id1.encode(), id2.encode()
        p1, p2 = zsdic_build_safe_pattern(a1), zsdic_build_safe_pattern(a2)
        pos1 = pos2 = None
        d1 = d2 = b""
        for data in cache.values():
            if pos1 is None and (m := p1.search(data)): pos1, d1 = m.start(), data
            if pos2 is None and (m := p2.search(data)): pos2, d2 = m.start(), data
            if pos1 is not None and pos2 is not None: break
        if pos1 is None or pos2 is None: continue
        lh1 = a1 + d1[pos1 + len(a1): pos1 + len(a1) + 5]
        lh2 = a2 + d2[pos2 + len(a2): pos2 + len(a2) + 5]
        digit_len_diff = abs(len(a1) - len(a2))
        ops = []
        if digit_len_diff <= 1:
            if len(lh1) == len(lh2):
                mode = "TWO-WAY"
                ops.append({"from": lh1, "to": lh2, "rx": zsdic_op_regex(lh1)})
                ops.append({"from": lh2, "to": lh1, "rx": zsdic_op_regex(lh2)})
            elif len(lh1) > len(lh2):
                mode = "TWO-WAY(ADJUSTED)"
                ops.append({"from": lh1, "to": zsdic_pad_pattern(lh2, len(lh1)), "rx": zsdic_op_regex(lh1)})
                ops.append({"from": lh2, "to": zsdic_truncate_pattern(lh1, len(lh2)), "rx": zsdic_op_regex(lh2)})
            else:
                mode = "TWO-WAY(ADJUSTED)"
                ops.append({"from": lh2, "to": zsdic_pad_pattern(lh1, len(lh2)), "rx": zsdic_op_regex(lh2)})
                ops.append({"from": lh1, "to": zsdic_truncate_pattern(lh2, len(lh1)), "rx": zsdic_op_regex(lh1)})
        else:
            shorter_lh, longer_lh = (lh1, lh2) if len(a1) < len(a2) else (lh2, lh1)
            src, dst = longer_lh, shorter_lh
            if len(dst) < len(src): dst = zsdic_pad_pattern(dst, len(src))
            elif len(dst) > len(src): dst = zsdic_truncate_pattern(dst, len(src))
            mode = "ONE-WAY(PADDED)"
            ops.append({"from": src, "to": dst, "rx": zsdic_op_regex(src)})
        pair_ops[(id1, id2)] = {"mode": mode, "ops": ops, "lhs": lh1, "rhs": lh2}
    return pair_ops

import os
import shutil
import time
from rich import box
from rich.panel import Panel
from rich.table import Table
from rich.live import Live

def zsdic_mod_skin_flow(game: str):
    mini_display_tool_name()
    
    zsdic_console.print(
        Panel(
            f"[bold bright_cyan]⚡ ZSDIC PRO SKIN ENGINE ⚡[/]\n\n"
            f"[bold blue]M O D   S K I N   &   A U T O   S I Z E   F I X E R[/]\n"
            f"[dim cyan]──────────────────────────────────────────────[/]\n"
            f"[bold white]Target Game Profile : [bold {get_banner_color()}]{game.upper()}[/bold {get_banner_color()}][/bold white]",
            expand=True,
            border_style="bright_blue",
            box=box.HEAVY,
            padding=(1, 2),
            title="[bold black on bright_blue] SYSTEM INITIALIZED [/]",
            title_align="center"
        )
    )
    
    game_base_dir = zsdic_GAME_DIRS[game]
    modskin_path, outfits_path = zsdic_MODSKIN_TXT, zsdic_OUTFITS_TXT
    output_dir = os.path.join(game_base_dir, zsdic_OUTPUT_DIR_NAME)
    edited_dir = os.path.join(game_base_dir, zsdic_EDITED_DIR_NAME)
    size_dir = os.path.join(game_base_dir, zsdic_SIZE_DIR_NAME) 
    swap_offsets_path = zsdic_SWAP_OFFSETS_TXT
    
    pairs_modskin = zsdic_parse_id_pairs(modskin_path) if os.path.isfile(modskin_path) else []
    pairs_outfits = zsdic_parse_id_pairs(outfits_path) if os.path.isfile(outfits_path) else []
    
    if not pairs_modskin and not pairs_outfits:
        zsdic_console.print(Panel(
            f"[bold bright_yellow]⚠ {to_fancy('Warning: No valid ID pairs configuration found!')}[/]",
            border_style="yellow", box=box.ROUNDED, expand=True
        ))
        time.sleep(1)
        return
    
    all_files = list(zsdic_iter_files(output_dir))
    if not all_files:
        zsdic_console.print(Panel(f"[bold bright_red]✖ No asset files detected in directory:\n{output_dir}[/]", border_style="red", expand=True))
        return
    
    cache, rel_map = {}, {}
    for abs_path, rel_path in all_files:
        try:
            cache[abs_path] = open(abs_path, "rb").read()
            rel_map[abs_path] = rel_path
        except:
            _ = False
            
    pair_ops_modskin = zsdic_get_pair_ops(pairs_modskin, cache) if pairs_modskin else {}
    pair_ops_outfits = zsdic_get_pair_ops(pairs_outfits, cache) if pairs_outfits else {}
    
    all_rxs = []
    for pinfo in pair_ops_modskin.values(): all_rxs.extend(op["rx"] for op in pinfo["ops"])
    for pinfo in pair_ops_outfits.values(): all_rxs.extend(op["rx"] for op in pinfo["ops"])
    
    valid_files = [p for p, data in cache.items() if any(rx.search(data) for rx in all_rxs)]
    if not valid_files:
        zsdic_console.print(Panel("[bold bright_red]✖ Zero matching pattern signatures found in cached assets. Process halted.[/]", border_style="red", expand=True))
        return
    
    if os.path.isdir(edited_dir): shutil.rmtree(edited_dir)
    os.makedirs(edited_dir, exist_ok=True)
    
    file_changes, swap_offsets_map = {}, {}
    null_id_set = zsdic_load_null_id_set(zsdic_NULL_TXT)
    mod_ids = set()
    total_pairs = len(pairs_modskin) + len(pairs_outfits)
    auto_max_nulls = total_pairs * 3 if total_pairs < 500 else total_pairs * 2
    
    for a, b in pairs_modskin + pairs_outfits:
        if a.isdigit(): mod_ids.add(a)
        if b.isdigit(): mod_ids.add(b)

    zsdic_OUTFITS_FILES = {"AvatarSuitsTable.uasset", "GoldClothBattleEffect.uasset"}

    def get_progress_table(file_logs):
        table = Table(
            title= f"[bold black on {get_banner_color()}] 🟢 REPSHMET & SIZE-FIX LIVE ENGINE 🟢 [/]",
            border_style=get_banner_color(),
            box=box.HEAVY,
            expand=True,
            show_lines=True
        )
        table.add_column("📁 TARGET ASSET FILE", style=f"bold {get_banner_color()}", header_style=f"bold black on {get_banner_color()}", ratio=2)
        table.add_column("⚡ PIPELINE STATUS", style="bold", header_style=f"bold black on {get_banner_color()}", ratio=1, justify="center")
        for fname, status in file_logs:
            table.add_row(fname, status)
        return table

    file_logs = []
    success_count = 0
    
    with Live(get_progress_table(file_logs), refresh_per_second=15, console=zsdic_console) as live:
        for src in sorted(valid_files):
            rel = rel_map.get(src, os.path.basename(src))
            short_name = rel if len(rel) < 35 else "..." + rel[-32:]
            
            file_logs.append([f"[bold white]{short_name}[/]", "[blink bold bright_yellow]⏳ PATCHING...[/]"])
            if len(file_logs) > 8: file_logs.pop(0)
            live.update(get_progress_table(file_logs))
            
            edited_path = os.path.join(edited_dir, rel)
            os.makedirs(os.path.dirname(edited_path), exist_ok=True)
            
            try:
                shutil.copy2(src, edited_path)
                orig = open(edited_path, "rb").read()
            except Exception as e:
                file_logs[-1][1] = "[bold bright_red]✖ COPY ERROR[/]"
                live.update(get_progress_table(file_logs))
                continue
            
            new = bytearray(orig)
            changed = False
            active_pair_ops = pair_ops_outfits if os.path.basename(rel) in zsdic_OUTFITS_FILES else pair_ops_modskin
            
            for pair, pinfo in active_pair_ops.items():
                for op in pinfo["ops"]:
                    matches = list(op["rx"].finditer(orig))
                    if not matches: continue
                    frm, to = op["from"], op["to"]
                    for m in matches:
                        start = m.start()
                        new[start: start + len(frm)] = to
                        swap_offsets_map.setdefault(rel, set()).add(start)
                        changed = True
                        
            if changed:
                offsets = list(swap_offsets_map.get(rel, set()))
                if offsets:
                    new_bytes, _ = zsdic_apply_nulling_nearest(bytes(new), offsets, null_id_set, mod_ids, auto_max_nulls)
                else:
                    new_bytes, _ = zsdic_apply_nulling_global(bytes(new), null_id_set, mod_ids, auto_max_nulls)
                new = bytearray(new_bytes)

            if changed and new != orig:
                try:
                    with open(edited_path, "wb") as f: f.write(new)
                    size_path = os.path.join(size_dir, rel)
                    os.makedirs(os.path.dirname(size_path), exist_ok=True)
                    with open(size_path, "wb") as f: f.write(new)
                except: _ = False
                
                file_changes.setdefault(rel, active_pair_ops)
                success_count += 1

            file_logs[-1][1] = "[bold {get_banner_color()}]✔ SUCCESS[/]"
            live.update(get_progress_table(file_logs))
            
    zsdic_console.print(Panel(
        f"[bold {get_banner_color()}]✔ REPSHMET & SIZE-FIX PIPELINE EXECUTED SUCCESSFULLY![/]\n\n"
        f"  [dim white]• Total Asset Files Evaluated :[/dim white] [bold {get_banner_color()}]{len(valid_files)}[/]\n"
        f"  [dim white]• Successfully Patched & Fixed :[/dim white] [bold {get_banner_color()}]{success_count}[/]\n"
        f"  [dim white]• Dynamic Null Allocation    :[/dim white] [bold bright_yellow]{auto_max_nulls} nulls/file[/]", 
        border_style=get_banner_color(), 
        box=box.HEAVY,
        expand=True,
        title= f"[bold black on {get_banner_color()}] 📊 SESSION EXECUTION SUMMARY [/]",
        padding=(1, 2)
    ))
    
    if not file_changes: return
    
    try:
        with open(zsdic_CHANGELOG_TXT, "w", encoding="utf-8") as f:
            f.write("🌟 ZSDIC MOD SKIN CHANGELOG 🌟\n==============================\n\n")
            for rel_file, pairs_info in file_changes.items():
                f.write(f"📁 FILE: {rel_file}\n")
                for pair, pinfo in pairs_info.items():
                    f.write(f"  🔄 PAIR: {pair[0]} -> {pair[1]} ({pinfo['mode']})\n")
                    for op in pinfo["ops"]:
                        frm_hex = op["from"].hex().upper()
                        to_hex = op["to"].hex().upper()
                        f.write(f"     - Replaced successfully\n       FROM: {frm_hex}\n       TO  : {to_hex}\n")
                f.write("==============================\n\n")
    except Exception as e:
        zsdic_console.print(f"[red]Changelog Error: {e}[/red]")

    zsdic_write_swap_offsets(swap_offsets_path, swap_offsets_map)
    
    zsdic_console.print(
        Panel(
            f"[bold {get_banner_color()}]✨ {to_fancy('All Operations Finished! Output files secured successfully.')} ✨[/]", 
            expand=True, 
            border_style=get_banner_color(), 
            box=box.HEAVY
        )
    )

def zsdic_repack_size_fix():
    mini_display_tool_name()
    zsdic_console.print(Panel(f"[bold bright_cyan]🔩 {to_fancy('Size-Fix Initialized')}[/]", expand=False, border_style="cyan"))
    edited_dir = os.path.join(zsdic_GAME_DIRS["BGMI"], zsdic_EDITED_DIR_NAME)
    size_dir = os.path.join(zsdic_GAME_DIRS["BGMI"], zsdic_SIZE_DIR_NAME)
    swap_offsets_path = zsdic_SWAP_OFFSETS_TXT
    
    if not os.path.isdir(edited_dir):
        zsdic_console.print(f"[red]✖ {to_fancy('Edited directory not found:')} {edited_dir}[/]")
        return
        
    swap_offsets = zsdic_load_swap_offsets(swap_offsets_path)
    if not swap_offsets:
        zsdic_console.print(f"[yellow]⚠ {zsdic_SWAP_OFFSETS_TXT} missing/empty. Will use GLOBAL nulling for files without offsets.[/]")
        swap_offsets = {}

    b_color = get_banner_color()
    max_nulls_str = Prompt.ask(f"[bold {b_color}]{to_fancy('Max nulls per file')}[/] (default {zsdic_DEFAULT_MAX_NULLS})", default=str(zsdic_DEFAULT_MAX_NULLS))
    try:
        max_nulls = int(max_nulls_str)
        if max_nulls < 1: max_nulls = zsdic_DEFAULT_MAX_NULLS
    except Exception:
        max_nulls = zsdic_DEFAULT_MAX_NULLS

    zsdic_console.print("\n[bold yellow]Size Fix Mode:[/]")
    zsdic_console.print("  [bold cyan]1)[/] Null Near To Modification  [dim](Nearest/Global)[/dim]")
    zsdic_console.print("  [bold cyan]2)[/] Null Evenly  [dim](64KB parts distribution)[/dim]")
    size_fix_mode = Prompt.ask(f"[bold {b_color}]{to_fancy('Select mode')}[/]", choices=["1", "2"], default="1")

    null_id_set = zsdic_load_null_id_set(zsdic_NULL_TXT)
    mod_ids = set()
    for path in [zsdic_MODSKIN_TXT, zsdic_OUTFITS_TXT]:
        if os.path.isfile(path):
            for a, b in zsdic_parse_id_pairs(path):
                if a.isdigit(): mod_ids.add(a)
                if b.isdigit(): mod_ids.add(b)

    if os.path.isdir(size_dir): shutil.rmtree(size_dir)
    os.makedirs(size_dir, exist_ok=True)
    files_to_process = list(zsdic_iter_files(edited_dir))
    if not files_to_process: return

    nulled_info = {}
    progress = Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), BarColumn(), TextColumn("[progress.percentage]{task.percentage:>3.0f}%"))
    with Live(progress, refresh_per_second=10) as live:
        task = progress.add_task(f"[cyan]{to_fancy('Nulling... ')}", total=len(files_to_process))
        for abs_path, rel_path in files_to_process:
            progress.update(task, advance=1, description=f"[cyan]{to_fancy('Processing')} {rel_path}[/]")
            try: orig_bytes = open(abs_path, "rb").read()
            except: continue
            
            offsets = swap_offsets.get(rel_path, []) if swap_offsets else []
            if size_fix_mode == "1":
                if offsets:
                    mode_used = "NEAREST"
                    new_bytes, entries = zsdic_apply_nulling_nearest(orig_bytes, offsets, null_id_set, mod_ids, max_nulls)
                else:
                    mode_used = "GLOBAL"
                    new_bytes, entries = zsdic_apply_nulling_global(orig_bytes, null_id_set, mod_ids, max_nulls)
            else:
                mode_used = "EVEN_PARTS"
                new_bytes, entries = zsdic_apply_nulling_even_parts(orig_bytes, null_id_set, mod_ids, max_nulls, 65536)

            out_path = os.path.join(size_dir, rel_path)
            os.makedirs(os.path.dirname(out_path), exist_ok=True)
            with open(out_path, "wb") as f: f.write(new_bytes)
            nulled_info[rel_path] = {"mode": mode_used, "entries": entries}

    try:
        with open(os.path.join(size_dir, zsdic_NULLED_LOG_TXT), "w", encoding="utf-8") as nf:
            nf.write("=== NULLED LOG (NEAREST / GLOBAL / EVEN PARTS) ===\n")
            for rel_path in sorted(nulled_info.keys()):
                info = nulled_info[rel_path]
                entries = info.get("entries", [])
                nf.write(f"{rel_path}:\n  Mode: {info.get('mode', 'UNKNOWN')}\n")
                if not entries: nf.write("  (no nulls)\n\n"); continue
                for pos, id_str, longhex_hex, dist in entries:
                    dist_str = "[global]" if dist == -1 else ("[even]" if dist == -2 else f"[dist {dist}]")
                    nf.write(f"  [pos {pos}] {dist_str} ID {id_str} -> nulled longhex {longhex_hex}\n")
                nf.write("\n")
    except Exception: _ = False
    zsdic_console.print(Panel(f"[bold green]✨ {to_fancy('Size-fix complete!')}[/]", expand=False, border_style="green", box=box.ROUNDED))

def zsdic_main_menu():
    while True:
        mini_display_tool_name()
        
        b_color = get_banner_color()
        menu_table = Table(show_header=True, header_style=f"bold black on {b_color}", 
                           box=box.DOUBLE_EDGE, title=f"[reverse]  👻 {to_fancy('ZSDIC MENU')} 👻  [/]", 
                           border_style=b_color, expand=True)
        if CURRENT_SESSION_COLOR == "rainbow":
            menu_table.add_column(rainbow_text("𝐎𝐏𝐓"), justify="center", width=4)
            menu_table.add_column(rainbow_text("𝐂𝐎𝐌𝐌𝐀𝐍𝐃"))
            menu_table.add_column(rainbow_text("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍"))
        else:
            menu_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
            menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
            menu_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")

        menu_table.add_row(menu_item("1", 0), menu_item("MOD SKIN", 1), menu_item("Advanced Mod Skin", 5))
        menu_table.add_row(menu_item("0", 2), menu_item("BACK", 3), menu_item("Return to Menu", 7))

        console.print(Panel(menu_table, border_style=b_color, box=box.HEAVY))
        
        choice = Prompt.ask(f"[bold {b_color}]{to_fancy('ENTER CHOICE')} (0-1) ➔ [/]")
        
        if choice == "1":
            global game_key
            zsdic_mod_skin_flow(game_key)
            Prompt.ask(f"\n[bold white]{to_fancy('Press Enter to return...')}[/bold white]")
        elif choice == "0": 
            break
        else:
            console.print("[red]❌ Invalid! Enter 0 or 1[/red]")
            time.sleep(1)

def copy_all_outputs_to_final():
    console.print(Panel(
        "[bold {get_banner_color()}]🚀 ORGANIZING ALL FILES INTO FINAL FOLDER...[/]",
        border_style=get_banner_color(), box=box.HEAVY
    ))
    
    csv_target = os.path.join(FINAL_DIR, "ShadowTrackerExtra", "Content", "MultiRegion", "Content", "IN", "CSV")
    root_target = FINAL_DIR 
    os.makedirs(csv_target, exist_ok=True)
    os.makedirs(root_target, exist_ok=True)

    size_dir = os.path.join(zsdic_GAME_DIRS["BGMI"], zsdic_SIZE_DIR_NAME)
    stand_posh_output = os.path.join(BASE_DIR, "STAND_POSH", "OUTPUT")

    sources = [
        ("MINI OUTPUT", mini_OUTPUT_DIR, csv_target),
        ("ZSDIC SIZE OUTPUT", size_dir, csv_target),
        ("HIT EFFECT OUTPUT", mini_HIT_MODIFIED, csv_target),      
        ("LOOTCRATES OUTPUT", mini_LOOT_MODIFIED, csv_target),     
        ("AUTO THEME RESULT", mini_AUTO_THEME_RESULT, root_target),
        ("STAND POSH OUTPUT", stand_posh_output, root_target) 
    ]
    
    log_data = []

    def get_sync_table():
        table = Table(title= f"[bold black on {get_banner_color()}] ⚙ FINAL SYNC ENGINE ⚙ [/]",
                      border_style=get_banner_color(), box=box.HEAVY, expand=True)
        table.add_column("SOURCE", style="bold cyan")
        table.add_column("STATUS", style="bold white")
        for src_name, status in log_data:
            table.add_row(src_name, status)
        return Panel(table, border_style=get_banner_color(), box=box.HEAVY)

    copied_count = 0
    
    with Live(get_sync_table(), refresh_per_second=15, console=console) as live:
        for source_name, source_path, dest_base in sources:
            if not os.path.exists(source_path):
                log_data.append([source_name, "[dim yellow]SKIP: Missing[/]"])
                live.update(get_sync_table())
                continue
            
            log_data.append([source_name, "[blink bold yellow]COPYING...[/]"])
            live.update(get_sync_table())
            
            for root, dirs, files in os.walk(source_path):
                rel_path = os.path.relpath(root, source_path)
                dest_dir = dest_base if rel_path == '.' else os.path.join(dest_base, rel_path)
                os.makedirs(dest_dir, exist_ok=True)
                for file in files:
                    try:
                        shutil.copy2(os.path.join(root, file), os.path.join(dest_dir, file))
                        copied_count += 1
                    except: _ = False
            
            log_data[-1][1] = "[bold green]✔ DONE[/]"
            live.update(get_sync_table())

    console.print(Panel(
        f"[bold {get_banner_color()}]✅ SYNC COMPLETE![/]\n"
        f"[bold bright_blue]Total files/folders combined:[/] [white]{copied_count}[/]\n"
        f"[bold bright_blue]Check FINAL folder for output.[/]",
        border_style=get_banner_color(), box=box.HEAVY
    ))

def run_stand_posh():
    console.clear()
    print_banner_and_header()
    b_color = get_banner_color()
    
    STAND_POSH_BASE = os.path.join(BASE_DIR, "STAND_POSH")
    sp_INPUT = os.path.join(STAND_POSH_BASE, "INPUT")
    sp_OUTPUT = os.path.join(STAND_POSH_BASE, "OUTPUT")
    sp_DUMP = os.path.join(STAND_POSH_BASE, "dump.txt")
    sp_MODSKIN = os.path.join(STAND_POSH_BASE, "modskin.txt")
    sp_NULL = os.path.join(STAND_POSH_BASE, "null.txt")
    
    os.makedirs(sp_INPUT, exist_ok=True)
    os.makedirs(sp_OUTPUT, exist_ok=True)
    for f in [sp_DUMP, sp_MODSKIN, sp_NULL]:
        if not os.path.exists(f):
            with open(f, 'w', encoding='utf-8-sig') as file:
                file.write("")

    def hex_to_bytes(hex_str):
        clean_hex = re.sub(r'[^0-9a-fA-F]', '', hex_str)
        return bytes.fromhex(clean_hex)

    id_map = {}
    id_name_map = {}
    if os.path.exists(sp_DUMP):
        with console.status(f"[bold {b_color}]Loading database from dump.txt...[/]", spinner="dots"):
            with open(sp_DUMP, 'r', encoding='utf-8-sig') as f:
                for line in f:
                    parts = [p.strip() for p in line.split('|')]
                    if len(parts) >= 2:
                        skin_id = parts[0]
                        hex_val = parts[1]
                        name = parts[2] if len(parts) > 2 else "Unknown"
                        try:
                            id_map[skin_id] = hex_to_bytes(hex_val)
                            id_name_map[skin_id] = name
                        except ValueError:
                            continue
        console.print(f"[bold {get_banner_color()}]✅ [!] Loaded {len(id_map)} IDs from dump.txt[/]")

    replacements = []
    if os.path.exists(sp_MODSKIN):
        with open(sp_MODSKIN, 'r', encoding='utf-8-sig') as f:
            for line in f:
                parts = re.split(r'[,\s]+', line.strip())
                if len(parts) >= 2:
                    val1 = parts[0]
                    val2 = parts[1]
                    
                    hex1_data = id_map.get(val1, None)
                    if hex1_data is None: 
                        try: hex1_data = hex_to_bytes(val1)
                        except ValueError: continue

                    hex2_target = id_map.get(val2, None)
                    name = id_name_map.get(val2, val2)
                    if hex2_target is None: 
                        try: hex2_target = hex_to_bytes(val2)
                        except ValueError: continue
                    
                    replacements.append({
                        'target': hex2_target,
                        'mod': hex1_data,
                        'name': name,
                        'raw_target': val2,
                        'raw_mod': val1
                    })

    null_targets = []
    if os.path.exists(sp_NULL):
        with open(sp_NULL, 'r', encoding='utf-8-sig') as f:
            for line in f:
                parts = [p.strip() for p in line.split('|')]
                if len(parts) >= 2:
                    try:
                        target_hex = hex_to_bytes(parts[1])
                        null_targets.append((target_hex, b'\x00' * len(target_hex)))
                    except ValueError:
                        continue

    stats_text = (
        f"[bold cyan]▸[/] [bold white]Mod Skins:[/bold white] [bold {get_banner_color()}]{len(replacements)}[/bold {get_banner_color()}] found\n"
        f"[bold cyan]▸[/] [bold white]Size Fix:[/bold white]  [bold {get_banner_color()}]{len(null_targets)}[/bold {get_banner_color()}] available"
    )
    console.print(Panel(stats_text, title=f"[bold black on {b_color}] 📊 DATABASE STATS [/]", border_style=b_color, box=box.HEAVY))
    
    do_null = False
    null_limit = -1

    menu_table = Table(show_header=True, header_style=f"bold black on {b_color}", 
                       box=box.DOUBLE_EDGE, title=f"[reverse]  🧍 HEX MODDING TOOL v2.0 (STAND POSH) 🧍  [/]", 
                       border_style=b_color, expand=True)
    menu_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
    menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
    menu_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")
    
    menu_table.add_row(menu_item("1", 0), menu_item("APPLY MODS ONLY", 1), menu_item("Only replace Mod Skins", 5))
    menu_table.add_row(menu_item("2", 2), menu_item("APPLY MODS + SIZE FIX", 3), menu_item("Replace Skins & Fix Size (Nulling)", 7))
    menu_table.add_row("0", f"[red]{to_fancy('BACK')}[/red]", to_fancy("Return to Menu"))
    
    console.print(Panel(menu_table, border_style=b_color, box=box.HEAVY))

    choice = Prompt.ask(f"[bold {b_color}]{to_fancy('Select Option')}[/bold {b_color}]", choices=["0", "1", "2"])
    
    if choice == '0':
        return
    elif choice == '2':
        limit_input = Prompt.ask(f"[bold yellow]Enter Max Null limit (Enter for ALL)[/bold yellow]", default="ALL").strip()
        do_null = True
        if limit_input.isdigit():
            null_limit = int(limit_input)

    if os.path.exists(sp_OUTPUT):
        shutil.rmtree(sp_OUTPUT)
    shutil.copytree(sp_INPUT, sp_OUTPUT)
    
    console.print(f"\n[bold yellow][*] Processing files...[/bold yellow]")
    
    total_modded = 0
    total_nulled = 0
    modified_files = set()
    changelog = []

    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), BarColumn(), TextColumn("[progress.percentage]{task.percentage:>3.0f}%"), console=console) as progress:
        files_list = []
        for root, _, files in os.walk(sp_OUTPUT):
            for filename in files:
                files_list.append((root, filename))
                
        task = progress.add_task(f"[bold cyan]Applying Stand Posh...[/]", total=len(files_list))

        for root, filename in files_list:
            file_path = os.path.join(root, filename)
            with open(file_path, 'rb') as f:
                data = f.read()

            new_data = data

            for rep in replacements:
                if rep['target'] in new_data:
                    count = new_data.count(rep['target'])
                    new_data = new_data.replace(rep['target'], rep['mod'])
                    total_modded += count
                    modified_files.add(filename)
                    changelog.append(f"{rep['name']} ({rep['raw_target']} → {rep['raw_mod']})")

            if do_null:
                for target, nulls in null_targets:
                    if null_limit != -1 and total_nulled >= null_limit:
                        break
                    if target in new_data:
                        count = new_data.count(target)
                        if null_limit != -1 and total_nulled + count > null_limit:
                            count = null_limit - total_nulled
                        new_data = new_data.replace(target, nulls, count)
                        total_nulled += count
                        modified_files.add(filename)

            if new_data != data:
                with open(file_path, 'wb') as f:
                    f.write(new_data)
                progress.console.print(f" [bold green]✔[/bold green] {filename}")
                
            progress.advance(task)

    summary_text = f"[bold cyan]Files Modified:[/bold cyan] [bold white]{len(modified_files)}[/bold white]\n"
    
    if changelog:
        summary_text += f"\n[bold bright_blue]CHANGELOG:[/bold bright_blue]\n"
        logged = set()
        for entry in changelog:
            if entry not in logged:
                summary_text += f"  [bold green]+[/bold green] {entry}\n"
                logged.add(entry)

    if do_null:
        summary_text += f"\n[bold bright_blue]SIZE FIX:[/bold bright_blue]\n"
        summary_text += f"  [bold red]x[/bold red] Total Nulls: {total_nulled}\n"

    console.print("\n")
    console.print(Panel(summary_text, title=f"[bold black on {b_color}] 📝 SUMMARY REPORT [/]", border_style=b_color, box=box.HEAVY))
    
    console.print(f"[bold {get_banner_color()}]✅ SUCCESS: Modding Complete![/bold {get_banner_color()}]")
    Prompt.ask("\n[bold white]Press Enter to return...[/bold white]", default="")
    
@security_guard
def run_combined_modding_tool():
    console.clear()
    print_banner_and_header()
    print_user_profile()
    
    needs_download = smart_check_and_delete_skin_tool()
    
    if needs_download:
        console.print(Panel(
            "[bold cyan]⏳ Loading SKIN_TOOL...[/]",
            title="[bold black on bright_cyan] 📦 [/]",
            border_style="bright_cyan",
            box=box.HEAVY
        ))
        
        download_result = download_skin_tool()
        
        if not download_result:
            console.print(Panel(
                "[bold red]❌ Download failed![/]\n"
                "[yellow]Please check your internet.[/]",
                title="[bold red] ⚠️ ERROR ⚠️ [/]",
                border_style="red",
                box=box.HEAVY
            ))
            Prompt.ask("\n[bold cyan]Press Enter to continue...[/]", default="")
            return
    
    def select_game():
        console.clear()
        print_banner_and_header()
        print_user_profile()
        
        select_table = Table(show_header=True, header_style=f"bold black on {get_banner_color()}", 
                            box=box.DOUBLE_EDGE, title=f"[reverse]  🎮 SELECT GAME 🎮  [/]", 
                            border_style=get_banner_color(), expand=True)
        select_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
        select_table.add_column("GAME", style=f"bold {get_banner_color()}")
        select_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")
        
        select_table.add_row("1", "BGMI_SKIN", "Mod BGMI Skins")
        select_table.add_row("2", "PUBG_SKIN", "Mod PUBG Skins")
        select_table.add_row("0", "[red]BACK[/red]", "Return to Main Menu")
        
        console.print(Panel(select_table, border_style=get_banner_color(), box=box.HEAVY))
        choice = Prompt.ask(f"[bold {get_banner_color()}]SELECT (1/2/0) ➔ [/]")
        return choice
    
    global mini_BASE_DIR, mini_MINI_ICON_DIR, mini_INPUT_DIR, mini_OUTPUT_DIR
    global mini_TXTS_DIR, mini_MODSKIN_FILE, mini_CHANGELOG_PATH, mini_NULL_TXT_PATH
    global mini_NULLED_TXT_PATH, mini_ALL_TXT_PATH, mini_INDEX_FILE_PATH
    global mini_AUTO_THEME_BASE, mini_AUTO_THEME_FILES, mini_AUTO_THEME_RESULT
    global mini_AUTO_THEME_TXT, mini_LOBBY_FILE, mini_HIT_EFFECT_DIR, mini_LOOTCRATES_DIR
    global mini_HIT_ORIG, mini_HIT_MODIFIED, mini_LOOT_ORIG, mini_LOOT_MODIFIED
    global mini_HIT_TXT_PATH
    global zsdic_BASE_DIR, zsdic_GAME_BASE, zsdic_GAME_DIRS
    global zsdic_MODSKIN_TXT, zsdic_OUTFITS_TXT, zsdic_NULL_TXT
    global zsdic_CHANGELOG_TXT, zsdic_NULLED_LOG_TXT, zsdic_SWAP_OFFSETS_TXT
    global STAND_POSH_BASE, sp_INPUT, sp_OUTPUT, sp_DUMP, sp_MODSKIN, sp_NULL
    global FINAL_DIR, game_key
    
    BASE_DIR = os.path.join(BASE_DIR_NAME, "Skin-Tools")
    
    game_key = "BGMI"
    
    while True:
        game_choice = select_game()
        
        if game_choice == "0":
            return
        
        selected_game = "BGMI_SKIN" if game_choice == "1" else "PUBG_SKIN"
        GAME_BASE = os.path.join(BASE_DIR, selected_game)
        game_key = "BGMI" if selected_game == "BGMI_SKIN" else "PUBG"
        
        mini_BASE_DIR = os.path.join(GAME_BASE, "MINI")
        mini_MINI_ICON_DIR = os.path.join(mini_BASE_DIR, "MINI_ICON")
        mini_INPUT_DIR = os.path.join(mini_MINI_ICON_DIR, "INPUT")
        mini_OUTPUT_DIR = os.path.join(mini_MINI_ICON_DIR, "OUTPUT")
        mini_TXTS_DIR = os.path.join(mini_MINI_ICON_DIR, "TXTS")
        mini_MODSKIN_FILE = os.path.join(mini_BASE_DIR, "modskin.txt")
        mini_CHANGELOG_PATH = os.path.join(mini_BASE_DIR, "changelog.txt")
        mini_NULL_TXT_PATH = os.path.join(mini_TXTS_DIR, "null.txt")
        mini_NULLED_TXT_PATH = os.path.join(mini_BASE_DIR, "nulled.txt")
        mini_ALL_TXT_PATH = os.path.join(mini_TXTS_DIR, "ALL.txt")
        mini_INDEX_FILE_PATH = os.path.join(mini_TXTS_DIR, "index.txt")
        mini_AUTO_THEME_BASE = os.path.join(mini_BASE_DIR, "AUTO_THEME")
        mini_AUTO_THEME_FILES = os.path.join(mini_AUTO_THEME_BASE, "FILES")
        mini_AUTO_THEME_RESULT = os.path.join(mini_AUTO_THEME_BASE, "MODIFIED")
        mini_AUTO_THEME_TXT = os.path.join(mini_AUTO_THEME_BASE, "TXT")
        mini_LOBBY_FILE = os.path.join(mini_AUTO_THEME_TXT, "lobby.txt")
        mini_HIT_EFFECT_DIR = os.path.join(mini_BASE_DIR, "HIT EFFECT")
        mini_LOOTCRATES_DIR = os.path.join(mini_BASE_DIR, "LOOTCRATES")
        mini_HIT_ORIG = os.path.join(mini_HIT_EFFECT_DIR, "org")
        mini_HIT_MODIFIED = os.path.join(mini_HIT_EFFECT_DIR, "modified")
        mini_LOOT_ORIG = os.path.join(mini_LOOTCRATES_DIR, "org")
        mini_LOOT_MODIFIED = os.path.join(mini_LOOTCRATES_DIR, "modified")
        mini_HIT_TXT_PATH = os.path.join(mini_BASE_DIR, "hit.txt")
        
        zsdic_BASE_DIR = os.path.join(GAME_BASE, "ZSDIC")
        zsdic_GAME_BASE = os.path.join(zsdic_BASE_DIR, game_key)
        zsdic_GAME_DIRS = {game_key: zsdic_GAME_BASE}
        zsdic_MODSKIN_TXT = os.path.join(zsdic_BASE_DIR, "modskin.txt")
        zsdic_OUTFITS_TXT = os.path.join(zsdic_BASE_DIR, "outfits.txt")
        zsdic_NULL_TXT = os.path.join(zsdic_BASE_DIR, "null.txt")
        zsdic_CHANGELOG_TXT = os.path.join(zsdic_BASE_DIR, "changelog.txt")
        zsdic_NULLED_LOG_TXT = os.path.join(zsdic_BASE_DIR, "nulled.txt")
        zsdic_SWAP_OFFSETS_TXT = os.path.join(zsdic_BASE_DIR, "swap_offsets.txt")
        
        STAND_POSH_BASE = os.path.join(GAME_BASE, "STAND_POSH")
        sp_INPUT = os.path.join(STAND_POSH_BASE, "INPUT")
        sp_OUTPUT = os.path.join(STAND_POSH_BASE, "OUTPUT")
        sp_DUMP = os.path.join(STAND_POSH_BASE, "dump.txt")
        sp_MODSKIN = os.path.join(STAND_POSH_BASE, "modskin.txt")
        sp_NULL = os.path.join(STAND_POSH_BASE, "null.txt")
        
        FINAL_DIR = os.path.join(GAME_BASE, "FINAL")
        
        dirs_to_create = [
            GAME_BASE, mini_BASE_DIR, mini_MINI_ICON_DIR, mini_INPUT_DIR, mini_OUTPUT_DIR,
            mini_TXTS_DIR, mini_AUTO_THEME_BASE, mini_AUTO_THEME_FILES, mini_AUTO_THEME_RESULT,
            mini_AUTO_THEME_TXT, mini_HIT_EFFECT_DIR, mini_LOOTCRATES_DIR, mini_HIT_ORIG,
            mini_HIT_MODIFIED, mini_LOOT_ORIG, mini_LOOT_MODIFIED, zsdic_BASE_DIR,
            zsdic_GAME_BASE, os.path.join(zsdic_GAME_BASE, zsdic_OUTPUT_DIR_NAME),
            os.path.join(zsdic_GAME_BASE, zsdic_EDITED_DIR_NAME),
            os.path.join(zsdic_GAME_BASE, zsdic_SIZE_DIR_NAME),
            STAND_POSH_BASE, sp_INPUT, sp_OUTPUT, FINAL_DIR
        ]
        for d in dirs_to_create:
            if not os.path.exists(d):
                os.makedirs(d, exist_ok=True)
        
        G = "\033[1;32m"; W = "\033[1;37m"; Y = "\033[1;33m"; RESET = "\033[0m"
        GLOBAL_START_TIME = time.time()
        
        while True:
            mini_clear_screen()
            hwid = get_hwid()
            phone_model = get_real_device_model()
            current_date = datetime.now().strftime("%d-%m-%Y")
            uptime_seconds = int(time.time() - GLOBAL_START_TIME)
            m, s = divmod(uptime_seconds, 60)
            h, m = divmod(m, 60)
            uptime_str = f"{h:02d}:{m:02d}:{s:02d}"

            print(G + r"   _____ __ __  ____   _  __  ______ ____   ____   __ ")
            print(G + r"  / ___// //_/ /  _/  / |/ /  /_  __// __ \ / __ \ / / ")
            print(G + r"  \__ \/ ,<    / /   /  |/ /    / /  / / / // / / // /  ")
            print(G + r" ___/ / /| | _/ /   / /|  /    / /  / /_/ // /_/ // /___")
            print(G + r"/____/_/ |_|/___/  /_/ |_/    /_/   \____/ \____//_____/" + RESET)
            print(f"              {G}~SKIN TOOL : SYSTEM DEVELOPER~{RESET}\n")

            print(f"{G}╔════════════════════════════════════════════════════════════╗")
            print(f"{G}║ {G}{to_fancy('OWNER:')}  {W}{to_fancy('join  : - @SRC_2OO8Technician'):<18} {G}{to_fancy('𝐔𝐏𝐓𝐈𝐌:')} {W}{uptime_str:<12} {G}║")
            print(f"{G}║ {G}{to_fancy('DEVICE:')} {W}{to_fancy(phone_model):<18} {G}{to_fancy('DATE:')}   {W}{current_date:<12} {G}║")
            print(f"{G}║ {G}{to_fancy('HWID:')}   {W}{hwid[:15]:<18} {G}{to_fancy('SYSTEM:')} {Y}{to_fancy('REAL DEVICE ✔')} {G}║")
            print(f"{G}╚════════════════════════════════════════════════════════════╝")
            print(f"{G}            ◘ {to_fancy('𝐒𝐄𝐂𝐔𝐑𝐄 𝐂𝐎𝐍𝐍𝐄𝐂𝐓𝐈𝐎𝐍 𝐄𝐒𝐓𝐀𝐁𝐋𝐈𝐒𝐇𝐄𝐃')} ◘          ")
            
            print(f"{G}╔════════════════ {to_fancy('𝐕𝐈𝐏 𝐀𝐂𝐂𝐎𝐔𝐍𝐓 𝐈𝐍𝐅𝐎')} ══════════════════════╗")
            print(f"{G}║ {Y}🔑 {to_fancy('Key:')} {W}{SESSION_KEY[:40]:<45} {G}║")
            print(f"{G}║ {Y}📅 {to_fancy('Expiry:')} {W}{SESSION_EXPIRY:<42} {G}║")
            print(f"{G}╚════════════════════════════════════════════════════════════╝")

            b_color = get_banner_color()
            menu_table = Table(show_header=True, header_style=f"bold black on {b_color}", 
                               box=box.DOUBLE_EDGE, title=f"[reverse]  ⚙️ {to_fancy('COMBINED MODDING TOOL')} ⚙️  [/]", 
                               border_style=b_color, expand=True)
            menu_table.add_column("𝐎𝐏𝐓", style="bold white", justify="center", width=4)
            menu_table.add_column("𝐂𝐎𝐌𝐌𝐀𝐍𝐃", style=f"bold {b_color}")
            menu_table.add_column("𝐃𝐄𝐒𝐂𝐑𝐈𝐏𝐓𝐈𝐎𝐍", style="dim white")
            
            menu_table.add_row(menu_item("1", 0), menu_item("MINI SKIN TOOL", 1), menu_item("VIP Mod Skin & Size Fix", 5))
            menu_table.add_row(menu_item("2", 2), menu_item("ZSDIC SKIN TOOL", 3), menu_item("Advanced Repacking", 7))
            menu_table.add_row(menu_item("3", 4), menu_item("STAND POSH", 5), menu_item("Apply Stand Posh Mod", 9))
            menu_table.add_row(menu_item("4", 6), menu_item("ALL OUTPUT FINAL", 7), menu_item("Combine to CSV/FINAL", 11))
            menu_table.add_row("0", f"[red]{to_fancy('CHANGE GAME')}[/red]", to_fancy("Switch Game"))
            
            console.print(Panel(menu_table, border_style=b_color, box=box.HEAVY))

            choice = Prompt.ask(f"[bold {b_color}]{to_fancy('ENTER COMMAND')} >[/bold {b_color}]")

            if choice == "1":
                mini_menu()
            elif choice == "2":
                zsdic_main_menu()
            elif choice == "3":
                run_stand_posh()
            elif choice == "4":
                copy_all_outputs_to_final()
                Prompt.ask(f"\n[bold white]Press Enter to continue...[/bold white]")
            elif choice == "0":
                break

def auto_detect_repack_candidates(pak_files: List[Path], modified_dir: Path) -> List[Path]:
    candidates = []
    has_modified = False
    
    if not os.path.exists(to_long_path(modified_dir)):
        return []

    for root, _, files in os.walk(to_long_path(modified_dir)):
        if files:
            has_modified = True
            break
            
    if not has_modified:
        console.print(Panel("[yellow]No modified files found in Modified_files folder![/yellow]"))
        return []

    with Progress(SpinnerColumn(), TextColumn("[progress.description]{task.description}"), BarColumn(), TextColumn("[progress.percentage]{task.percentage:>3.0f}%"), console=console) as progress:
        task = progress.add_task(f"[cyan]{to_fancy('Scanning PAKs for matching modified files')}...", total=len(pak_files))
        for pak_path in pak_files:
            try:
                pak = TencentPakFile(pak_path)
                found_match = False
                mod_root = modified_dir
                for root, _, files in os.walk(to_long_path(mod_root)):
                    if found_match: break
                    for fname in files:
                        mpath = Path(os.path.join(root, fname))
                        try:
                            relative_path_for_search = Path(mpath).relative_to(modified_dir)
                        except ValueError: 
                            relative_path_for_search = Path(fname)
                        
                        match = pak.find_entry_for_modified(relative_path_for_search, is_repack=True)
                        if match:
                            found_match = True
                            break
                    if found_match: break
                if found_match: candidates.append(pak_path)
            except Exception: _ = False
            progress.advance(task)
    return candidates

console = Console()

def unpack_all_files():
    console.clear()
    print_banner_and_header()
    b_color = get_banner_color()
    
    base = Path(BASE_DIR_NAME) / "Pak-Tools"
    org_path = base / ORGNAL_DIR
    out_path = base / UNPACK_DIR
    
    pak_files = list_paks_in_folder(org_path)
    if not pak_files:
        console.print(Panel(f"[red]No .pak/.obb files found in {org_path.resolve()}[/red]", title="❗ No PAKs", style="red"))
        Prompt.ask("\nPress Enter to continue", default="")
        return
    
    console.print(files_available_panel(pak_files, folder_label="Select OBB to Unpack"))
    pick = Prompt.ask(f"[bold {b_color}]Select OBB file number[/bold {b_color}]", choices=[str(i) for i in range(1, len(pak_files) + 1)])
    pak_path = pak_files[int(pick) - 1]
    
    try:
        pak = TencentPakFile(pak_path)
        pak.dump(out_path)
    except Exception as e:
        console.print(Panel(f"[red]Unpack failed: {e}[/red]", border_style="red"))
    
    Prompt.ask("\nPress Enter to return to menu", default="")

def clear_all_unpack_data():
    base = Path(BASE_DIR_NAME) / "Pak-Tools"
    unpack_path = base / UNPACK_DIR
    
    if not unpack_path.exists():
        console.print("[yellow]Unpack directory doesn't exist.[/yellow]")
        return
    
    try:
        shutil.rmtree(to_long_path(unpack_path))
        os.makedirs(to_long_path(unpack_path), exist_ok=True)
        console.print("[bold green]✅ All unpacked data cleared![/bold green]")
    except Exception as e:
        console.print(f"[red]Error clearing data: {e}[/red]")

TOUCH_SERVER_PORT = 0
TOUCH_COMMAND_QUEUE = []

UI_EXTRA_TRANSLATIONS = {
    "TR": {
        "OPT_EM47_REPACK": "EM=47 REPACK (GAME_PATCH / PAK)",
        "CAT_PAK_OBB": "📦 PAK & GAME_PATCH MOTORU",
        "CAT_ENC_ANALYZE": "🔐 ŞİFRELEME & ANALİZ",
        "CAT_LUA_SKIN": "📜 LUA & SKİN SİSTEMLERİ",
        "CAT_SYS_CTRL": "🔧 SİSTEM & CİHAZ KONTROL",
        "TITLE_PAK_OBB": "━━━ 📦 PAK & GAME_PATCH MOTORU ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 ŞİFRELEME & ANALİZ ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA & SKİN SİSTEMLERİ ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SİSTEM & CİHAZ KONTROL ━━━",
        "TITLE_DEV": "━━━ 👤 GELİŞTİRİCİ BİLGİLERİ ━━━",
        "TITLE_LANG": "━━━ 🌐 DİL SEÇİN (12 DİL) ━━━",
        "BACK_MAIN": "← Ana Menü",
        "BACK_BTN": "← Geri Dön",
        "PLATFORM_INFO": "Platform: {platform} | Klasör: {folder}",
        "ALL_FILES": "Tüm dosyalar: {path}",
        "OP_LOG": "İŞLEM GÜNLÜĞÜ (CANLI LOG)",
    },
    "AZ": {
        "OPT_EM47_REPACK": "EM=47 REPACK (GAME_PATCH / PAK)",
        "CAT_PAK_OBB": "📦 PAK & OBB MÜHƏRRİKİ",
        "CAT_ENC_ANALYZE": "🔐 ŞİFRƏLƏMƏ & ANALİZ",
        "CAT_LUA_SKIN": "📜 LUA & SKİN SİSTEMLƏRİ",
        "CAT_SYS_CTRL": "🔧 SİSTEM & CİHAZ KONTROLU",
        "TITLE_PAK_OBB": "━━━ 📦 PAK & OBB MÜHƏRRİKİ ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 ŞİFRƏLƏMƏ & ANALİZ ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA & SKİN SİSTEMLƏRİ ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SİSTEM & CİHAZ KONTROLU ━━━",
        "TITLE_DEV": "━━━ 👤 TƏRTİBATÇI MƏLUMATLARI ━━━",
        "TITLE_LANG": "━━━ 🌐 DİL SEÇİN (12 DİL) ━━━",
        "BACK_MAIN": "← Əsas Menyu",
        "BACK_BTN": "← Geri Qayıt",
        "PLATFORM_INFO": "Platforma: {platform} | Qovluq: {folder}",
        "ALL_FILES": "Bütün fayllar: {path}",
        "OP_LOG": "ƏMƏLİYYAT JURNALI",
    },
    "EN": {
        "OPT_EM47_REPACK": "EM=47 REPACK (GAME_PATCH / PAK)",
        "CAT_PAK_OBB": "📦 PAK & OBB ENGINE",
        "CAT_ENC_ANALYZE": "🔐 ENCRYPTION & ANALYSIS",
        "CAT_LUA_SKIN": "📜 LUA & SKIN SYSTEMS",
        "CAT_SYS_CTRL": "🔧 SYSTEM & DEVICE CONTROL",
        "TITLE_PAK_OBB": "━━━ 📦 PAK & OBB ENGINE ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 ENCRYPTION & ANALYSIS ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA & SKIN SYSTEMS ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SYSTEM & DEVICE CONTROL ━━━",
        "TITLE_DEV": "━━━ 👤 DEVELOPER INFORMATION ━━━",
        "TITLE_LANG": "━━━ 🌐 SELECT LANGUAGE (12) ━━━",
        "BACK_MAIN": "← Main Menu",
        "BACK_BTN": "← Back",
        "PLATFORM_INFO": "Platform: {platform} | Folder: {folder}",
        "ALL_FILES": "All files: {path}",
        "OP_LOG": "OPERATION LOG",
    },
    "RU": {
        "OPT_EM47_REPACK": "EM=47 REPACK (GAME_PATCH / PAK)",
        "CAT_PAK_OBB": "📦 ДВИЖОК PAK И OBB",
        "CAT_ENC_ANALYZE": "🔐 ШИФРОВАНИЕ И АНАЛИЗ",
        "CAT_LUA_SKIN": "📜 СИСТЕМЫ LUA И СКИНОВ",
        "CAT_SYS_CTRL": "🔧 СИСТЕМА И УСТРОЙСТВО",
        "TITLE_PAK_OBB": "━━━ 📦 ДВИЖОК PAK И OBB ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 ШИФРОВАНИЕ И АНАЛИЗ ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 СИСТЕМЫ LUA И СКИНОВ ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 СИСТЕМА И УСТРОЙСТВО ━━━",
        "TITLE_DEV": "━━━ 👤 О РАЗРАБОТЧИКЕ ━━━",
        "TITLE_LANG": "━━━ 🌐 ВЫБЕРИТЕ ЯЗЫК (12) ━━━",
        "BACK_MAIN": "← Главное Меню",
        "BACK_BTN": "← Назад",
        "PLATFORM_INFO": "Платформа: {platform} | Папка: {folder}",
        "ALL_FILES": "Все файлы: {path}",
        "OP_LOG": "ЖУРНАЛ ОПЕРАЦИЙ",
    },
    "AR": {
        "OPT_EM47_REPACK": "إعادة حزم EM=47 (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 محرك PAK و OBB",
        "CAT_ENC_ANALYZE": "🔐 التشفير والتحليل",
        "CAT_LUA_SKIN": "📜 أنظمة LUA والسكنات",
        "CAT_SYS_CTRL": "🔧 التحكم بالنظام والجهاز",
        "TITLE_PAK_OBB": "━━━ 📦 محرك PAK و OBB ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 التشفير والتحليل ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 أنظمة LUA والسكنات ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 التحكم بالنظام والجهاز ━━━",
        "TITLE_DEV": "━━━ 👤 معلومات المطور ━━━",
        "TITLE_LANG": "━━━ 🌐 اختر اللغة (12) ━━━",
        "BACK_MAIN": "← القائمة الرئيسية",
        "BACK_BTN": "← رجوع",
        "PLATFORM_INFO": "المنصة: {platform} | المجلد: {folder}",
        "ALL_FILES": "جميع الملفات: {path}",
        "OP_LOG": "سجل العمليات",
    },
    "DE": {
        "OPT_EM47_REPACK": "EM=47 REPACK (GAME_PATCH / PAK)",
        "CAT_PAK_OBB": "📦 PAK & OBB ENGINE",
        "CAT_ENC_ANALYZE": "🔐 VERSCHLÜSSELUNG & ANALYSE",
        "CAT_LUA_SKIN": "📜 LUA- & SKIN-SYSTEME",
        "CAT_SYS_CTRL": "🔧 SYSTEM- & GERÄTESTEUERUNG",
        "TITLE_PAK_OBB": "━━━ 📦 PAK & OBB ENGINE ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 VERSCHLÜSSELUNG & ANALYSE ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA- & SKIN-SYSTEME ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SYSTEM- & GERÄTESTEUERUNG ━━━",
        "TITLE_DEV": "━━━ 👤 ENTWICKLER-INFOS ━━━",
        "TITLE_LANG": "━━━ 🌐 SPRACHE WÄHLEN (12) ━━━",
        "BACK_MAIN": "← Hauptmenü",
        "BACK_BTN": "← Zurück",
        "PLATFORM_INFO": "Plattform: {platform} | Ordner: {folder}",
        "ALL_FILES": "Alle Dateien: {path}",
        "OP_LOG": "OPERATIONSPROTOKOLL",
    },
    "ES": {
        "OPT_EM47_REPACK": "REPACK EM=47 (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 MOTOR PAK Y OBB",
        "CAT_ENC_ANALYZE": "🔐 CIFRADO Y ANÁLISIS",
        "CAT_LUA_SKIN": "📜 SISTEMAS LUA Y SKINS",
        "CAT_SYS_CTRL": "🔧 SISTEMA Y DISPOSITIVO",
        "TITLE_PAK_OBB": "━━━ 📦 MOTOR PAK Y OBB ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 CIFRADO Y ANÁLISIS ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 SISTEMAS LUA Y SKINS ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SISTEMA Y DISPOSITIVO ━━━",
        "TITLE_DEV": "━━━ 👤 INFO DEL DESARROLLADOR ━━━",
        "TITLE_LANG": "━━━ 🌐 SELECCIONAR IDIOMA (12) ━━━",
        "BACK_MAIN": "← Menú Principal",
        "BACK_BTN": "← Atrás",
        "PLATFORM_INFO": "Plataforma: {platform} | Carpeta: {folder}",
        "ALL_FILES": "Todos los archivos: {path}",
        "OP_LOG": "REGISTRO DE OPERACIONES",
    },
    "FR": {
        "OPT_EM47_REPACK": "REPACK EM=47 (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 MOTEUR PAK & OBB",
        "CAT_ENC_ANALYZE": "🔐 CHIFFREMENT & ANALYSE",
        "CAT_LUA_SKIN": "📜 SYSTÈMES LUA & SKINS",
        "CAT_SYS_CTRL": "🔧 SYSTÈME & APPAREIL",
        "TITLE_PAK_OBB": "━━━ 📦 MOTEUR PAK & OBB ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 CHIFFREMENT & ANALYSE ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 SYSTÈMES LUA & SKINS ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SYSTÈME & APPAREIL ━━━",
        "TITLE_DEV": "━━━ 👤 INFOS DÉVELOPPEUR ━━━",
        "TITLE_LANG": "━━━ 🌐 CHOISIR LA LANGUE (12) ━━━",
        "BACK_MAIN": "← Menu Principal",
        "BACK_BTN": "← Retour",
        "PLATFORM_INFO": "Plateforme: {platform} | Dossier: {folder}",
        "ALL_FILES": "Tous les fichiers: {path}",
        "OP_LOG": "JOURNAL D'OPÉRATION",
    },
    "PT": {
        "OPT_EM47_REPACK": "REPACK EM=47 (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 MOTOR PAK E OBB",
        "CAT_ENC_ANALYZE": "🔐 CRIPTOGRAFIA E ANÁLISE",
        "CAT_LUA_SKIN": "📜 SISTEMAS LUA E SKINS",
        "CAT_SYS_CTRL": "🔧 SISTEMA E DISPOSITIVO",
        "TITLE_PAK_OBB": "━━━ 📦 MOTOR PAK E OBB ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 CRIPTOGRAFIA E ANÁLISE ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 SISTEMAS LUA E SKINS ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 SISTEMA E DISPOSITIVO ━━━",
        "TITLE_DEV": "━━━ 👤 INFO DO DESENVOLVEDOR ━━━",
        "TITLE_LANG": "━━━ 🌐 SELECIONAR IDIOMA (12) ━━━",
        "BACK_MAIN": "← Menu Principal",
        "BACK_BTN": "← Voltar",
        "PLATFORM_INFO": "Plataforma: {platform} | Pasta: {folder}",
        "ALL_FILES": "Todos os arquivos: {path}",
        "OP_LOG": "REGISTRO DE OPERAÇÃO",
    },
    "HI": {
        "OPT_EM47_REPACK": "EM=47 रिपैक (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 PAK और OBB इंजन",
        "CAT_ENC_ANALYZE": "🔐 एन्क्रिप्शन और विश्लेषण",
        "CAT_LUA_SKIN": "📜 LUA और स्किन सिस्टम",
        "CAT_SYS_CTRL": "🔧 सिस्टम और डिवाइस नियंत्रण",
        "TITLE_PAK_OBB": "━━━ 📦 PAK और OBB इंजन ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 एन्क्रिप्शन और विश्लेषण ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA और स्किन सिस्टम ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 सिस्टम और डिवाइस नियंत्रण ━━━",
        "TITLE_DEV": "━━━ 👤 डेवलपर जानकारी ━━━",
        "TITLE_LANG": "━━━ 🌐 भाषा चुनें (12) ━━━",
        "BACK_MAIN": "← मुख्य मेनू",
        "BACK_BTN": "← वापस",
        "PLATFORM_INFO": "प्लेटफॉर्म: {platform} | फोल्डर: {folder}",
        "ALL_FILES": "सभी फाइलें: {path}",
        "OP_LOG": "ऑपरेशन लॉग",
    },
    "UR": {
        "OPT_EM47_REPACK": "EM=47 ری پیک (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 PAK اور OBB انجن",
        "CAT_ENC_ANALYZE": "🔐 انکرپشن اور تجزیہ",
        "CAT_LUA_SKIN": "📜 LUA اور اسکن سسٹمز",
        "CAT_SYS_CTRL": "🔧 سسٹم اور ڈیوائس کنٹرول",
        "TITLE_PAK_OBB": "━━━ 📦 PAK اور OBB انجن ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 انکرپشن اور تجزیہ ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA اور اسکن سسٹمز ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 سسٹم اور ڈیوائس کنٹرول ━━━",
        "TITLE_DEV": "━━━ 👤 ڈویلپر کی معلومات ━━━",
        "TITLE_LANG": "━━━ 🌐 زبان منتخب کریں (12) ━━━",
        "BACK_MAIN": "← مین مینو",
        "BACK_BTN": "← واپس",
        "PLATFORM_INFO": "پلیٹ فارم: {platform} | فولڈر: {folder}",
        "ALL_FILES": "تمام فائلیں: {path}",
        "OP_LOG": "آپریشن لاگ",
    },
    "ZH": {
        "OPT_EM47_REPACK": "EM=47 强力重打包 (SM4 EM=47)",
        "CAT_PAK_OBB": "📦 PAK 与 OBB 引擎",
        "CAT_ENC_ANALYZE": "🔐 加密与深度分析",
        "CAT_LUA_SKIN": "📜 LUA 与美化皮肤系统",
        "CAT_SYS_CTRL": "🔧 系统与设备控制",
        "TITLE_PAK_OBB": "━━━ 📦 PAK 与 OBB 引擎 ━━━",
        "TITLE_ENC_ANALYZE": "━━━ 🔐 加密与深度分析 ━━━",
        "TITLE_LUA_SKIN": "━━━ 📜 LUA 与美化皮肤系统 ━━━",
        "TITLE_SYS_CTRL": "━━━ 🔧 系统与设备控制 ━━━",
        "TITLE_DEV": "━━━ 👤 开发者与系统信息 ━━━",
        "TITLE_LANG": "━━━ 🌐 选择界面语言 (12) ━━━",
        "BACK_MAIN": "← 返回主菜单",
        "BACK_BTN": "← 返回",
        "PLATFORM_INFO": "平台: {platform} | 文件夹: {folder}",
        "ALL_FILES": "所有文件: {path}",
        "OP_LOG": "操作日志",
    },
}

def _clean_termux_glyphs(text: str) -> str:
    return text.replace("\ufe0f", "").replace("\u200d", "")

def tr_ui(key: str, **kwargs) -> str:
    lang = CURRENT_LANGUAGE if CURRENT_LANGUAGE in TRANSLATIONS else "EN"
    base_d = TRANSLATIONS.get(lang, TRANSLATIONS["EN"])
    extra_d = UI_EXTRA_TRANSLATIONS.get(lang, UI_EXTRA_TRANSLATIONS["EN"])
    val = extra_d.get(key) or base_d.get(key) or UI_EXTRA_TRANSLATIONS["EN"].get(key) or TRANSLATIONS["EN"].get(key, key)
    if kwargs:
        try:
            val = val.format(**kwargs)
        except Exception:
            _ = False
    return _clean_termux_glyphs(str(val))

def detect_platform_label() -> str:
    is_android = (
        "ANDROID_ROOT" in os.environ
        or "TERMUX_VERSION" in os.environ
        or "com.termux" in os.environ.get("PREFIX", "")
        or os.path.exists("/storage/emulated/0")
    )
    return "ANDROID" if is_android else "PC"

def _set_global_language(code: str) -> None:
    global CURRENT_LANGUAGE
    uc = code.strip().upper()
    if uc in TRANSLATIONS:
        CURRENT_LANGUAGE = uc
        payload = json.dumps({"language": uc}, ensure_ascii=False)
        for p_cfg in (CONFIG_JSON_PATH, HOME_LANG_JSON_PATH):
            try:
                p_cfg.parent.mkdir(parents=True, exist_ok=True)
                p_cfg.write_text(payload, encoding="utf-8")
            except Exception:
                _ = False

try:
    from textual import work
    from textual.app import App, ComposeResult
    from textual.binding import Binding
    from textual.containers import Horizontal, Vertical, VerticalScroll
    from textual.css.query import NoMatches
    from textual.screen import ModalScreen, Screen
    from textual.widgets import Button, Footer, Header, Input, Label, Log, Static
    TEXTUAL_AVAILABLE = True
except ImportError:
    TEXTUAL_AVAILABLE = False

def open_external_url(url: str) -> bool:
    import webbrowser
    opened = False
    is_android = (
        "ANDROID_ROOT" in os.environ
        or "TERMUX_VERSION" in os.environ
        or "com.termux" in os.environ.get("PREFIX", "")
        or os.path.exists("/storage/emulated/0")
    )
    if is_android:
        for cmd in [
            ["termux-open-url", url],
            ["am", "start", "-a", "android.intent.action.VIEW", "-d", url],
        ]:
            try:
                res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=4)
                if res.returncode == 0:
                    opened = True
                    break
            except Exception:
                continue
    if not opened and os.name == "nt":
        try:
            os.startfile(url)
            opened = True
        except Exception:
            _ = False
    if not opened:
        for cmd in [["xdg-open", url], ["open", url]]:
            try:
                res = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=4)
                if res.returncode == 0:
                    opened = True
                    break
            except Exception:
                continue
    if not opened:
        try:
            opened = bool(webbrowser.open(url))
        except Exception:
            opened = False
    return opened

def open_admin_telegram():
    open_external_url(ADMIN_TELEGRAM_URL)
    b_color = get_banner_color()
    txt = TRANSLATIONS.get(CURRENT_LANGUAGE, TRANSLATIONS["EN"])
    console.print(Panel(
        f"[bold green]✔ {txt['BTN_ADMIN']}[/bold green]\n"
        f"[bold cyan]🔗 {ADMIN_TELEGRAM_URL}[/bold cyan]",
        title=f"[bold black on {b_color}] 📩 TELEGRAM ADMIN [/]",
        border_style=b_color,
        box=box.HEAVY
    ))
    time.sleep(1.2)

def run_developer_info_modal():
    console.clear()
    print_banner_and_header()
    b_color = get_banner_color()
    txt = TRANSLATIONS.get(CURRENT_LANGUAGE, TRANSLATIONS["EN"])
    root_p = Path(BASE_DIR_NAME)
    total_dirs = sum(1 for p in root_p.rglob("*") if p.is_dir()) if root_p.exists() else 0
    dev_table = Table(show_header=False, box=box.DOUBLE_EDGE, border_style=b_color, expand=True, padding=(0, 2))
    dev_table.add_column("Field", style=f"bold {b_color}", width=24)
    dev_table.add_column("Value", style="bold white")
    dev_table.add_row("👤 Developer", "join  : - @SRC_2OO8Technician")
    dev_table.add_row("🏆 Role", txt["DEV_ROLE"])
    dev_table.add_row("🚀 Tool Version", "#ALOL TOOL (Textual Touch V6.0)")
    dev_table.add_row("🌐 Active Language", f"{txt['LANG_NAME']} ({CURRENT_LANGUAGE})")
    dev_table.add_row("💻 Device / OS", f"{get_real_device_model()} ({platform.system()})")
    dev_table.add_row("📂 V6 Root Folder", str(root_p.resolve()))
    dev_table.add_row("📁 Subfolders Ready", f"{total_dirs} ({txt['FOLDER_READY']})")
    dev_table.add_row("📢 Admin Telegram", ADMIN_TELEGRAM_URL)
    console.print(Panel(
        dev_table,
        title=f"[bold black on {b_color}] 👤 {txt['DEV_MODAL_TITLE']} [/]",
        border_style=b_color,
        box=box.HEAVY,
        padding=(1, 2)
    ))
    sub_opt = Prompt.ask(
        f"[bold {b_color}][A] {txt['BTN_ADMIN']}  |  [Enter] Back[/bold {b_color}]",
        default=""
    ).strip().upper()
    if sub_opt == "A":
        open_admin_telegram()

def run_language_selector_menu():
    while True:
        console.clear()
        print_banner_and_header()
        b_color = get_banner_color()
        txt = TRANSLATIONS.get(CURRENT_LANGUAGE, TRANSLATIONS["EN"])
        lang_table = Table(
            show_header=True,
            header_style=f"bold black on {b_color}",
            box=box.DOUBLE_EDGE,
            border_style=b_color,
            expand=True,
            padding=(0, 1)
        )
        lang_table.add_column("NO", style="bold yellow", justify="center", width=6)
        lang_table.add_column("CODE", style="bold cyan", justify="center", width=8)
        lang_table.add_column("LANGUAGE / DİL", style="bold white", ratio=1)
        lang_table.add_column("STATUS", style="bold green", justify="center", width=16)
        for idx, (code, name) in enumerate(LANGUAGE_ORDER, 1):
            is_active = (code == CURRENT_LANGUAGE)
            status_badge = "[bold black on bright_green] ● ACTIVE [/]" if is_active else "[dim]○ PASSIVE[/dim]"
            row_style = f"bold {b_color}" if idx <= 3 else "bold white"
            lang_table.add_row(str(idx), code, f"[{row_style}]{name}[/{row_style}]", status_badge)
        lang_table.add_row("0", "BACK", "[bold red]↩ Return / Geri Dön[/bold red]", "")
        console.print(Panel(
            lang_table,
            title=f"[bold black on {b_color}] 🌐 {txt['LANG_MODAL_TITLE']} [/]",
            border_style=b_color,
            box=box.HEAVY,
            padding=(1, 2)
        ))
        pick = Prompt.ask(
            f"[bold {b_color}]Select Language (1-12, 0 = Back)[/bold {b_color}]",
            default="0"
        ).strip().upper()
        if pick == "0" or pick == "":
            return
        if pick.isdigit() and 1 <= int(pick) <= len(LANGUAGE_ORDER):
            _set_global_language(LANGUAGE_ORDER[int(pick) - 1][0])
            new_txt = TRANSLATIONS[CURRENT_LANGUAGE]
            console.print(Panel(f"[bold green]✔ {new_txt['MSG_LANG_SET']}[/bold green]", border_style="green", box=box.HEAVY))
            time.sleep(0.7)
            return
        for code, _ in LANGUAGE_ORDER:
            if pick == code:
                _set_global_language(code)
                new_txt = TRANSLATIONS[CURRENT_LANGUAGE]
                console.print(Panel(f"[bold green]✔ {new_txt['MSG_LANG_SET']}[/bold green]", border_style="green", box=box.HEAVY))
                time.sleep(0.7)
                return

SCREEN_GUIDES_I18N = {
    "TR": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (YENİ DOSYA & KLASÖR EKLE)",
        "SEND_BTN": "GÖNDER ↵",
        "INPUT_PLACEHOLDER": "Seçim / Giriş (istenirse buraya yazıp GÖNDER'e dokunun)...",
        "DONE_MSG": "✔ İŞLEM TAMAMLANDI! Geri dönmek için alttaki '← Geri Dön' butonuna dokunun.",
        "GUIDE_MAIN": (
            "📌 #ALOL TOOL ADIM ADIM KULLANIM REHBERİ:\n\n"
            "1. Telefonunuzun ana dizinindeki #ALOL TOOL klasörüne girin (tüm araç klasörleri İngilizce ve net başlıklarla #ALOL TOOL içindedir).\n\n"
            "2. Orijinal .pak dosyanızı (ör: game_patch_4.6.0.21525.pak) 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "3. Düzenlediğiniz dosyaları 👉 Pak-Tools / Edited-Pak-Files içine, veya orijinal PAK'ta olmayan yeni dosyaları kendi belirlediğiniz klasör yoluyla 👉 Pak-Tools / Custom-Repack-Files içine atın.\n\n"
            "4. Aşağıdan işlem kategorisini seçin. Paketlenen tüm hazır .pak dosyalarınız 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak klasörüne çıkar!"
        ),
        "GUIDE_PAK_MENU": (
            "📌 PAK-TOOLS DETAYLI KULLANIM REHBERİ:\n\n"
            "1. Orijinal .pak dosyanızı (game_patch vb.) 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne koyun.\n\n"
            "2. Mevcut dosyaları değiştirmek için modlu dosyalarınızı 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files klasörüne koyup [1. EM=47 Repack] veya [3. 1:1 Repack] seçin.\n\n"
            "3. Orijinal PAK içinde OLMAYAN yeni dosyaları (veya kendi belirlediğiniz özel klasör yolunu) PAK içine eklemek için dosyalarınızı 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files içine koyup [2. Custom Repack] seçin.\n\n"
            "4. İşlem tamamlandığında oyuna atacağınız hazır .pak dosyanız 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak klasöründe hazır olur!"
        ),
        "GUIDE_EM47": (
            "📌 EM=47 REPACK (SM4 EM=47 MOTORU) NASIL KULLANILIR?:\n\n"
            "1. Orijinal .pak dosyanızı (ör: game_patch_4.6.0.21525.pak) 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "2. Düzenlediğiniz modlu dosyaları (file_util.lua, .uexp, .dat vb.) 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files (veya Lua-Tools / Editted-Lua-File) klasörüne atın.\n\n"
            "3. Orijinal PAK adıyla paketlemek için [1. Butona], özel bir PAK adıyla (ör: res_attc_...) paketleyip imzalamak için [2. Butona] dokunun.\n\n"
            "4. Tüm modlu dosyalar EM=47 (SM4 + LCG blok permütasyonu) ile şifrelenir ve 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak klasörüne kaydedilir!"
        ),
        "GUIDE_CUSTOM_REPACK": (
            "📌 CUSTOM REPACK (YENİ DOSYA & ÖZEL KLASÖR YOLU EKLEME) REHBERİ:\n\n"
            "1. Orijinal taban .pak dosyanızı (game_patch vb.) 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "2. PAK içine eklemek istediğiniz (orijinal PAK'ta olmayan yeni dosyaları veya modlu dosyaları) 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files klasörüne atın.\n\n"
            "3. Dosyanın PAK içinde hangi klasörde duracağını ayarlamak için 2 yöntem vardır:\n"
            "   • Yöntem A: Custom-Repack-Files içinde istediğiniz alt klasörleri kendiniz oluşturup dosyayı içine atın (Örn: Custom-Repack-Files / ShadowTrackerExtra / Content / Script / client / yeni_dosya.lua).\n"
            "   • Yöntem B: Dosyayı doğrudan Custom-Repack-Files içine atın ve aşağıdaki 'PAK İçi Hedef Klasör Yolu' kutusuna istediğiniz yolu yazın!\n\n"
            "4. Aşağıdan EM=47 veya Standart Custom Repack butonuna basın. Hazır .pak dosyanız 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak klasörüne çıkar!"
        ),
        "GUIDE_1TO1": (
            "📌 ORİJİNAL 1:1 REPACK REHBERİ:\n\n"
            "1. Orijinal .pak dosyanızı 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "2. Düzenlediğiniz dosyaları (boyutu büyümüş veya küçülmüş olsa bile) 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files klasörüne atın.\n\n"
            "3. Aşağıdaki butonlardan EM=47 1:1 Repack veya Standart 1:1 Repack seçeneğine dokunun.\n\n"
            "4. Hazır .pak dosyanız 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak klasörüne kaydedilir!"
        ),
        "GUIDE_CUSTOM_NAME": (
            "📌 ÖZEL İSİMLİ PAK YAPICI REHBERİ:\n\n"
            "1. Orijinal .pak dosyanızı 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "2. Modladığınız dosyaları 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files klasörüne atın.\n\n"
            "3. Kutucuğa istediğiniz yeni PAK adını yazın (ör: res_attc_4.6.0.21525.pak). Oyun .corrupted hatası vermesin diye stem_hash imzası otomatik hesaplanır!\n\n"
            "4. Hazır özel isimli .pak dosyanız 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak klasörüne çıkar!"
        ),
        "GUIDE_UNPACK": (
            "📌 PAKET AÇMA (UNPACK) REHBERİ:\n\n"
            "1. İçini tamamen çıkartmak istediğiniz .pak dosyasını 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "2. Aşağıdaki listeden çıkartmak istediğiniz .pak dosyasının butonuna dokunun.\n\n"
            "3. Çıkartılan tüm dosyalar klasör yapısıyla birlikte 👉 #ALOL TOOL / Pak-Tools / Unpacked-Pak-Files klasörüne kaydedilir!"
        ),
        "GUIDE_SINGLE": (
            "📌 TEK DOSYA ÇIKARTMA (SINGLE EXTRACT) REHBERİ:\n\n"
            "1. İçinden dosya çekmek istediğiniz .pak dosyasını 👉 #ALOL TOOL / Pak-Tools / Original-Pak klasörüne atın.\n\n"
            "2. Aşağıdaki kutuya aradığınız dosya adını yazın (ör: file_util.lua, birden fazlaysa virgülle ayırın).\n\n"
            "3. [DOSYAYI ÇIKART] butonuna dokunun. Bulunan dosyalar 👉 #ALOL TOOL / Pak-Tools / Single-Extracted-Files klasörüne çıkar!"
        ),
        "GUIDE_ENC_MENU": (
            "📌 PAK ŞİFRELEME & ANALİZ REHBERİ:\n\n"
            "1. PAK dosyanıza imza kilidi atmak (başkalarının açmasını engellemek) için 👉 #ALOL TOOL / Pak-Encrypt-Tools / Input-Pak klasörünü kullanın.\n\n"
            "2. Başkasının modlu PAK dosyasını orijinal PAK ile karşılaştırıp içindeki modlu dosyaları otomatik çekmek için 👉 #ALOL TOOL / Pak-Analyze-Tools klasörünü kullanın.\n\n"
            "3. Aşağıdan yapmak istediğiniz işlemi seçin."
        ),
        "GUIDE_PAK_ENC": (
            "📌 GELİŞMİŞ PAK KİLİTLEME REHBERİ:\n\n"
            "1. Kilitlemek istediğiniz .pak dosyasını 👉 #ALOL TOOL / Pak-Encrypt-Tools / Input-Pak klasörüne atın.\n\n"
            "2. Özel seviye kilitleme yapacaksanız kutudan seviye (1-10) seçin, veya kilit açacaksanız orijinal yedeği 👉 Input-Pak / Original-Backup-Pak içine koyun.\n\n"
            "3. İşlem sonunda kilitlenmiş hazır .pak dosyanız 👉 #ALOL TOOL / Pak-Encrypt-Tools / Encrypted-Pak klasörüne çıkar!"
        ),
        "GUIDE_ANALYZE": (
            "📌 PAK ANALİZ & MOD ÇIKARTMA REHBERİ:\n\n"
            "1. Oyunun temiz orijinal .pak dosyasını 👉 #ALOL TOOL / Pak-Analyze-Tools / Original-Pak klasörüne atın.\n\n"
            "2. İçinden mod çekmek istediğiniz modlu .pak dosyasını (orijinalle aynı isimde) 👉 #ALOL TOOL / Pak-Analyze-Tools / Modded-Pak klasörüne atın.\n\n"
            "3. [1. DERİN TARAMA VE MODLARI ÇIKART] butonuna dokunun.\n\n"
            "4. Tespit edilen tüm değiştirilmiş dosyalar otomatik olarak 👉 #ALOL TOOL / Pak-Analyze-Tools / Extracted-Mods klasörüne çıkartılır!"
        ),
        "GUIDE_LUA_SKIN": (
            "📌 LUA-TOOLS VE SKIN-TOOLS REHBERİ:\n\n"
            "1. Lua dosyalarını açmak (Unpack-Lua), düzenlemek (Editted-Lua-File), derlemek ve şifrelemek (Lua-Encrypted) için [1. LUA MODLAMA ARACI] seçin.\n\n"
            "2. Sadece Lua kaynak kodlarını şifrelemek/çözmek için [2. LUA ŞİFRELEME] seçin.\n\n"
            "3. Otomatik skin, vuruş efekti ve lobi teması modlamak için [3. OTOMATİK SKİN ARACI] seçin."
        ),
        "GUIDE_LUA_MOD": (
            "📌 LUA-TOOLS DETAYLI KULLANIM REHBERİ:\n\n"
            "1. Lua Açmak (Decompile): Şifreli/derlenmiş .lua dosyasını 👉 #ALOL TOOL / Lua-Tools / Original-Lua içine atıp [1. Unpack-Lua] butonuna basın. Açılan okunabilir dosya 👉 Lua-Tools / Unpack-Lua içine çıkar!\n\n"
            "2. Lua Derlemek (Recompile): Düzenlediğiniz .lua dosyasını 👉 #ALOL TOOL / Lua-Tools / Editted-Lua-File içine atıp [2. Recompile] butonuna basın. Derlenen dosya 👉 Lua-Tools / Repack-Lua-Result içine çıkar!\n\n"
            "3. PAK İçine Gömmek: Orijinal PAK'ı 👉 Pak-Tools / Original-Pak içine, düzenlediğiniz Lua'yı 👉 Lua-Tools / Editted-Lua-File (veya Pak-Tools / Edited-Pak-Files) içine koyup [3. EM=47 Repack] veya [4. Custom Repack] seçin!"
        ),
        "GUIDE_LUA_OBF": (
            "📌 LUA ENCRYPTED / DECRYPTED (OBFUSCATOR) REHBERİ:\n\n"
            "1. Şifrelemek istediğiniz açık .lua dosyasını 👉 #ALOL TOOL / Lua-Tools / Editted-Lua-File klasörüne atıp [1. Lua-Encrypted] butonuna basın.\n\n"
            "2. Şifrelenmiş hazır .lua dosyanız 👉 #ALOL TOOL / Lua-Tools / Lua-Encrypted klasörüne kaydedilir!\n\n"
            "3. Şifreli bir Lua dosyasını çözmek için dosyayı 👉 Lua-Tools / Lua-Encrypted içine koyup [2. Lua-Decrypted] butonuna basın (Çıktı 👉 Lua-Tools / Lua-Decrypted içine gelir)."
        ),
        "GUIDE_SKIN": (
            "📌 SKIN-TOOLS KULLANIM REHBERİ:\n\n"
            "1. İlk butona dokunarak oyun profilinizi (BGMI_SKIN veya PUBG_SKIN) seçin.\n\n"
            "2. #ALOL TOOL / Skin-Tools klasörü içindeki modskin.txt dosyasına değiştirmek istediğiniz skin ID çiftlerini yazın.\n\n"
            "3. Aşağıdaki modüllerden istediğinizi çalıştırın ve son olarak [6. FINAL KLASÖRÜNDE BİRLEŞTİR] butonuna dokunun."
        ),
        "GUIDE_SYS_MENU": (
            "📌 OYUN YAZILARI (CREDIT) VE OBB-TOOLS REHBERİ:\n\n"
            "1. Oyun içi yazıları (.uexp / .uasset) JSON'a çevirip düzenlemek için [1. OYUN İÇİ YAZI & KREDİ] aracına girin.\n\n"
            "2. Büyük .obb arşivlerini açıp orijinal boyutuyla yeniden paketlemek için [2. ANTİ-RESET OBB] aracına girin."
        ),
        "GUIDE_CREDIT": (
            "📌 CREDIT-TEXT-TOOLS (UEXP YAZI DÜZENLEME) REHBERİ:\n\n"
            "1. LocalizationText_en.uexp veya .uasset dosyasını 👉 #ALOL TOOL / Credit-Text-Tools / Original-Uexp klasörüne atın.\n\n"
            "2. [1. UEXP -> JSON ÇIKART] butonuna basın ve Original-Uexp içinde oluşan .json dosyasındaki metinleri düzenleyin.\n\n"
            "3. [2. JSON -> UEXP PAKETLE] butonuna basın. Düzenlenmiş dosyanız 👉 Credit-Text-Tools / Edited-Uexp içine (ve otomatik olarak Pak-Tools / Edited-Pak-Files içine) kaydedilir!"
        ),
        "GUIDE_OBB": (
            "📌 OBB-TOOLS (ANTİ-RESET OBB) REHBERİ:\n\n"
            "1. Orijinal .obb dosyanızı 👉 #ALOL TOOL / Obb-Tools / Original-Obb klasörüne atın ve [1. OBB AÇ] butonuna basın (İçindekiler Unpacked-Obb içine çıkar).\n\n"
            "2. OBB içine koyacağınız modlu PAK dosyasını 👉 #ALOL TOOL / Obb-Tools / Repacked-Pak klasörüne atın.\n\n"
            "3. [3. OBB YENİDEN KAPAT] butonuna basın. Birebir orijinal boyutunda imzalanmış hazır .obb dosyanız 👉 #ALOL TOOL / Obb-Tools / Repacked-Obb içine çıkar!"
        ),
    },
    "EN": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (ADD NEW FILES & FOLDERS)",
        "SEND_BTN": "SEND ↵",
        "INPUT_PLACEHOLDER": "Input / Choice (type here and tap SEND if prompted)...",
        "DONE_MSG": "✔ OPERATION COMPLETE! Tap '← Back' at the bottom to return.",
        "GUIDE_MAIN": (
            "📌 #ALOL TOOL STEP-BY-STEP USER GUIDE:\n\n"
            "1. Open the #ALOL TOOL folder on your device storage (all tool folders use clean, clear English names inside #ALOL TOOL).\n\n"
            "2. Place your original .pak file (e.g. game_patch_4.6.0.21525.pak) into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "3. Place modified existing files into 👉 Pak-Tools / Edited-Pak-Files, or place brand-new files with your custom folder structure into 👉 Pak-Tools / Custom-Repack-Files.\n\n"
            "4. Select a category below. All repacked .pak files are saved directly to 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!"
        ),
        "GUIDE_PAK_MENU": (
            "📌 PAK-TOOLS DETAILED USER GUIDE:\n\n"
            "1. Place your original .pak file (such as game_patch) into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. To replace existing files in the PAK, put your edited files into 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files and choose [1. EM=47 Repack] or [3. 1:1 Repack].\n\n"
            "3. To inject brand-new files that do NOT exist in the original PAK (or use a custom internal PAK directory path), put them into 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files and choose [2. Custom Repack].\n\n"
            "4. Once finished, your ready-to-use .pak file will be in 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!"
        ),
        "GUIDE_EM47": (
            "📌 HOW TO USE EM=47 REPACK (SM4 EM=47 ENGINE):\n\n"
            "1. Place your original .pak file (e.g. game_patch_4.6.0.21525.pak) into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. Place your edited files (file_util.lua, .uexp, .dat, etc.) into 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files (or Lua-Tools / Editted-Lua-File).\n\n"
            "3. Tap [Button 1] to repack with the original PAK filename, or tap [Button 2] to repack and sign with a custom PAK name (e.g. res_attc_...).\n\n"
            "4. Every modified entry is encrypted with EM=47 (SM4 + LCG block permutation) and saved to 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!"
        ),
        "GUIDE_CUSTOM_REPACK": (
            "📌 CUSTOM REPACK GUIDE (INJECT NEW FILES & CUSTOM FOLDER PATHS):\n\n"
            "1. Place your base original .pak file (game_patch, etc.) into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. Place the new or modified files you want to add into 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files.\n\n"
            "3. There are 2 easy ways to control which folder your file is placed inside the PAK:\n"
            "   • Method A: Create the exact subfolders inside Custom-Repack-Files (e.g. Custom-Repack-Files / ShadowTrackerExtra / Content / Script / client / new_mod.lua).\n"
            "   • Method B: Put the file directly in Custom-Repack-Files and type the target internal PAK folder path in the box below!\n\n"
            "4. Tap EM=47 Custom Repack or Standard Custom Repack below. Your new .pak will be saved in 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!"
        ),
        "GUIDE_1TO1": (
            "📌 ORIGINAL 1:1 REPACK GUIDE:\n\n"
            "1. Place your original .pak file into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. Place your modified files (any size is supported) into 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files.\n\n"
            "3. Tap EM=47 1:1 Repack or Standard 1:1 Repack below.\n\n"
            "4. Your finished .pak file will be saved in 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!"
        ),
        "GUIDE_CUSTOM_NAME": (
            "📌 CUSTOM NAMED PAK BUILDER GUIDE:\n\n"
            "1. Place your original .pak file into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. Place your modified files into 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files.\n\n"
            "3. Enter your desired PAK filename below (e.g. res_attc_4.6.0.21525.pak). The UTF-32LE CRC32 stem_hash signature is automatically signed to prevent .corrupted errors!\n\n"
            "4. Your custom-named .pak file will be saved in 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!"
        ),
        "GUIDE_UNPACK": (
            "📌 UNPACK ALL FILES GUIDE:\n\n"
            "1. Place the .pak file you want to unpack into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. Tap the .pak file button in the list below.\n\n"
            "3. All extracted files and folders will be saved in 👉 #ALOL TOOL / Pak-Tools / Unpacked-Pak-Files!"
        ),
        "GUIDE_SINGLE": (
            "📌 SINGLE FILE EXTRACTOR GUIDE:\n\n"
            "1. Place the source .pak file into 👉 #ALOL TOOL / Pak-Tools / Original-Pak.\n\n"
            "2. Type the file name(s) you want to extract in the box below (e.g. file_util.lua, comma-separated).\n\n"
            "3. Tap [EXTRACT FILES NOW]. Extracted files are saved to 👉 #ALOL TOOL / Pak-Tools / Single-Extracted-Files!"
        ),
        "GUIDE_ENC_MENU": (
            "📌 PAK ENCRYPTION & ANALYSIS GUIDE:\n\n"
            "1. To lock/encrypt a .pak file signature so others cannot unpack it, use 👉 #ALOL TOOL / Pak-Encrypt-Tools / Input-Pak.\n\n"
            "2. To compare a modded .pak against an original .pak and dump all modified files, use 👉 #ALOL TOOL / Pak-Analyze-Tools.\n\n"
            "3. Select your desired operation below."
        ),
        "GUIDE_PAK_ENC": (
            "📌 ADVANCED PAK ENCRYPTION GUIDE:\n\n"
            "1. Place the .pak file you want to lock into 👉 #ALOL TOOL / Pak-Encrypt-Tools / Input-Pak.\n\n"
            "2. Choose an intensity level (1-10) for Custom Encryption, or place the clean reference PAK in 👉 Input-Pak / Original-Backup-Pak to restore a signature.\n\n"
            "3. Locked .pak files are saved to 👉 #ALOL TOOL / Pak-Encrypt-Tools / Encrypted-Pak!"
        ),
        "GUIDE_ANALYZE": (
            "📌 PAK ANALYZE & MOD EXTRACTOR GUIDE:\n\n"
            "1. Place the clean original .pak file into 👉 #ALOL TOOL / Pak-Analyze-Tools / Original-Pak.\n\n"
            "2. Place the modded .pak file (with the same filename) into 👉 #ALOL TOOL / Pak-Analyze-Tools / Modded-Pak.\n\n"
            "3. Tap [1. DEEP SCAN & AUTO EXTRACT MODS] below.\n\n"
            "4. All modified files will be automatically extracted to 👉 #ALOL TOOL / Pak-Analyze-Tools / Extracted-Mods!"
        ),
        "GUIDE_LUA_SKIN": (
            "📌 LUA-TOOLS & SKIN-TOOLS GUIDE:\n\n"
            "1. Select [1. LUA MODDING TOOL] to decompile (Unpack-Lua), edit (Editted-Lua-File), recompile, or repack Lua scripts into PAK.\n\n"
            "2. Select [2. LUA ENCRYPT] to obfuscate (Lua-Encrypted) or deobfuscate (Lua-Decrypted) Lua source files.\n\n"
            "3. Select [3. AUTO SKIN_TOOL] for automated skin, hit-effect, and lobby modding."
        ),
        "GUIDE_LUA_MOD": (
            "📌 LUA-TOOLS DETAILED USER GUIDE:\n\n"
            "1. Unpack / Decompile Lua: Put compiled .lua files into 👉 #ALOL TOOL / Lua-Tools / Original-Lua and tap [1. Unpack-Lua]. Readable .lua files are saved to 👉 Lua-Tools / Unpack-Lua!\n\n"
            "2. Recompile Edited Lua: Put your edited .lua files into 👉 #ALOL TOOL / Lua-Tools / Editted-Lua-File and tap [2. Recompile]. Compiled files are saved to 👉 Lua-Tools / Repack-Lua-Result!\n\n"
            "3. Repack Lua into PAK: Put your base PAK in 👉 Pak-Tools / Original-Pak and your edited Lua in 👉 Lua-Tools / Editted-Lua-File, then tap [3. EM=47 Repack] or [4. Custom Repack]!"
        ),
        "GUIDE_LUA_OBF": (
            "📌 LUA ENCRYPTED / DECRYPTED (OBFUSCATOR) GUIDE:\n\n"
            "1. Place the readable .lua file you want to encrypt into 👉 #ALOL TOOL / Lua-Tools / Editted-Lua-File and tap [1. Lua-Encrypted].\n\n"
            "2. Your obfuscated .lua file will be saved in 👉 #ALOL TOOL / Lua-Tools / Lua-Encrypted!\n\n"
            "3. To decrypt an obfuscated file, place it in 👉 Lua-Tools / Lua-Encrypted and tap [2. Lua-Decrypted] (Saved to 👉 Lua-Tools / Lua-Decrypted)."
        ),
        "GUIDE_SKIN": (
            "📌 SKIN-TOOLS USER GUIDE:\n\n"
            "1. Tap the top button to switch between BGMI_SKIN and PUBG_SKIN profiles.\n\n"
            "2. Edit modskin.txt inside #ALOL TOOL / Skin-Tools with your skin ID pairs.\n\n"
            "3. Run any modding module below and finish by tapping [6. SYNC ALL OUTPUTS TO FINAL FOLDER]."
        ),
        "GUIDE_SYS_MENU": (
            "📌 CREDIT-TEXT-TOOLS & OBB-TOOLS GUIDE:\n\n"
            "1. Tap [1. ADD OBB CREDITS] to unpack and edit in-game text strings (.uexp / .uasset).\n\n"
            "2. Tap [2. ANTIRESET OBB TOOL] to unpack and rezip large .obb archives with exact byte-size matching."
        ),
        "GUIDE_CREDIT": (
            "📌 CREDIT-TEXT-TOOLS (UEXP STRING EDITOR) GUIDE:\n\n"
            "1. Place LocalizationText_en.uexp or .uasset into 👉 #ALOL TOOL / Credit-Text-Tools / Original-Uexp.\n\n"
            "2. Tap [1. UNPACK UEXP TO JSON], then edit the generated .json file inside Original-Uexp.\n\n"
            "3. Tap [2. REPACK JSON TO UEXP]. Your modded file is saved to 👉 Credit-Text-Tools / Edited-Uexp (and automatically copied to Pak-Tools / Edited-Pak-Files)!"
        ),
        "GUIDE_OBB": (
            "📌 OBB-TOOLS (ANTIRESET OBB) GUIDE:\n\n"
            "1. Place your original .obb archive into 👉 #ALOL TOOL / Obb-Tools / Original-Obb and tap [1. UNZIP OBB] (Extracted to Unpacked-Obb).\n\n"
            "2. Place your repacked .pak file into 👉 #ALOL TOOL / Obb-Tools / Repacked-Pak.\n\n"
            "3. Tap [3. REZIP OBB]. Your size-matched .obb archive will be saved to 👉 #ALOL TOOL / Obb-Tools / Repacked-Obb!"
        ),
    },
}

SCREEN_GUIDES_OTHER_LANGS = {
    "AZ": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (YENİ FAYL VƏ QOVLUQ ƏLAVƏ ET)",
        "SEND_BTN": "GÖNDƏR ↵",
        "INPUT_PLACEHOLDER": "Seçim / Giriş (tələb olunarsa bura yazıb GÖNDƏR toxunun)...",
        "DONE_MSG": "✔ ƏMƏLİYYAT TAMAMLANDI! Qayıtmaq üçün aşağıdakı '← Geri Qayıt' düyməsinə toxunun.",
        " s1": "1. Cihazınızdakı #ALOL TOOL qovluğunu açın. Orijinal .pak faylınızı (game_patch və s.) 👉 #ALOL TOOL / Pak-Tools / Original-Pak qovluğuna atın.",
        "s2": "2. Dəyişdirilmiş faylları 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files qovluğuna, yeni faylları və xüsusi qovluq yollarını isə 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files qovluğuna atın.",
        "s3": "3. Lua fayllarını açmaq üçün 👉 #ALOL TOOL / Lua-Tools / Original-Lua (çıxış: Unpack-Lua), redaktə edilmiş Lua üçün 👉 Lua-Tools / Editted-Lua-File (şifrəli çıxış: Lua-Encrypted) istifadə edin.",
        "s4": "4. Aşağıdakı düymədən əməliyyatı başladın. Hazır .pak faylınız 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak qovluğuna çıxacaq!",
    },
    "RU": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (ДОБАВИТЬ НОВЫЕ ФАЙЛЫ И ПАПКИ)",
        "SEND_BTN": "ОТПРАВИТЬ ↵",
        "INPUT_PLACEHOLDER": "Ввод / Выбор (введите значение и нажмите ОТПРАВИТЬ)...",
        "DONE_MSG": "✔ ОПЕРАЦИЯ ЗАВЕРШЕНА! Нажмите '← Назад' внизу для возврата.",
        "s1": "1. Откройте папку #ALOL TOOL в памяти устройства. Поместите оригинальный .pak файл (например game_patch) в 👉 #ALOL TOOL / Pak-Tools / Original-Pak.",
        "s2": "2. Измененные файлы поместите в 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files, а новые файлы (со своей структурой папок внутри PAK) — в 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files.",
        "s3": "3. Для работы с Lua используйте 👉 #ALOL TOOL / Lua-Tools: Original-Lua -> Unpack-Lua (декомпиляция), Editted-Lua-File -> Repack-Lua-Result / Lua-Encrypted.",
        "s4": "4. Нажмите нужную кнопку ниже. Готовый запакованный .pak файл появится в 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!",
    },
    "AR": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (إضافة ملفات ومجلدات جديدة)",
        "SEND_BTN": "إرسال ↵",
        "INPUT_PLACEHOLDER": "إدخال / اختيار (اكتب هنا واضغط إرسال)...",
        "DONE_MSG": "✔ تمت العملية بنجاح! اضغط على '← رجوع' بالأسفل للعودة.",
        "s1": "1. افتح مجلد #ALOL TOOL في جهازك، وضع ملف .pak الأصلي (مثل game_patch) داخل 👉 #ALOL TOOL / Pak-Tools / Original-Pak.",
        "s2": "2. ضع الملفات المعدلة في 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files، أو ضع الملفات الجديدة مع مسار المجلد المخصص داخل 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files.",
        "s3": "3. لأدوات Lua استخدم 👉 #ALOL TOOL / Lua-Tools (Original-Lua -> Unpack-Lua و Editted-Lua-File -> Lua-Encrypted).",
        "s4": "4. اضغط على الزر المطلوب بالأسفل، وسيظهر ملف .pak الجاهز داخل 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!",
    },
    "DE": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (NEUE DATEIEN & ORDNER HINZUFÜGEN)",
        "SEND_BTN": "SENDEN ↵",
        "INPUT_PLACEHOLDER": "Eingabe / Auswahl...",
        "DONE_MSG": "✔ VORGANG ABGESCHLOSSEN! Tippen Sie unten auf '← Zurück'.",
        "s1": "1. Öffnen Sie den Ordner #ALOL TOOL und legen Sie Ihre originale .pak-Datei (z.B. game_patch) in 👉 #ALOL TOOL / Pak-Tools / Original-Pak ab.",
        "s2": "2. Legen Sie bearbeitete Dateien in 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files oder neue Dateien mit eigener Ordnerstruktur in 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files ab.",
        "s3": "3. Für Lua-Dateien nutzen Sie 👉 #ALOL TOOL / Lua-Tools (Original-Lua -> Unpack-Lua, Editted-Lua-File -> Lua-Encrypted).",
        "s4": "4. Wählen Sie unten eine Aktion. Die fertige .pak-Datei wird in 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak gespeichert!",
    },
    "ES": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (AÑADIR NUEVOS ARCHIVOS Y CARPETAS)",
        "SEND_BTN": "ENVIAR ↵",
        "INPUT_PLACEHOLDER": "Entrada / Selección...",
        "DONE_MSG": "✔ ¡OPERACIÓN COMPLETADA! Toque '← Atrás' abajo para volver.",
        "s1": "1. Abra la carpeta #ALOL TOOL y coloque su archivo .pak original (ej. game_patch) en 👉 #ALOL TOOL / Pak-Tools / Original-Pak.",
        "s2": "2. Coloque los archivos modificados en 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files, o archivos nuevos con su propia ruta de carpetas en 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files.",
        "s3": "3. Para Lua use 👉 #ALOL TOOL / Lua-Tools (Original-Lua -> Unpack-Lua, Editted-Lua-File -> Lua-Encrypted).",
        "s4": "4. Toque el botón deseado abajo. ¡Su archivo .pak listo aparecerá en 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!",
    },
    "FR": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (AJOUTER FICHIERS & DOSSIERS)",
        "SEND_BTN": "ENVOYER ↵",
        "INPUT_PLACEHOLDER": "Entrée / Choix...",
        "DONE_MSG": "✔ OPÉRATION TERMINÉE ! Touchez '← Retour' en bas.",
        "s1": "1. Ouvrez le dossier #ALOL TOOL et placez votre fichier .pak original (ex: game_patch) dans 👉 #ALOL TOOL / Pak-Tools / Original-Pak.",
        "s2": "2. Placez vos fichiers modifiés dans 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files, ou de nouveaux fichiers avec vos sous-dossiers dans 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files.",
        "s3": "3. Pour Lua utilisez 👉 #ALOL TOOL / Lua-Tools (Original-Lua -> Unpack-Lua, Editted-Lua-File -> Lua-Encrypted).",
        "s4": "4. Appuyez sur le bouton souhaité ci-dessous. Le fichier .pak final sera enregistré dans 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak !",
    },
    "PT": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (ADICIONAR NOVOS ARQUIVOS E PASTAS)",
        "SEND_BTN": "ENVIAR ↵",
        "INPUT_PLACEHOLDER": "Entrada / Escolha...",
        "DONE_MSG": "✔ OPERAÇÃO CONCLUÍDA! Toque em '← Voltar' abaixo.",
        "s1": "1. Abra a pasta #ALOL TOOL e coloque seu arquivo .pak original (ex: game_patch) em 👉 #ALOL TOOL / Pak-Tools / Original-Pak.",
        "s2": "2. Coloque arquivos editados em 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files, ou novos arquivos com sua estrutura de pastas em 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files.",
        "s3": "3. Para Lua use 👉 #ALOL TOOL / Lua-Tools (Original-Lua -> Unpack-Lua, Editted-Lua-File -> Lua-Encrypted).",
        "s4": "4. Toque no botão desejado abaixo. Seu arquivo .pak pronto sairá em 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak!",
    },
    "HI": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (नई फ़ाइलें और फ़ोल्डर जोड़ें)",
        "SEND_BTN": "भेजें ↵",
        "INPUT_PLACEHOLDER": "इनपुट / विकल्प यहाँ लिखें...",
        "DONE_MSG": "✔ प्रक्रिया पूरी हुई! वापस जाने के लिए नीचे '← वापस' पर टैप करें।",
        "s1": "1. अपने फ़ोन में #ALOL TOOL फ़ोल्डर खोलें और अपनी ओरिजिनल .pak फ़ाइल (जैसे game_patch) को 👉 #ALOL TOOL / Pak-Tools / Original-Pak में रखें।",
        "s2": "2. बदली गई फ़ाइलों को 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files में रखें, या नई फ़ाइलों को अपने कस्टम फ़ोल्डर पथ के साथ 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files में रखें।",
        "s3": "3. Lua के लिए 👉 #ALOL TOOL / Lua-Tools का उपयोग करें (Original-Lua -> Unpack-Lua, Editted-Lua-File -> Lua-Encrypted)।",
        "s4": "4. नीचे दिए गए बटन पर टैप करें। आपकी तैयार .pak फ़ाइल 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak में सेव हो जाएगी!",
    },
    "UR": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (نئی فائلیں اور فولڈر شامل کریں)",
        "SEND_BTN": "ارسال ↵",
        "INPUT_PLACEHOLDER": "ان پٹ / انتخاب یہاں درج کریں...",
        "DONE_MSG": "✔ آپریشن مکمل ہو گیا! واپس جانے کے لیے نیچے '← واپس' پر ٹیپ کریں۔",
        "s1": "1. اپنے فون میں #ALOL TOOL فولڈر کھولیں اور اصل .pak فائل (جیسے game_patch) کو 👉 #ALOL TOOL / Pak-Tools / Original-Pak میں رکھیں۔",
        "s2": "2. ترمیم شدہ فائلوں کو 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files میں رکھیں، یا نئی فائلوں کو اپنے فولڈر پاتھ کے ساتھ 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files میں رکھیں۔",
        "s3": "3. Lua فائلوں کے لیے 👉 #ALOL TOOL / Lua-Tools استعمال کریں (Original-Lua -> Unpack-Lua، Editted-Lua-File -> Lua-Encrypted)۔",
        "s4": "4. نیچے بٹن پر ٹیپ کریں۔ آپ کی تیار .pak فائل 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak میں محفوظ ہو جائے گی!",
    },
    "ZH": {
        "OPT_CUSTOM_REPACK": "CUSTOM REPACK (添加新文件与自定义目录)",
        "SEND_BTN": "发送 ↵",
        "INPUT_PLACEHOLDER": "输入 / 选择...",
        "DONE_MSG": "✔ 操作完成！点击底部的 '← 返回' 按钮返回。",
        "s1": "1. 打开设备存储中的 #ALOL TOOL 文件夹，将原始 .pak 文件（如 game_patch）放入 👉 #ALOL TOOL / Pak-Tools / Original-Pak。",
        "s2": "2. 将修改后的文件放入 👉 #ALOL TOOL / Pak-Tools / Edited-Pak-Files；若要添加原 PAK 中不存在的新文件或自定义 PAK 内部目录结构，请放入 👉 #ALOL TOOL / Pak-Tools / Custom-Repack-Files。",
        "s3": "3. Lua 工具请使用 👉 #ALOL TOOL / Lua-Tools（Original-Lua -> Unpack-Lua 解包，Editted-Lua-File -> Lua-Encrypted 加密）。",
        "s4": "4. 点击下方按钮开始执行，打包完成的 .pak 文件将输出到 👉 #ALOL TOOL / Pak-Tools / Repacked-Pak！",
    },
}

def get_screen_guide(guide_key: str) -> str:
    lang = CURRENT_LANGUAGE if CURRENT_LANGUAGE in TRANSLATIONS else "TR"
    if lang in SCREEN_GUIDES_I18N and guide_key in SCREEN_GUIDES_I18N[lang]:
        return _clean_termux_glyphs(SCREEN_GUIDES_I18N[lang][guide_key])
    if lang in SCREEN_GUIDES_OTHER_LANGS:
        d = SCREEN_GUIDES_OTHER_LANGS[lang]
        if guide_key in d:
            return _clean_termux_glyphs(d[guide_key])
        s1 = d.get("s1") or d.get(" s1", "")
        s2 = d.get("s2", "")
        s3 = d.get("s3", "")
        s4 = d.get("s4", "")
        return _clean_termux_glyphs(f"{s1}\n\n{s2}\n\n{s3}\n\n{s4}")
    return _clean_termux_glyphs(SCREEN_GUIDES_I18N["EN"].get(guide_key, SCREEN_GUIDES_I18N["TR"].get(guide_key, "")))

UI_CARD_LABELS_I18N = {
    "TR": {
        "FIXED_WS": "Sabit Çalışma Klasörü (Fixed workspace)",
        "STORAGE_OK": "● Depolama erişimi aktif (Storage access granted)",
        "CHOOSE_BTN": "Seç (Choose)",
        "NOT_SELECTED": "Seçilmedi (Not selected)",
        "SELECTED_COUNT": "✔ {count} dosya seçildi: {names}",
        "FIXED_EDIT_DIR": "Düzenlenen Dosya Klasörü (Fixed edit directory)",
        "FIXED_OUT_DIR": "Çıktı Klasörü (Fixed output directory)",
        "MODAL_CANCEL": "İptal",
        "MODAL_OK": "Tamam",
        "MODAL_ALL": "Tümünü Seç / Kaldır",
        "MODAL_EMPTY": "Bu klasörde henüz uygun dosya yok:",
        "UNPACK_TITLE": "PAK Unpack (Paket Aç)",
        "UNPACK_SUB": "PAK -> files",
        "UNPACK_CHOOSE_TITLE": "PAK dosyalarını seç · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Sadece .lua dosyalarını çıkart (Decrypt .lua files only)",
        "UNPACK_OPT_DECOMP": "Lua'ları ayrıca decompile et ve bytecode ile değiştir",
        "UNPACK_RUN_BTN": "Unpack PAK (Paketi Aç)",
        "REPACK_TITLE": "PAK Repack (Paketle)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Orijinal PAK dosyasını seç · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Paketlenmesi istenen dosyaları seç · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Seçilmezse klasördeki tüm düzenlenmiş dosyalar kullanılır",
        "REPACK_ENABLE_CUSTOM": "Özel PAK Repack'i etkinleştir (Enable custom PAK repacking)",
        "REPACK_MODE_1": "1. Yolları index.csv / mevcut PAK indeksi ile eşleştir",
        "REPACK_MODE_2": "2. EDITTED / Custom-Repack-Files klasör yapısını kullan",
        "REPACK_FORCE_EM47": "EM=47 (SM4 + LCG Permütasyon) Şifrelemesini Zorla",
        "REPACK_VERIFY_PAK": "PUBG Motoru PAK Doğrulama Sistemi (Stem-Hash + SHA-1 + ZSTD/SM4 Testi)",
        "REPACK_RUN_BTN": "Repack PAK (Paketle)",
        "LUADEC_TITLE": "LUA Decompile (Lua Aç)",
        "LUADEC_SUB": "bytecode -> Lua source",
        "LUADEC_CHOOSE": "Lua dosyalarını seç · Original-Lua",
        "LUADEC_RUN_BTN": "Decompile Lua (Lua Aç)",
        "LUACOMP_TITLE": "LUA Compile (Lua Derle & Koruma)",
        "LUACOMP_SUB": "Lua source -> bytecode",
        "LUACOMP_CHOOSE": "Lua dosyalarını seç · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Derleme Ayarları (Compile settings)",
        "LUACOMP_SETTINGS_SUB": "Bir ön ayar seçin veya her öğeyi dokunarak ayarlayın.",
        "LUACOMP_CODE_PROT": "Kod Koruması (Code protection)",
        "LUACOMP_TEXT_PROT": "Metin Koruması (Text protection)",
        "LUACOMP_PADDING": "Dosya Dolgusu (File padding)",
        "LUACOMP_EXTRA": "Ekstra Koruma (Extra protection)",
        "LUACOMP_DECOYS": "Sahte Kod Ekle (Add decoys)",
        "LUACOMP_ANTIDEC": "Decompiler Koruması (Decompiler protection)",
        "LUACOMP_RUN_BTN": "Compile Lua (Lua Derle)",
        "TOOLS_HEADER": "ARAÇLAR (TOOLS)",
    },
    "EN": {
        "FIXED_WS": "Fixed workspace",
        "STORAGE_OK": "● Storage access granted",
        "CHOOSE_BTN": "Choose",
        "NOT_SELECTED": "Not selected",
        "SELECTED_COUNT": "✔ {count} selected: {names}",
        "FIXED_EDIT_DIR": "Fixed edit directory",
        "FIXED_OUT_DIR": "Fixed output directory",
        "MODAL_CANCEL": "Cancel",
        "MODAL_OK": "OK",
        "MODAL_ALL": "Select All / Clear",
        "MODAL_EMPTY": "No matching files found in this folder:",
        "UNPACK_TITLE": "PAK Unpack",
        "UNPACK_SUB": "PAK -> files",
        "UNPACK_CHOOSE_TITLE": "Choose PAK files · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Decrypt .lua files only",
        "UNPACK_OPT_DECOMP": "Also decompile Lua and replace the original bytecode",
        "UNPACK_RUN_BTN": "Unpack PAK",
        "REPACK_TITLE": "PAK Repack",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Choose original PAK files · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Choose edited files · Edited-Pak-Files / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "If none selected, all files in edit folder will be used",
        "REPACK_ENABLE_CUSTOM": "Enable custom PAK repacking",
        "REPACK_MODE_1": "1. Match paths using index.csv / PAK index",
        "REPACK_MODE_2": "2. Use the EDITTED / Custom-Repack-Files directory structure",
        "REPACK_FORCE_EM47": "Force EM=47 (SM4 + LCG Permutation) Encryption",
        "REPACK_VERIFY_PAK": "PUBG Engine PAK Verification (Stem-Hash + SHA-1 + ZSTD/SM4 Check)",
        "REPACK_RUN_BTN": "Repack PAK",
        "LUADEC_TITLE": "LUA Decompile",
        "LUADEC_SUB": "bytecode -> Lua source",
        "LUADEC_CHOOSE": "Choose Lua files · Original-Lua",
        "LUADEC_RUN_BTN": "Decompile Lua",
        "LUACOMP_TITLE": "LUA Compile",
        "LUACOMP_SUB": "Lua source -> bytecode",
        "LUACOMP_CHOOSE": "Choose Lua files · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Compile settings",
        "LUACOMP_SETTINGS_SUB": "Choose a preset or adjust each item.",
        "LUACOMP_CODE_PROT": "Code protection",
        "LUACOMP_TEXT_PROT": "Text protection",
        "LUACOMP_PADDING": "File padding",
        "LUACOMP_EXTRA": "Extra protection",
        "LUACOMP_DECOYS": "Add decoys",
        "LUACOMP_ANTIDEC": "Decompiler protection",
        "LUACOMP_RUN_BTN": "Compile Lua",
        "TOOLS_HEADER": "TOOLS",
    },
}

UI_CARD_LABELS_I18N.update({
    "AZ": {
        "FIXED_WS": "Sabit İş Qovluğu (Fixed workspace)",
        "STORAGE_OK": "● Yaddaş icazəsi aktivdir (Storage access granted)",
        "CHOOSE_BTN": "Seç (Choose)",
        "NOT_SELECTED": "Seçilməyib (Not selected)",
        "SELECTED_COUNT": "✔ {count} fayl seçildi: {names}",
        "FIXED_EDIT_DIR": "Redaktə Qovluğu (Fixed edit directory)",
        "FIXED_OUT_DIR": "Çıxış Qovluğu (Fixed output directory)",
        "MODAL_CANCEL": "Ləğv et",
        "MODAL_OK": "Təsdiqlə",
        "MODAL_ALL": "Hamısını Seç / Təmizlə",
        "MODAL_EMPTY": "Bu qovluqda uyğun fayl tapılmadı:",
        "UNPACK_TITLE": "PAK Unpack (Paketi Aç)",
        "UNPACK_SUB": "PAK -> fayllar",
        "UNPACK_CHOOSE_TITLE": "PAK fayllarını seçin · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Yalnız .lua fayllarını çıxart (Decrypt .lua files only)",
        "UNPACK_OPT_DECOMP": "Lua fayllarını həmçinin dekompilyasiya et və baytkodla əvəzlə",
        "UNPACK_RUN_BTN": "Unpack PAK (Paketi Aç)",
        "REPACK_TITLE": "PAK Repack (Paketlə)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Orijinal PAK faylını seçin · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Redaktə edilmiş faylları seçin · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Seçilməzsə, qovluqdakı bütün fayllar istifadə olunacaq",
        "REPACK_ENABLE_CUSTOM": "Xüsusi PAK Repack rejimini aktivləşdir",
        "REPACK_MODE_1": "1. Yolları index.csv / PAK indeksi ilə uyğunlaşdır",
        "REPACK_MODE_2": "2. EDITTED / Custom-Repack-Files qovluq strukturunu istifadə et",
        "REPACK_FORCE_EM47": "EM=47 (SM4 + LCG Permutasiya) Şifrələməsini Məcbur Et",
        "REPACK_RUN_BTN": "Repack PAK (Paketlə)",
        "LUADEC_TITLE": "LUA Decompile & Decrypt (Lua Aç & Şifrə Çöz)",
        "LUADEC_SUB": "Baytkod / Şifrəli Lua -> Açıq Lua Mənbə Kodu",
        "LUADEC_CHOOSE": "Lua fayllarını seçin · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Decompile / Decrypt Lua (Başlat)",
        "LUACOMP_TITLE": "LUA Compile & Encrypt (Lua Derlə & Şifrələ)",
        "LUACOMP_SUB": "Açıq Lua Kodu -> T24 Baytkod & Obfuskasiya",
        "LUACOMP_CHOOSE": "Lua fayllarını seçin · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Derləmə və Qoruma Tənzimləmələri",
        "LUACOMP_SETTINGS_SUB": "Hazır profil seçin və ya hər parametri toxunaraq tənzimləyin.",
        "LUACOMP_CODE_PROT": "Kod Qorunması (Code protection)",
        "LUACOMP_TEXT_PROT": "Mətn Şifrələməsi (Text protection / Obfuscator)",
        "LUACOMP_PADDING": "Fayl Doldurulması (File padding)",
        "LUACOMP_EXTRA": "Əlavə Qoruma (Extra protection)",
        "LUACOMP_DECOYS": "Saxta Kod Əlavə Et (Add decoys)",
        "LUACOMP_ANTIDEC": "Dekompilyator Qorunması (Anti-Decompiler)",
        "LUACOMP_RUN_BTN": "Compile / Encrypt Lua (Başlat)",
        "TOOLS_HEADER": "ALƏTLƏR (TOOLS)",
    },
    "RU": {
        "FIXED_WS": "Рабочая папка (Fixed workspace)",
        "STORAGE_OK": "● Доступ к хранилищу предоставлен",
        "CHOOSE_BTN": "Выбрать",
        "NOT_SELECTED": "Не выбрано",
        "SELECTED_COUNT": "✔ Выбрано ({count}): {names}",
        "FIXED_EDIT_DIR": "Папка измененных файлов",
        "FIXED_OUT_DIR": "Папка вывода результатов",
        "MODAL_CANCEL": "Отмена",
        "MODAL_OK": "ОК",
        "MODAL_ALL": "Выбрать все / Сбросить",
        "MODAL_EMPTY": "В этой папке нет подходящих файлов:",
        "UNPACK_TITLE": "Распаковка PAK (PAK Unpack)",
        "UNPACK_SUB": "PAK -> файлы",
        "UNPACK_CHOOSE_TITLE": "Выберите PAK-файлы · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Извлечь и расшифровать только .lua файлы",
        "UNPACK_OPT_DECOMP": "Также декомпилировать Lua и заменить исходный байт-код",
        "UNPACK_RUN_BTN": "Распаковать PAK",
        "REPACK_TITLE": "Запаковка PAK (PAK Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Выберите оригинальный PAK · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Выберите измененные файлы · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Если не выбрано, используются все файлы из папки",
        "REPACK_ENABLE_CUSTOM": "Включить пользовательскую инжекцию новых файлов (Custom Repack)",
        "REPACK_MODE_1": "1. Сопоставить пути через index.csv / индекс PAK",
        "REPACK_MODE_2": "2. Использовать структуру папок EDITTED / Custom-Repack-Files",
        "REPACK_FORCE_EM47": "Принудительное шифрование EM=47 (SM4 + перестановка LCG)",
        "REPACK_RUN_BTN": "Запаковать PAK",
        "LUADEC_TITLE": "Декомпиляция и Дешифровка LUA",
        "LUADEC_SUB": "Байт-код / ENC_Lua -> Исходный код Lua",
        "LUADEC_CHOOSE": "Выберите файлы Lua · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Декомпилировать / Расшифровать Lua",
        "LUACOMP_TITLE": "Компиляция и Шифрование LUA",
        "LUACOMP_SUB": "Исходный код Lua -> Байт-код T24 и Обфускация",
        "LUACOMP_CHOOSE": "Выберите файлы Lua · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Настройки компиляции и защиты",
        "LUACOMP_SETTINGS_SUB": "Выберите пресет или настройте каждый параметр нажатием.",
        "LUACOMP_CODE_PROT": "Защита кода",
        "LUACOMP_TEXT_PROT": "Шифрование строк (Обфускатор)",
        "LUACOMP_PADDING": "Заполнение файла (Padding)",
        "LUACOMP_EXTRA": "Дополнительная защита",
        "LUACOMP_DECOYS": "Добавить ложный код (Decoys)",
        "LUACOMP_ANTIDEC": "Защита от декомпиляторов",
        "LUACOMP_RUN_BTN": "Скомпилировать / Зашифровать Lua",
        "TOOLS_HEADER": "ИНСТРУМЕНТЫ (TOOLS)",
    },
    "AR": {
        "FIXED_WS": "مجلد العمل الثابت",
        "STORAGE_OK": "● تم منح إذن الوصول إلى التخزين",
        "CHOOSE_BTN": "اختيار",
        "NOT_SELECTED": "غير محدد",
        "SELECTED_COUNT": "✔ تم تحديد {count}: {names}",
        "FIXED_EDIT_DIR": "مجلد الملفات المعدلة",
        "FIXED_OUT_DIR": "مجلد الإخراج النهائي",
        "MODAL_CANCEL": "إلغاء",
        "MODAL_OK": "موافق",
        "MODAL_ALL": "تحديد الكل / مسح",
        "MODAL_EMPTY": "لا توجد ملفات مطابقة في هذا المجلد:",
        "UNPACK_TITLE": "فك ضغط PAK (PAK Unpack)",
        "UNPACK_SUB": "PAK -> ملفات",
        "UNPACK_CHOOSE_TITLE": "اختر ملفات PAK · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "استخراج وفك تشفير ملفات .lua فقط",
        "UNPACK_OPT_DECOMP": "فك تجميع Lua أيضاً واستبدال البايت كود الأصلي",
        "UNPACK_RUN_BTN": "فك ضغط PAK الآن",
        "REPACK_TITLE": "إعادة حزم PAK (PAK Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "اختر ملف PAK الأصلي · Original-Pak",
        "REPACK_CHOOSE_EDIT": "اختر الملفات المعدلة · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "إذا لم يتم التحديد، سيتم استخدام كافة الملفات المعدلة",
        "REPACK_ENABLE_CUSTOM": "تفعيل إعادة الحزم المخصصة وإدراج ملفات جديدة",
        "REPACK_MODE_1": "1. مطابقة المسارات باستخدام index.csv / فهرس PAK",
        "REPACK_MODE_2": "2. استخدام هيكل مجلدات EDITTED / Custom-Repack-Files",
        "REPACK_FORCE_EM47": "فرض تشفير EM=47 (SM4 + تبديل كتل LCG)",
        "REPACK_RUN_BTN": "إعادة حزم PAK الآن",
        "LUADEC_TITLE": "فك تجميع وفك تشفير LUA",
        "LUADEC_SUB": "بايت كود / مشفر -> كود مصدر Lua",
        "LUADEC_CHOOSE": "اختر ملفات Lua · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "فك تجميع / فك تشفير Lua",
        "LUACOMP_TITLE": "تجميع وتشفير LUA",
        "LUACOMP_SUB": "كود مصدر Lua -> بايت كود T24 وحماية النص",
        "LUACOMP_CHOOSE": "اختر ملفات Lua · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "إعدادات التجميع والحماية",
        "LUACOMP_SETTINGS_SUB": "اختر إعداداً مسبقاً أو اضبط كل عنصر باللمس.",
        "LUACOMP_CODE_PROT": "حماية الكود",
        "LUACOMP_TEXT_PROT": "حماية النصوص (تشفير السلاسل)",
        "LUACOMP_PADDING": "حشو الملف (Padding)",
        "LUACOMP_EXTRA": "حماية إضافية",
        "LUACOMP_DECOYS": "إضافة أكواد تمويهية",
        "LUACOMP_ANTIDEC": "حماية ضد فك التجميع",
        "LUACOMP_RUN_BTN": "تجميع / تشفير Lua",
        "TOOLS_HEADER": "الأدوات (TOOLS)",
    },
    "DE": {
        "FIXED_WS": "Festes Arbeitsverzeichnis",
        "STORAGE_OK": "● Speicherzugriff gewährt",
        "CHOOSE_BTN": "Auswählen",
        "NOT_SELECTED": "Nicht ausgewählt",
        "SELECTED_COUNT": "✔ {count} ausgewählt: {names}",
        "FIXED_EDIT_DIR": "Bearbeitungsverzeichnis",
        "FIXED_OUT_DIR": "Ausgabeverzeichnis",
        "MODAL_CANCEL": "Abbrechen",
        "MODAL_OK": "OK",
        "MODAL_ALL": "Alle auswählen / Löschen",
        "MODAL_EMPTY": "Keine passenden Dateien in diesem Ordner gefunden:",
        "UNPACK_TITLE": "PAK Entpacken",
        "UNPACK_SUB": "PAK -> Dateien",
        "UNPACK_CHOOSE_TITLE": "PAK-Dateien auswählen · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Nur .lua-Dateien entschlüsseln und extrahieren",
        "UNPACK_OPT_DECOMP": "Lua zusätzlich dekompilieren und Original-Bytecode ersetzen",
        "UNPACK_RUN_BTN": "PAK Entpacken",
        "REPACK_TITLE": "PAK Neuverpacken (Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Original-PAK auswählen · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Bearbeitete Dateien auswählen · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Ohne Auswahl werden alle Dateien im Ordner verwendet",
        "REPACK_ENABLE_CUSTOM": "Benutzerdefiniertes PAK-Repacking aktivieren",
        "REPACK_MODE_1": "1. Pfade über index.csv / PAK-Index abgleichen",
        "REPACK_MODE_2": "2. Ordnerstruktur aus EDITTED / Custom-Repack-Files nutzen",
        "REPACK_FORCE_EM47": "EM=47-Verschlüsselung (SM4 + LCG-Permutation) erzwingen",
        "REPACK_RUN_BTN": "PAK Neuverpacken",
        "LUADEC_TITLE": "LUA Dekompilieren & Entschlüsseln",
        "LUADEC_SUB": "Bytecode / Verschlüsselt -> Lua-Quellcode",
        "LUADEC_CHOOSE": "Lua-Dateien auswählen · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Lua Dekompilieren / Entschlüsseln",
        "LUACOMP_TITLE": "LUA Kompilieren & Verschlüsseln",
        "LUACOMP_SUB": "Lua-Quellcode -> T24-Bytecode & Schutz",
        "LUACOMP_CHOOSE": "Lua-Dateien auswählen · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Kompilierungs- und Schutzeinstellungen",
        "LUACOMP_SETTINGS_SUB": "Wählen Sie ein Profil oder passen Sie die Optionen an.",
        "LUACOMP_CODE_PROT": "Codeschutz",
        "LUACOMP_TEXT_PROT": "Textschutz (Obfuskation)",
        "LUACOMP_PADDING": "Dateiauffüllung (Padding)",
        "LUACOMP_EXTRA": "Zusätzlicher Schutz",
        "LUACOMP_DECOYS": "Täuschungscode hinzufügen (Decoys)",
        "LUACOMP_ANTIDEC": "Decompiler-Schutz",
        "LUACOMP_RUN_BTN": "Lua Kompilieren / Verschlüsseln",
        "TOOLS_HEADER": "WERKZEUGE (TOOLS)",
    },
    "ES": {
        "FIXED_WS": "Espacio de trabajo fijo",
        "STORAGE_OK": "● Acceso al almacenamiento concedido",
        "CHOOSE_BTN": "Elegir",
        "NOT_SELECTED": "No seleccionado",
        "SELECTED_COUNT": "✔ {count} seleccionados: {names}",
        "FIXED_EDIT_DIR": "Directorio de edición fijo",
        "FIXED_OUT_DIR": "Directorio de salida fijo",
        "MODAL_CANCEL": "Cancelar",
        "MODAL_OK": "Aceptar",
        "MODAL_ALL": "Seleccionar todo / Limpiar",
        "MODAL_EMPTY": "No se encontraron archivos compatibles en esta carpeta:",
        "UNPACK_TITLE": "Desempaquetar PAK",
        "UNPACK_SUB": "PAK -> archivos",
        "UNPACK_CHOOSE_TITLE": "Elegir archivos PAK · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Extraer y descifrar solo archivos .lua",
        "UNPACK_OPT_DECOMP": "También descompilar Lua y reemplazar el bytecode original",
        "UNPACK_RUN_BTN": "Desempaquetar PAK",
        "REPACK_TITLE": "Reempaquetar PAK",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Elegir archivos PAK originales · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Elegir archivos editados · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Si no se selecciona ninguno, se usarán todos los archivos editados",
        "REPACK_ENABLE_CUSTOM": "Habilitar reempaquetado personalizado de PAK",
        "REPACK_MODE_1": "1. Coincidir rutas mediante index.csv / índice PAK",
        "REPACK_MODE_2": "2. Usar la estructura de carpetas EDITTED / Custom-Repack-Files",
        "REPACK_FORCE_EM47": "Forzar cifrado EM=47 (SM4 + permutación LCG)",
        "REPACK_RUN_BTN": "Reempaquetar PAK",
        "LUADEC_TITLE": "Descompilar y Descifrar LUA",
        "LUADEC_SUB": "Bytecode / Cifrado -> Código fuente Lua",
        "LUADEC_CHOOSE": "Elegir archivos Lua · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Descompilar / Descifrar Lua",
        "LUACOMP_TITLE": "Compilar y Cifrar LUA",
        "LUACOMP_SUB": "Código fuente Lua -> Bytecode T24 y Protección",
        "LUACOMP_CHOOSE": "Elegir archivos Lua · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Ajustes de compilación y protección",
        "LUACOMP_SETTINGS_SUB": "Elija un ajuste preestablecido o toque cada opción.",
        "LUACOMP_CODE_PROT": "Protección de código",
        "LUACOMP_TEXT_PROT": "Protección de texto (Ofuscador)",
        "LUACOMP_PADDING": "Relleno de archivo (Padding)",
        "LUACOMP_EXTRA": "Protección adicional",
        "LUACOMP_DECOYS": "Añadir código señuelo (Decoys)",
        "LUACOMP_ANTIDEC": "Protección contra descompiladores",
        "LUACOMP_RUN_BTN": "Compilar / Cifrar Lua",
        "TOOLS_HEADER": "HERRAMIENTAS (TOOLS)",
    },
    "FR": {
        "FIXED_WS": "Espace de travail fixe",
        "STORAGE_OK": "● Accès au stockage accordé",
        "CHOOSE_BTN": "Choisir",
        "NOT_SELECTED": "Non sélectionné",
        "SELECTED_COUNT": "✔ {count} sélectionné(s) : {names}",
        "FIXED_EDIT_DIR": "Répertoire d'édition fixe",
        "FIXED_OUT_DIR": "Répertoire de sortie fixe",
        "MODAL_CANCEL": "Annuler",
        "MODAL_OK": "Valider",
        "MODAL_ALL": "Tout sélectionner / Effacer",
        "MODAL_EMPTY": "Aucun fichier correspondant dans ce dossier :",
        "UNPACK_TITLE": "Décompresser PAK (Unpack)",
        "UNPACK_SUB": "PAK -> fichiers",
        "UNPACK_CHOOSE_TITLE": "Choisir les fichiers PAK · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Extraire et déchiffrer uniquement les fichiers .lua",
        "UNPACK_OPT_DECOMP": "Décompiler aussi Lua et remplacer le bytecode d'origine",
        "UNPACK_RUN_BTN": "Décompresser PAK",
        "REPACK_TITLE": "Reconditionner PAK (Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Choisir le fichier PAK original · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Choisir les fichiers modifiés · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Si aucun n'est choisi, tous les fichiers du dossier seront utilisés",
        "REPACK_ENABLE_CUSTOM": "Activer le reconditionnement PAK personnalisé",
        "REPACK_MODE_1": "1. Faire correspondre les chemins via index.csv / index PAK",
        "REPACK_MODE_2": "2. Utiliser l'arborescence EDITTED / Custom-Repack-Files",
        "REPACK_FORCE_EM47": "Forcer le chiffrement EM=47 (SM4 + permutation LCG)",
        "REPACK_RUN_BTN": "Reconditionner PAK",
        "LUADEC_TITLE": "Décompiler et Déchiffrer LUA",
        "LUADEC_SUB": "Bytecode / Chiffré -> Code source Lua",
        "LUADEC_CHOOSE": "Choisir les fichiers Lua · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Décompiler / Déchiffrer Lua",
        "LUACOMP_TITLE": "Compiler et Chiffrer LUA",
        "LUACOMP_SUB": "Code source Lua -> Bytecode T24 & Protection",
        "LUACOMP_CHOOSE": "Choisir les fichiers Lua · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Paramètres de compilation et protection",
        "LUACOMP_SETTINGS_SUB": "Choisissez un préréglage ou ajustez chaque élément.",
        "LUACOMP_CODE_PROT": "Protection du code",
        "LUACOMP_TEXT_PROT": "Protection du texte (Obfuscateur)",
        "LUACOMP_PADDING": "Remplissage de fichier (Padding)",
        "LUACOMP_EXTRA": "Protection supplémentaire",
        "LUACOMP_DECOYS": "Ajouter des leurres (Decoys)",
        "LUACOMP_ANTIDEC": "Protection anti-décompilateur",
        "LUACOMP_RUN_BTN": "Compiler / Chiffrer Lua",
        "TOOLS_HEADER": "OUTILS (TOOLS)",
    },
    "PT": {
        "FIXED_WS": "Espaço de trabalho fixo",
        "STORAGE_OK": "● Acesso ao armazenamento concedido",
        "CHOOSE_BTN": "Escolher",
        "NOT_SELECTED": "Não selecionado",
        "SELECTED_COUNT": "✔ {count} selecionado(s): {names}",
        "FIXED_EDIT_DIR": "Diretório de edição fixo",
        "FIXED_OUT_DIR": "Diretório de saída fixo",
        "MODAL_CANCEL": "Cancelar",
        "MODAL_OK": "OK",
        "MODAL_ALL": "Selecionar tudo / Limpar",
        "MODAL_EMPTY": "Nenhum arquivo compatível encontrado nesta pasta:",
        "UNPACK_TITLE": "Descompactar PAK (Unpack)",
        "UNPACK_SUB": "PAK -> arquivos",
        "UNPACK_CHOOSE_TITLE": "Escolher arquivos PAK · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "Extrair e descriptografar apenas arquivos .lua",
        "UNPACK_OPT_DECOMP": "Também descompilar Lua e substituir o bytecode original",
        "UNPACK_RUN_BTN": "Descompactar PAK",
        "REPACK_TITLE": "Reempacotar PAK (Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "Escolher arquivos PAK originais · Original-Pak",
        "REPACK_CHOOSE_EDIT": "Escolher arquivos editados · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "Se nenhum for selecionado, todos os arquivos serão usados",
        "REPACK_ENABLE_CUSTOM": "Ativar reempacotamento personalizado de PAK",
        "REPACK_MODE_1": "1. Corresponder caminhos usando index.csv / índice PAK",
        "REPACK_MODE_2": "2. Usar a estrutura de pastas EDITTED / Custom-Repack-Files",
        "REPACK_FORCE_EM47": "Forçar criptografia EM=47 (SM4 + permutação LCG)",
        "REPACK_RUN_BTN": "Reempacotar PAK",
        "LUADEC_TITLE": "Descompilar e Descriptografar LUA",
        "LUADEC_SUB": "Bytecode / Criptografado -> Código-fonte Lua",
        "LUADEC_CHOOSE": "Escolher arquivos Lua · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Descompilar / Descriptografar Lua",
        "LUACOMP_TITLE": "Compilar e Criptografar LUA",
        "LUACOMP_SUB": "Código-fonte Lua -> Bytecode T24 e Proteção",
        "LUACOMP_CHOOSE": "Escolher arquivos Lua · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "Configurações de compilação e proteção",
        "LUACOMP_SETTINGS_SUB": "Escolha uma predefinição ou ajuste cada item.",
        "LUACOMP_CODE_PROT": "Proteção de código",
        "LUACOMP_TEXT_PROT": "Proteção de texto (Ofuscador)",
        "LUACOMP_PADDING": "Preenchimento de arquivo (Padding)",
        "LUACOMP_EXTRA": "Proteção extra",
        "LUACOMP_DECOYS": "Adicionar código chamariz (Decoys)",
        "LUACOMP_ANTIDEC": "Proteção contra descompilador",
        "LUACOMP_RUN_BTN": "Compilar / Criptografar Lua",
        "TOOLS_HEADER": "FERRAMENTAS (TOOLS)",
    },
    "HI": {
        "FIXED_WS": "निश्चित कार्यक्षेत्र (Fixed workspace)",
        "STORAGE_OK": "● स्टोरेज एक्सेस प्रदान किया गया",
        "CHOOSE_BTN": "चुनें",
        "NOT_SELECTED": "चयनित नहीं",
        "SELECTED_COUNT": "✔ {count} फ़ाइलें चुनी गईं: {names}",
        "FIXED_EDIT_DIR": "संपादन फ़ोल्डर",
        "FIXED_OUT_DIR": "आउटपुट फ़ोल्डर",
        "MODAL_CANCEL": "रद्द करें",
        "MODAL_OK": "ठीक है",
        "MODAL_ALL": "सभी चुनें / साफ़ करें",
        "MODAL_EMPTY": "इस फ़ोल्डर में कोई उपयुक्त फ़ाइल नहीं मिली:",
        "UNPACK_TITLE": "PAK अनपैक (PAK Unpack)",
        "UNPACK_SUB": "PAK -> फ़ाइलें",
        "UNPACK_CHOOSE_TITLE": "PAK फ़ाइलें चुनें · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "केवल .lua फ़ाइलें डिक्रिप्ट और एक्सट्रैक्ट करें",
        "UNPACK_OPT_DECOMP": "Lua को डीकंपाइल भी करें और बाइटकोड बदलें",
        "UNPACK_RUN_BTN": "PAK अनपैक करें",
        "REPACK_TITLE": "PAK रिपैक (PAK Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "ओरिजिनल PAK फ़ाइल चुनें · Original-Pak",
        "REPACK_CHOOSE_EDIT": "संपादित फ़ाइलें चुनें · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "यदि कुछ नहीं चुना गया, तो सभी संपादित फ़ाइलें उपयोग होंगी",
        "REPACK_ENABLE_CUSTOM": "कस्टम PAK रिपैकिंग सक्षम करें",
        "REPACK_MODE_1": "1. index.csv / PAK इंडेक्स से पथ मिलाएं",
        "REPACK_MODE_2": "2. EDITTED / Custom-Repack-Files फ़ोल्डर संरचना का उपयोग करें",
        "REPACK_FORCE_EM47": "EM=47 (SM4 + LCG क्रमचय) एन्क्रिप्शन लागू करें",
        "REPACK_RUN_BTN": "PAK रिपैक करें",
        "LUADEC_TITLE": "LUA डीकंपाइल और डिक्रिप्ट",
        "LUADEC_SUB": "बाइटकोड / एन्क्रिप्टेड -> Lua सोर्स कोड",
        "LUADEC_CHOOSE": "Lua फ़ाइलें चुनें · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Lua डीकंपाइल / डिक्रिप्ट करें",
        "LUACOMP_TITLE": "LUA कंपाइल और एन्क्रिप्ट",
        "LUACOMP_SUB": "Lua सोर्स कोड -> T24 बाइटकोड और सुरक्षा",
        "LUACOMP_CHOOSE": "Lua फ़ाइलें चुनें · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "कंपाइल और सुरक्षा सेटिंग्स",
        "LUACOMP_SETTINGS_SUB": "कोई प्रीसेट चुनें या प्रत्येक विकल्प को टैप करके बदलें।",
        "LUACOMP_CODE_PROT": "कोड सुरक्षा",
        "LUACOMP_TEXT_PROT": "टेक्स्ट सुरक्षा (Obfuscator)",
        "LUACOMP_PADDING": "फ़ाइल पैडिंग",
        "LUACOMP_EXTRA": "अतिरिक्त सुरक्षा",
        "LUACOMP_DECOYS": "डिकॉय कोड जोड़ें",
        "LUACOMP_ANTIDEC": "डीकंपाइलर सुरक्षा",
        "LUACOMP_RUN_BTN": "Lua कंपाइल / एन्क्रिप्ट करें",
        "TOOLS_HEADER": "टूल्स (TOOLS)",
    },
    "UR": {
        "FIXED_WS": "مخصوص ورک اسپیس فولڈر",
        "STORAGE_OK": "● اسٹوریج تک رسائی فعال ہے",
        "CHOOSE_BTN": "منتخب کریں",
        "NOT_SELECTED": "منتخب نہیں کیا گیا",
        "SELECTED_COUNT": "✔ {count} فائلیں منتخب ہوئیں: {names}",
        "FIXED_EDIT_DIR": "ترمیم شدہ فائلوں کا فولڈر",
        "FIXED_OUT_DIR": "آؤٹ پٹ فولڈر",
        "MODAL_CANCEL": "منسوخ کریں",
        "MODAL_OK": "ٹھیک ہے",
        "MODAL_ALL": "سب منتخب کریں / صاف کریں",
        "MODAL_EMPTY": "اس فولڈر میں کوئی مماثل فائل نہیں ملی:",
        "UNPACK_TITLE": "PAK ان پیک (PAK Unpack)",
        "UNPACK_SUB": "PAK -> فائلیں",
        "UNPACK_CHOOSE_TITLE": "PAK فائلیں منتخب کریں · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "صرف .lua فائلیں نکالیں اور ڈیکرپٹ کریں",
        "UNPACK_OPT_DECOMP": "Lua کو ڈی کمپائل بھی کریں اور بائٹ کوڈ بدلیں",
        "UNPACK_RUN_BTN": "PAK ان پیک کریں",
        "REPACK_TITLE": "PAK ری پیک (PAK Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "اصلی PAK فائل منتخب کریں · Original-Pak",
        "REPACK_CHOOSE_EDIT": "ترمیم شدہ فائلیں منتخب کریں · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "منتخب نہ کرنے پر فولڈر کی تمام فائلیں استعمال ہوں گی",
        "REPACK_ENABLE_CUSTOM": "کسٹم PAK ری پیکنگ فعال کریں",
        "REPACK_MODE_1": "1. index.csv / PAK انڈیکس کے ذریعے پاتھ ملائیں",
        "REPACK_MODE_2": "2. EDITTED / Custom-Repack-Files فولڈر اسٹرکچر استعمال کریں",
        "REPACK_FORCE_EM47": "EM=47 (SM4 + LCG) انکرپشن لازمی لگائیں",
        "REPACK_RUN_BTN": "PAK ری پیک کریں",
        "LUADEC_TITLE": "LUA ڈی کمپائل اور ڈیکرپٹ",
        "LUADEC_SUB": "بائٹ کوڈ / انکرپٹڈ -> Lua سورس کوڈ",
        "LUADEC_CHOOSE": "Lua فائلیں منتخب کریں · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "Lua ڈی کمپائل / ڈیکرپٹ کریں",
        "LUACOMP_TITLE": "LUA کمپائل اور انکرپٹ",
        "LUACOMP_SUB": "Lua سورس کوڈ -> T24 بائٹ کوڈ اور تحفظ",
        "LUACOMP_CHOOSE": "Lua فائلیں منتخب کریں · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "کمپائل اور سیکیورٹی سیٹنگز",
        "LUACOMP_SETTINGS_SUB": "پری سیٹ منتخب کریں یا ہر آئٹم کو ٹیپ کر کے ایڈجسٹ کریں۔",
        "LUACOMP_CODE_PROT": "کوڈ کا تحفظ",
        "LUACOMP_TEXT_PROT": "متن کا تحفظ (Obfuscator)",
        "LUACOMP_PADDING": "فائل پیڈنگ",
        "LUACOMP_EXTRA": "اضافی تحفظ",
        "LUACOMP_DECOYS": "ڈیکوئے کوڈ شامل کریں",
        "LUACOMP_ANTIDEC": "ڈی کمپائلر تحفظ",
        "LUACOMP_RUN_BTN": "Lua کمپائل / انکرپٹ کریں",
        "TOOLS_HEADER": "ٹولز (TOOLS)",
    },
    "ZH": {
        "FIXED_WS": "固定工作目录 (Fixed workspace)",
        "STORAGE_OK": "● 存储访问权限已开启",
        "CHOOSE_BTN": "选择",
        "NOT_SELECTED": "未选择",
        "SELECTED_COUNT": "✔ 已选 {count} 个文件: {names}",
        "FIXED_EDIT_DIR": "修改文件目录",
        "FIXED_OUT_DIR": "输出文件目录",
        "MODAL_CANCEL": "取消",
        "MODAL_OK": "确定",
        "MODAL_ALL": "全选 / 清空",
        "MODAL_EMPTY": "此文件夹中未找到匹配文件:",
        "UNPACK_TITLE": "PAK 解包 (PAK Unpack)",
        "UNPACK_SUB": "PAK -> 文件",
        "UNPACK_CHOOSE_TITLE": "选择 PAK 文件 · Original-Pak",
        "UNPACK_OPT_LUA_ONLY": "仅提取并解密 .lua 文件",
        "UNPACK_OPT_DECOMP": "同时反编译 Lua 并替换原始字节码",
        "UNPACK_RUN_BTN": "开始解包 PAK",
        "REPACK_TITLE": "PAK 重打包 (PAK Repack)",
        "REPACK_SUB": "EDITTED -> PAK",
        "REPACK_CHOOSE_PAK": "选择原始 PAK 文件 · Original-Pak",
        "REPACK_CHOOSE_EDIT": "选择修改后的文件 · Edited / Custom",
        "REPACK_ALL_EDIT_DEFAULT": "若未选择，默认打包目录中的所有修改文件",
        "REPACK_ENABLE_CUSTOM": "启用自定义 PAK 注入与重打包",
        "REPACK_MODE_1": "1. 使用 index.csv / PAK 索引匹配路径",
        "REPACK_MODE_2": "2. 使用 EDITTED / Custom-Repack-Files 文件夹结构",
        "REPACK_FORCE_EM47": "强制使用 EM=47 (SM4 + LCG 块置换) 加密",
        "REPACK_RUN_BTN": "开始重打包 PAK",
        "LUADEC_TITLE": "LUA 反编译与解密 (Decompile & Decrypt)",
        "LUADEC_SUB": "字节码 / 混淆脚本 -> Lua 源代码",
        "LUADEC_CHOOSE": "选择 Lua 文件 · Original-Lua / Lua-Encrypted",
        "LUADEC_RUN_BTN": "反编译 / 解密 Lua",
        "LUACOMP_TITLE": "LUA 编译与加密 (Compile & Encrypt)",
        "LUACOMP_SUB": "Lua 源代码 -> T24 字节码与源码混淆",
        "LUACOMP_CHOOSE": "选择 Lua 文件 · Unpack-Lua / Editted-Lua-File",
        "LUACOMP_SETTINGS": "编译与保护设置",
        "LUACOMP_SETTINGS_SUB": "选择预设方案或点击调整各项保护参数。",
        "LUACOMP_CODE_PROT": "代码保护强度",
        "LUACOMP_TEXT_PROT": "字符串混淆加密 (Text protection)",
        "LUACOMP_PADDING": "文件填充 (File padding)",
        "LUACOMP_EXTRA": "额外保护",
        "LUACOMP_DECOYS": "插入诱饵代码 (Add decoys)",
        "LUACOMP_ANTIDEC": "反编译器防护",
        "LUACOMP_RUN_BTN": "编译 / 加密 Lua",
        "TOOLS_HEADER": "工具箱 (TOOLS)",
    },
})

def tr_card(key: str, **kwargs) -> str:
    lang = CURRENT_LANGUAGE if CURRENT_LANGUAGE in TRANSLATIONS else "TR"
    d = UI_CARD_LABELS_I18N.get(lang, UI_CARD_LABELS_I18N["EN"] if lang != "TR" else UI_CARD_LABELS_I18N["TR"])
    val = d.get(key) or UI_CARD_LABELS_I18N["EN"].get(key, key)
    if kwargs:
        try:
            val = val.format(**kwargs)
        except Exception:
            _ = False
    return _clean_termux_glyphs(str(val))

if TEXTUAL_AVAILABLE:
    ATTC_BANNER = (
        " █████╗ ████████╗████████╗ ██████╗\n"
        "██╔══██╗╚══██╔══╝╚══██╔══╝██╔════╝\n"
        "███████║   ██║      ██║   ██║     \n"
        "██╔══██║   ██║      ██║   ██║     \n"
        "██║  ██║   ██║      ██║   ╚██████╗\n"
        "╚═╝  ╚═╝   ╚═╝      ╚═╝    ╚═════╝\n"
        "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
    )

    APP_CSS = """
    Screen {
        background: #0b101b;
        align: center top;
    }

    #main-menu {
        width: 100%;
        height: 100%;
        align: center top;
        padding: 0 1;
    }

    .menu-container {
        align: center top;
        width: 64;
        max-width: 100%;
        height: auto;
        padding: 1 2;
        border: round #1d3557;
        background: #0f172a;
    }

    .top-bar-row {
        width: 58;
        height: auto;
        align: left middle;
        margin-bottom: 1;
    }

    .top-brand-title {
        width: 1fr;
        color: #f8fafc;
        text-style: bold;
    }

    .top-gear-btn {
        width: 12;
        min-height: 3;
        border: round #10b981;
        background: #064e3b;
        color: #ecfdf5;
        text-style: bold;
    }

    .banner-text {
        width: 58;
        content-align: center middle;
        text-align: center;
        color: #ff0055;
        text-style: bold;
        margin-bottom: 0;
    }

    .vip-label {
        text-align: center;
        width: 58;
        color: #fbbf24;
        text-style: bold;
        margin-bottom: 0;
    }

    .time-header-label {
        width: 58;
        color: #f1f5f9;
        text-style: bold;
        margin-top: 1;
        margin-bottom: 0;
    }

    .device-sub-label {
        width: 58;
        color: #94a3b8;
        margin-bottom: 1;
    }

    .rj-card {
        width: 58;
        height: auto;
        margin: 0 0 1 0;
        padding: 1 2;
        border: round #263859;
        background: #141f35;
    }

    .rj-card-title {
        width: 100%;
        color: #f8fafc;
        text-style: bold;
    }

    .rj-card-sub {
        width: 100%;
        color: #94a3b8;
    }

    .rj-card-ok {
        width: 100%;
        color: #10b981;
        text-style: bold;
    }

    .choose-row {
        width: 100%;
        height: auto;
        align: left middle;
    }

    .choose-left {
        width: 1fr;
        height: auto;
    }

    .choose-btn {
        width: 16;
        min-height: 3;
        border: round #10b981;
        background: #064e3b;
        color: #6ee7b7;
        text-style: bold;
    }

    .choose-btn:hover, .choose-btn:focus {
        border: round #34d399;
        background: #047857;
        color: #ffffff;
    }

    .nav-card-btn {
        width: 58;
        min-height: 3;
        margin: 0 0 1 0;
        border: round #233858;
        background: #152238;
        color: #f1f5f9;
        text-style: bold;
    }

    .nav-card-btn:hover, .nav-card-btn:focus {
        border: round #10b981;
        background: #1b2e4b;
        color: #ffffff;
        text-style: bold;
    }

    .section-tag {
        width: 58;
        color: #64748b;
        text-style: bold;
        margin: 1 0 0 0;
    }

    .back-link-btn {
        width: 18;
        min-height: 3;
        border: none;
        background: transparent;
        color: #10b981;
        text-style: bold;
        margin-bottom: 0;
    }

    .page-big-title {
        width: 58;
        color: #f8fafc;
        text-style: bold;
        margin-bottom: 0;
    }

    .page-big-sub {
        width: 58;
        color: #94a3b8;
        margin-bottom: 1;
    }

    .guide-box {
        width: 58;
        margin: 0 0 1 0;
        padding: 1 2;
        border: round #f59e0b 55%;
        background: #0c1629;
        color: #e2e8f0;
    }

    .chk-btn {
        width: 100%;
        min-height: 3;
        margin: 0 0 1 0;
        border: round #2a3f66;
        background: #101b30;
        color: #e2e8f0;
        text-align: left;
        text-style: bold;
    }

    .chk-btn:hover, .chk-btn:focus {
        border: round #10b981;
        background: #162642;
        color: #ffffff;
    }

    .preset-row {
        width: 100%;
        height: auto;
        align: center middle;
        margin: 1 0;
    }

    .preset-btn {
        width: 1fr;
        min-height: 3;
        margin: 0 1 0 0;
        border: round #10b981 50%;
        background: #0c2924;
        color: #6ee7b7;
        text-style: bold;
    }

    .preset-btn:hover, .preset-btn:focus {
        border: round #10b981;
        background: #065f46;
        color: #ffffff;
    }

    .primary-run-btn {
        width: 58;
        min-height: 3;
        margin: 1 0;
        border: round #10b981;
        background: #059669;
        color: #ffffff;
        text-style: bold;
    }

    .primary-run-btn:hover, .primary-run-btn:focus {
        border: round #34d399;
        background: #10b981;
        color: #ffffff;
    }

    .title-label {
        text-align: center;
        width: 58;
        color: #00ffff;
        text-style: bold;
        margin-bottom: 1;
    }

    .subtitle-label {
        text-align: center;
        width: 58;
        color: #9ab0c7;
        margin-bottom: 1;
        text-style: bold;
    }

    .menu-btn {
        width: 58;
        margin: 0 0 1 0;
        min-height: 3;
        border: round #233858;
        background: #152238;
        color: #e2e8f0;
        text-style: bold;
    }

    .menu-btn:hover, .menu-btn:focus {
        border: round #00d4ff;
        background: #1e3354;
        color: #ffffff;
        text-style: bold;
    }

    .info-label {
        text-align: center;
        width: 58;
        color: #38bdf8;
        margin-top: 1;
        text-style: bold;
    }

    .dev-info-box {
        width: 58;
        margin: 0 0 1 0;
        padding: 1 2;
        border: round #00d4ff;
        background: #0c1526;
        color: #e6edf7;
    }

    .text-input {
        width: 54;
        margin: 1 0 0 0;
        border: round #38bdf8;
        background: #080f1d;
        color: #ffffff;
    }

    .lang-container {
        align: center middle;
        width: 64;
        max-width: 100%;
        height: auto;
        padding: 1 2;
        border: round #10b981;
        background: #0f172a;
    }

    .lang-scroll {
        width: 58;
        align: center top;
        height: auto;
        max-height: 22;
        margin: 1 0;
    }

    FileChooserModal {
        align: center middle;
        background: #000000 72%;
    }

    .modal-dialog-card {
        width: 60;
        max-width: 96%;
        height: auto;
        max-height: 30;
        padding: 1 2;
        border: round #38bdf8;
        background: #111b2e;
    }

    .modal-header-title {
        width: 100%;
        color: #f8fafc;
        text-style: bold;
        margin-bottom: 1;
    }

    .modal-file-scroll {
        width: 100%;
        height: auto;
        max-height: 18;
        margin-bottom: 1;
    }

    .modal-file-item {
        width: 100%;
        min-height: 3;
        margin: 0 0 1 0;
        border: round #263859;
        background: #16243d;
        color: #f1f5f9;
        text-align: left;
        text-style: bold;
    }

    .modal-file-item:hover, .modal-file-item:focus {
        border: round #10b981;
        background: #1e3354;
        color: #ffffff;
    }

    .modal-footer-row {
        width: 100%;
        height: auto;
        align: right middle;
    }

    .modal-action-btn {
        width: 16;
        min-height: 3;
        margin-left: 1;
        text-style: bold;
    }

    .screen-title {
        text-align: center;
        width: 100%;
        color: #00ffff;
        text-style: bold;
        margin: 0;
        background: #0d1a2e;
        padding: 1;
        border-bottom: hkey #00d4ff;
    }

    #log-output {
        height: 1fr;
        border: solid #00d4ff 40%;
        background: #060a14;
        color: #00ff41;
        margin: 1 1 0 1;
        padding: 1;
    }

    #prompt-bar {
        height: auto;
        padding: 0 1;
        margin: 0 1;
        align: center middle;
        background: #0d1526;
        border: solid #ffd700 40%;
    }

    #prompt-input {
        width: 1fr;
        border: none;
        background: #060a14;
        color: #ffffff;
    }

    #prompt-send {
        width: 18;
        min-height: 3;
        margin-left: 1;
    }

    .action-bar {
        dock: bottom;
        height: auto;
        padding: 1;
        align: center middle;
        background: #0a0e1a;
    }
    """

    class FileChooserModal(ModalScreen):
        BINDINGS = [
            Binding("escape", "cancel_modal", "Cancel", show=True),
        ]

        def __init__(
            self,
            title_text: str,
            files: List[Path],
            preselected: List[Path] | None = None,
            single_select: bool = False,
            on_confirm=None,
            empty_hint_dir: Path | None = None,
        ) -> None:
            super().__init__()
            self.title_text = title_text
            self.files = list(files)
            self.single_select = single_select
            self.on_confirm = on_confirm
            self.empty_hint_dir = empty_hint_dir
            pres_set = {str(p.resolve()) for p in (preselected or [])}
            self.selected_indices: Set[int] = set()
            for idx, fp in enumerate(self.files):
                if str(fp.resolve()) in pres_set:
                    self.selected_indices.add(idx)

        def _format_row_label(self, idx: int) -> str:
            fp = self.files[idx]
            box_char = "☑" if idx in self.selected_indices else "☐"
            try:
                sz = fp.stat().st_size
                sz_str = f"{sz / (1024 * 1024):.1f} MB" if sz >= 1024 * 1024 else f"{sz / 1024:.1f} KB"
            except Exception:
                sz_str = ""
            return f" {box_char}   {fp.name}" + (f"  ({sz_str})" if sz_str else "")

        def compose(self) -> ComposeResult:
            with Vertical(classes="modal-dialog-card"):
                yield Label(self.title_text, classes="modal-header-title")
                if self.files and not self.single_select:
                    yield Button(f"☑ / ☐  {tr_card('MODAL_ALL')}", id="modal-toggle-all", classes="chk-btn")
                with VerticalScroll(classes="modal-file-scroll"):
                    if self.files:
                        for idx in range(len(self.files)):
                            yield Button(
                                self._format_row_label(idx),
                                id=f"fchk-{idx}",
                                classes="modal-file-item",
                            )
                    else:
                        hint_p = str(self.empty_hint_dir) if self.empty_hint_dir else str(ATTC_ROOT_PATH)
                        yield Label(f"⚠ {tr_card('MODAL_EMPTY')}\n{hint_p}", classes="rj-card-sub")
                with Horizontal(classes="modal-footer-row"):
                    yield Button(tr_card("MODAL_CANCEL"), id="modal-cancel", variant="error", classes="modal-action-btn")
                    yield Button(tr_card("MODAL_OK"), id="modal-ok", variant="success", classes="modal-action-btn")

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "modal-cancel":
                self.app.pop_screen()
            elif bid == "modal-ok":
                chosen = [self.files[i] for i in sorted(self.selected_indices) if 0 <= i < len(self.files)]
                self.app.pop_screen()
                if self.on_confirm is not None:
                    self.on_confirm(chosen)
            elif bid == "modal-toggle-all":
                if len(self.selected_indices) == len(self.files):
                    self.selected_indices.clear()
                else:
                    self.selected_indices = set(range(len(self.files)))
                self._refresh_all_buttons()
            elif bid.startswith("fchk-"):
                idx = int(bid.split("-", 1)[1])
                if self.single_select:
                    if idx in self.selected_indices:
                        self.selected_indices.clear()
                    else:
                        self.selected_indices = {idx}
                    self._refresh_all_buttons()
                else:
                    if idx in self.selected_indices:
                        self.selected_indices.remove(idx)
                    else:
                        self.selected_indices.add(idx)
                    event.button.label = self._format_row_label(idx)

        def _refresh_all_buttons(self) -> None:
            for idx in range(len(self.files)):
                try:
                    btn = self.query_one(f"#fchk-{idx}", Button)
                    btn.label = self._format_row_label(idx)
                except Exception:
                    _ = False

        def action_cancel_modal(self) -> None:
            self.app.pop_screen()

    class LogScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def __init__(self, title: str | None = None) -> None:
            super().__init__()
            self._title = _clean_termux_glyphs(title or tr_ui("OP_LOG"))

        def compose(self) -> ComposeResult:
            yield Header()
            yield Label(self._title, classes="screen-title")
            yield Log(id="log-output", highlight=True, auto_scroll=True)
            with Horizontal(classes="action-bar"):
                yield Button(tr_ui("BACK_BTN"), id="back-btn", variant="primary", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            if (event.button.id or "") == "back-btn":
                self.app.pop_screen()

        def request_user_input(self, prompt_label: str, default_val: str = "") -> str:
            return str(default_val) if default_val is not None else ""

        def write_log(self, text: str) -> None:
            try:
                if not hasattr(self, "_cached_log_widget") or self._cached_log_widget is None:
                    self._cached_log_widget = self.query_one("#log-output", Log)
                clean_s = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", str(text))
                self._cached_log_widget.write(_clean_termux_glyphs(clean_s))
            except Exception:
                try:
                    self._cached_log_widget = self.query_one("#log-output", Log)
                    clean_s = re.sub(r"\x1b\[[0-9;]*[A-Za-z]", "", str(text))
                    self._cached_log_widget.write(_clean_termux_glyphs(clean_s))
                except Exception:
                    pass

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class PakUnpackCardScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.org_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR
            self.out_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / UNPACK_DIR
            self.selected_paks: List[Path] = []
            self.decrypt_lua_only: bool = False
            self.also_decompile_lua: bool = False

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(tr_card("UNPACK_TITLE"), classes="page-big-title")
                    yield Label(tr_card("UNPACK_SUB"), classes="page-big-sub")
                    yield Static(get_screen_guide("GUIDE_UNPACK"), classes="guide-box")

                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label(tr_card("UNPACK_CHOOSE_TITLE"), classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="unpack-sel-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="unpack-choose-btn", classes="choose-btn")

                    with Vertical(classes="rj-card"):
                        yield Label(tr_card("FIXED_OUT_DIR"), classes="rj-card-title")
                        yield Label(str(self.out_dir.resolve()), classes="rj-card-sub")

                    with Vertical(classes="rj-card"):
                        yield Button(f"☐   {tr_card('UNPACK_OPT_LUA_ONLY')}", id="unpack-chk-lua", classes="chk-btn")
                        yield Button(f"☐   {tr_card('UNPACK_OPT_DECOMP')}", id="unpack-chk-dec", classes="chk-btn")

                    yield Button(tr_card("UNPACK_RUN_BTN"), id="unpack-run-btn", classes="primary-run-btn")
            yield Footer()

        def _update_selected_label(self, chosen: List[Path]) -> None:
            self.selected_paks = list(chosen)
            try:
                lbl = self.query_one("#unpack-sel-lbl", Label)
                if not self.selected_paks:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_paks[:2])
                    if len(self.selected_paks) > 2:
                        names += f" (+{len(self.selected_paks) - 2})"
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_paks), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "unpack-choose-btn":
                paks = list_paks_in_folder(self.org_dir)
                self.app.push_screen(
                    FileChooserModal(
                        "Choose PAK files",
                        paks,
                        preselected=self.selected_paks,
                        single_select=False,
                        on_confirm=self._update_selected_label,
                        empty_hint_dir=self.org_dir,
                    )
                )
            elif bid == "unpack-chk-lua":
                self.decrypt_lua_only = not self.decrypt_lua_only
                box_c = "☑" if self.decrypt_lua_only else "☐"
                event.button.label = f"{box_c}   {tr_card('UNPACK_OPT_LUA_ONLY')}"
            elif bid == "unpack-chk-dec":
                self.also_decompile_lua = not self.also_decompile_lua
                box_c = "☑" if self.also_decompile_lua else "☐"
                event.button.label = f"{box_c}   {tr_card('UNPACK_OPT_DECOMP')}"
            elif bid == "unpack-run-btn":
                paks_to_run = list(self.selected_paks)
                if not paks_to_run:
                    all_paks = list_paks_in_folder(self.org_dir)
                    if len(all_paks) == 1:
                        paks_to_run = all_paks
                    else:
                        self.app.push_screen(
                            FileChooserModal(
                                "Choose PAK files",
                                all_paks,
                                preselected=self.selected_paks,
                                single_select=False,
                                on_confirm=self._update_selected_label,
                                empty_hint_dir=self.org_dir,
                            )
                        )
                        return
                lua_only = self.decrypt_lua_only
                also_dec = self.also_decompile_lua
                self.app.start_task_in_log(
                    f"PAK UNPACK ({len(paks_to_run)} PAK)",
                    lambda: self.app._task_unpack_selected_paks(paks_to_run, lua_only=lua_only, decompile_lua=also_dec),
                )

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class PakRepackCardScreen(Screen):
        BINDINGS = [
            Binding("escape", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.org_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR
            self.edit_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / EDITED_DIR
            self.custom_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / CUSTOM_REPACK_DIR
            self.out_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / REPACK_DIR
            self.selected_paks: List[Path] = []
            self.selected_edit_files: List[Path] = []
            self.enable_custom_repack: bool = True
            self.path_mode: int = 2
            self.force_em47: bool = True
            self.verify_pak_after_repack: bool = True

        def _collect_all_editable_files(self) -> List[Path]:
            base = Path(BASE_DIR_NAME)
            cand_dirs = [
                self.edit_dir,
                self.custom_dir,
                base / "Lua-Tools" / "Editted-Lua-File",
                base / "Lua-Tools" / "Repack-Lua-Result",
            ]
            seen = set()
            out = []
            for d in cand_dirs:
                if d.exists():
                    for f in sorted(d.rglob("*")):
                        if f.is_file():
                            rp = str(f.resolve())
                            if rp not in seen:
                                seen.add(rp)
                                out.append(f)
            return out

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(tr_card("REPACK_TITLE"), classes="page-big-title")
                    yield Label(tr_card("REPACK_SUB"), classes="page-big-sub")
                    yield Static(get_screen_guide("GUIDE_CUSTOM_REPACK"), classes="guide-box")

                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label(tr_card("REPACK_CHOOSE_PAK"), classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="repack-pak-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="repack-choose-pak-btn", classes="choose-btn")

                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label(tr_card("REPACK_CHOOSE_EDIT"), classes="rj-card-title")
                                yield Label(str(self.edit_dir.resolve()), classes="rj-card-sub")
                                yield Label(tr_card("REPACK_ALL_EDIT_DEFAULT"), id="repack-edit-lbl", classes="rj-card-ok")
                            yield Button(tr_card("CHOOSE_BTN"), id="repack-choose-edit-btn", classes="choose-btn")

                    with Vertical(classes="rj-card"):
                        yield Label(tr_card("FIXED_OUT_DIR"), classes="rj-card-title")
                        yield Label(str(self.out_dir.resolve()), classes="rj-card-sub")
                        yield Input(
                            placeholder="Output PAK Name (Leave blank for original name, or type res_attc_4.6.0.21525.pak)",
                            id="repack-custom-name",
                            classes="text-input",
                        )

                    with Vertical(classes="rj-card"):
                        yield Button(f"☑   {tr_card('REPACK_ENABLE_CUSTOM')}", id="repack-chk-custom", classes="chk-btn")
                        yield Button(f"○   {tr_card('REPACK_MODE_1')}", id="repack-rad-1", classes="chk-btn")
                        yield Button(f"●   {tr_card('REPACK_MODE_2')}", id="repack-rad-2", classes="chk-btn")
                        yield Button(f"☑   {tr_card('REPACK_FORCE_EM47')}", id="repack-chk-em47", classes="chk-btn")
                        yield Button(f"☑   {tr_card('REPACK_VERIFY_PAK')}", id="repack-chk-verify", classes="chk-btn")
                        yield Input(
                            value="ShadowTrackerExtra/Content/Script/client",
                            placeholder="Internal PAK Folder Path (for root files)",
                            id="repack-internal-dir",
                            classes="text-input",
                        )

                    yield Button(tr_card("REPACK_RUN_BTN"), id="repack-run-btn", classes="primary-run-btn")
            yield Footer()

        def _update_selected_paks(self, chosen: List[Path]) -> None:
            self.selected_paks = list(chosen)
            try:
                lbl = self.query_one("#repack-pak-lbl", Label)
                if not self.selected_paks:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_paks[:2])
                    if len(self.selected_paks) > 2:
                        names += f" (+{len(self.selected_paks) - 2})"
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_paks), names=names))
            except Exception:
                _ = False

        def _update_selected_edits(self, chosen: List[Path]) -> None:
            self.selected_edit_files = list(chosen)
            try:
                lbl = self.query_one("#repack-edit-lbl", Label)
                if not self.selected_edit_files:
                    lbl.update(tr_card("REPACK_ALL_EDIT_DEFAULT"))
                else:
                    names = ", ".join(p.name for p in self.selected_edit_files[:2])
                    if len(self.selected_edit_files) > 2:
                        names += f" (+{len(self.selected_edit_files) - 2})"
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_edit_files), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "repack-choose-pak-btn":
                paks = list_paks_in_folder(self.org_dir)
                self.app.push_screen(
                    FileChooserModal(
                        "Choose PAK files",
                        paks,
                        preselected=self.selected_paks,
                        single_select=False,
                        on_confirm=self._update_selected_paks,
                        empty_hint_dir=self.org_dir,
                    )
                )
            elif bid == "repack-choose-edit-btn":
                edits = self._collect_all_editable_files()
                self.app.push_screen(
                    FileChooserModal(
                        "Choose Edited / Custom files",
                        edits,
                        preselected=self.selected_edit_files,
                        single_select=False,
                        on_confirm=self._update_selected_edits,
                        empty_hint_dir=self.edit_dir,
                    )
                )
            elif bid == "repack-chk-custom":
                self.enable_custom_repack = not self.enable_custom_repack
                box_c = "☑" if self.enable_custom_repack else "☐"
                event.button.label = f"{box_c}   {tr_card('REPACK_ENABLE_CUSTOM')}"
            elif bid == "repack-rad-1":
                self.path_mode = 1
                event.button.label = f"●   {tr_card('REPACK_MODE_1')}"
                try:
                    self.query_one("#repack-rad-2", Button).label = f"○   {tr_card('REPACK_MODE_2')}"
                except Exception:
                    _ = False
            elif bid == "repack-rad-2":
                self.path_mode = 2
                event.button.label = f"●   {tr_card('REPACK_MODE_2')}"
                try:
                    self.query_one("#repack-rad-1", Button).label = f"○   {tr_card('REPACK_MODE_1')}"
                except Exception:
                    _ = False
            elif bid == "repack-chk-em47":
                self.force_em47 = not self.force_em47
                box_c = "☑" if self.force_em47 else "☐"
                event.button.label = f"{box_c}   {tr_card('REPACK_FORCE_EM47')}"
            elif bid == "repack-chk-verify":
                self.verify_pak_after_repack = not self.verify_pak_after_repack
                box_c = "☑" if self.verify_pak_after_repack else "☐"
                event.button.label = f"{box_c}   {tr_card('REPACK_VERIFY_PAK')}"
            elif bid == "repack-run-btn":
                paks_to_run = list(self.selected_paks)
                if not paks_to_run:
                    all_paks = list_paks_in_folder(self.org_dir)
                    if len(all_paks) == 1:
                        paks_to_run = all_paks
                    else:
                        self.app.push_screen(
                            FileChooserModal(
                                "Choose PAK files",
                                all_paks,
                                preselected=self.selected_paks,
                                single_select=False,
                                on_confirm=self._update_selected_paks,
                                empty_hint_dir=self.org_dir,
                            )
                        )
                        return
                cname = self.query_one("#repack-custom-name", Input).value.strip()
                idir = self.query_one("#repack-internal-dir", Input).value.strip()
                em_val = 47 if self.force_em47 else None
                use_custom = self.enable_custom_repack
                pmode = self.path_mode
                chosen_edits = list(self.selected_edit_files)
                self.app.start_task_in_log(
                    f"PAK REPACK ({len(paks_to_run)} PAK)",
                    lambda: self.app._task_unified_pak_repack(
                        paks_to_run,
                        chosen_edits,
                        enable_custom=use_custom,
                        path_mode=pmode,
                        internal_dir=idir,
                        custom_pak_name=cname,
                        force_em=em_val,
                    ),
                )

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class LuaDecompileCardScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.org_lua_dir = Path(BASE_DIR_NAME) / "Lua-Tools" / "Original-Lua"
            self.enc_lua_dir = Path(BASE_DIR_NAME) / "Lua-Tools" / "Lua-Encrypted"
            self.out_lua_dir = Path(BASE_DIR_NAME) / "Lua-Tools" / "Unpack-Lua"
            self.selected_luas: List[Path] = []

        def _list_lua_files(self) -> List[Path]:
            seen = set()
            out = []
            for d in (self.org_lua_dir, self.enc_lua_dir):
                os.makedirs(to_long_path(d), exist_ok=True)
                for f in sorted(d.rglob("*")):
                    if f.is_file() and f.suffix.lower() in (".lua", ".luac"):
                        rp = str(f.resolve())
                        if rp not in seen:
                            seen.add(rp)
                            out.append(f)
            return out

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(tr_card("LUADEC_TITLE"), classes="page-big-title")
                    yield Label(tr_card("LUADEC_SUB"), classes="page-big-sub")
                    yield Static(get_screen_guide("GUIDE_LUA_MOD"), classes="guide-box")

                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label(tr_card("LUADEC_CHOOSE"), classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="luadec-sel-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="luadec-choose-btn", classes="choose-btn")

                    with Vertical(classes="rj-card"):
                        yield Label(tr_card("FIXED_OUT_DIR"), classes="rj-card-title")
                        yield Label(str(self.out_lua_dir.resolve()), classes="rj-card-sub")

                    yield Button(tr_card("LUADEC_RUN_BTN"), id="luadec-run-btn", classes="primary-run-btn")
            yield Footer()

        def _update_selected_luas(self, chosen: List[Path]) -> None:
            self.selected_luas = list(chosen)
            try:
                lbl = self.query_one("#luadec-sel-lbl", Label)
                if not self.selected_luas:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_luas[:2])
                    if len(self.selected_luas) > 2:
                        names += f" (+{len(self.selected_luas) - 2})"
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_luas), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "luadec-choose-btn":
                luas = self._list_lua_files()
                self.app.push_screen(
                    FileChooserModal(
                        "Choose Lua files",
                        luas,
                        preselected=self.selected_luas,
                        single_select=False,
                        on_confirm=self._update_selected_luas,
                        empty_hint_dir=self.org_lua_dir,
                    )
                )
            elif bid == "luadec-run-btn":
                luas_to_run = list(self.selected_luas)
                if not luas_to_run:
                    all_luas = self._list_lua_files()
                    if len(all_luas) == 1:
                        luas_to_run = all_luas
                    else:
                        self.app.push_screen(
                            FileChooserModal(
                                "Choose Lua files",
                                all_luas,
                                preselected=self.selected_luas,
                                single_select=False,
                                on_confirm=self._update_selected_luas,
                                empty_hint_dir=self.org_lua_dir,
                            )
                        )
                        return
                self.app.start_task_in_log(
                    f"LUA DECOMPILE ({len(luas_to_run)} FILE)",
                    lambda: self.app._task_decompile_selected_luas(luas_to_run),
                )

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class LuaCompileCardScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.unpack_lua_dir = Path(BASE_DIR_NAME) / "Lua-Tools" / "Unpack-Lua"
            self.edit_lua_dir = Path(BASE_DIR_NAME) / "Lua-Tools" / "Editted-Lua-File"
            self.out_pak_edit_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / EDITED_DIR
            self.selected_luas: List[Path] = []
            self.code_prot: int = 100
            self.text_prot: int = 0
            self.file_pad: int = 0
            self.extra_prot: bool = True
            self.add_decoys: bool = False
            self.decomp_prot: bool = True

        def _list_source_luas(self) -> List[Path]:
            seen = set()
            out = []
            for d in (self.edit_lua_dir, self.unpack_lua_dir):
                os.makedirs(to_long_path(d), exist_ok=True)
                for f in sorted(d.rglob("*")):
                    if f.is_file() and f.suffix.lower() in (".lua", ".luac"):
                        rp = str(f.resolve())
                        if rp not in seen:
                            seen.add(rp)
                            out.append(f)
            return out

        def _bar_str(self, pct: int) -> str:
            width = 36
            filled = max(0, min(width, int(round((pct / 100.0) * width))))
            return "━" * filled + "●" + "─" * max(0, width - filled)

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(tr_card("LUACOMP_TITLE"), classes="page-big-title")
                    yield Label(tr_card("LUACOMP_SUB"), classes="page-big-sub")
                    yield Static(get_screen_guide("GUIDE_LUA_MOD"), classes="guide-box")

                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label(tr_card("LUACOMP_CHOOSE"), classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="luacomp-sel-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="luacomp-choose-btn", classes="choose-btn")

                    with Vertical(classes="rj-card"):
                        yield Label(tr_card("FIXED_OUT_DIR"), classes="rj-card-title")
                        yield Label(str(self.out_pak_edit_dir.resolve()), classes="rj-card-sub")

                    with Vertical(classes="rj-card"):
                        yield Label(tr_card("LUACOMP_SETTINGS"), classes="rj-card-title")
                        yield Label(tr_card("LUACOMP_SETTINGS_SUB"), classes="rj-card-sub")
                        with Horizontal(classes="preset-row"):
                            yield Button("Normal", id="preset-normal", classes="preset-btn")
                            yield Button("Enhanced", id="preset-enhanced", classes="preset-btn")
                            yield Button("Maximum", id="preset-maximum", classes="preset-btn")
                        yield Button(
                            f"{tr_card('LUACOMP_CODE_PROT')}: {self.code_prot}%\n{self._bar_str(self.code_prot)}",
                            id="slider-code",
                            classes="chk-btn",
                        )
                        yield Button(
                            f"{tr_card('LUACOMP_TEXT_PROT')}: {self.text_prot}%\n{self._bar_str(self.text_prot)}",
                            id="slider-text",
                            classes="chk-btn",
                        )
                        yield Button(
                            f"{tr_card('LUACOMP_PADDING')}: {self.file_pad}%\n{self._bar_str(self.file_pad)}",
                            id="slider-pad",
                            classes="chk-btn",
                        )
                        yield Button(f"☑   {tr_card('LUACOMP_EXTRA')}", id="chk-extra", classes="chk-btn")
                        yield Button(f"☐   {tr_card('LUACOMP_DECOYS')}", id="chk-decoys", classes="chk-btn")
                        yield Button(f"☑   {tr_card('LUACOMP_ANTIDEC')}", id="chk-antidec", classes="chk-btn")

                    yield Button(tr_card("LUACOMP_RUN_BTN"), id="luacomp-run-btn", classes="primary-run-btn")
            yield Footer()

        def _refresh_settings_ui(self) -> None:
            try:
                self.query_one("#slider-code", Button).label = f"{tr_card('LUACOMP_CODE_PROT')}: {self.code_prot}%\n{self._bar_str(self.code_prot)}"
                self.query_one("#slider-text", Button).label = f"{tr_card('LUACOMP_TEXT_PROT')}: {self.text_prot}%\n{self._bar_str(self.text_prot)}"
                self.query_one("#slider-pad", Button).label = f"{tr_card('LUACOMP_PADDING')}: {self.file_pad}%\n{self._bar_str(self.file_pad)}"
                self.query_one("#chk-extra", Button).label = f"{'☑' if self.extra_prot else '☐'}   {tr_card('LUACOMP_EXTRA')}"
                self.query_one("#chk-decoys", Button).label = f"{'☑' if self.add_decoys else '☐'}   {tr_card('LUACOMP_DECOYS')}"
                self.query_one("#chk-antidec", Button).label = f"{'☑' if self.decomp_prot else '☐'}   {tr_card('LUACOMP_ANTIDEC')}"
            except Exception:
                _ = False

        def _update_selected_luas(self, chosen: List[Path]) -> None:
            self.selected_luas = list(chosen)
            try:
                lbl = self.query_one("#luacomp-sel-lbl", Label)
                if not self.selected_luas:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_luas[:2])
                    if len(self.selected_luas) > 2:
                        names += f" (+{len(self.selected_luas) - 2})"
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_luas), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "luacomp-choose-btn":
                luas = self._list_source_luas()
                self.app.push_screen(
                    FileChooserModal(
                        "Choose Lua files",
                        luas,
                        preselected=self.selected_luas,
                        single_select=False,
                        on_confirm=self._update_selected_luas,
                        empty_hint_dir=self.edit_lua_dir,
                    )
                )
            elif bid == "preset-normal":
                self.code_prot, self.text_prot, self.file_pad = 50, 50, 0
                self.extra_prot, self.add_decoys, self.decomp_prot = False, False, True
                self._refresh_settings_ui()
            elif bid == "preset-enhanced":
                self.code_prot, self.text_prot, self.file_pad = 80, 80, 1
                self.extra_prot, self.add_decoys, self.decomp_prot = True, False, True
                self._refresh_settings_ui()
            elif bid == "preset-maximum":
                self.code_prot, self.text_prot, self.file_pad = 100, 100, 1
                self.extra_prot, self.add_decoys, self.decomp_prot = True, True, True
                self._refresh_settings_ui()
            elif bid == "slider-code":
                steps = [0, 25, 50, 80, 100]
                self.code_prot = steps[(steps.index(self.code_prot) + 1) % len(steps)] if self.code_prot in steps else 100
                self._refresh_settings_ui()
            elif bid == "slider-text":
                steps = [0, 25, 50, 80, 100]
                self.text_prot = steps[(steps.index(self.text_prot) + 1) % len(steps)] if self.text_prot in steps else 100
                self._refresh_settings_ui()
            elif bid == "slider-pad":
                steps = [0, 1, 5, 10, 25]
                self.file_pad = steps[(steps.index(self.file_pad) + 1) % len(steps)] if self.file_pad in steps else 1
                self._refresh_settings_ui()
            elif bid == "chk-extra":
                self.extra_prot = not self.extra_prot
                self._refresh_settings_ui()
            elif bid == "chk-decoys":
                self.add_decoys = not self.add_decoys
                self._refresh_settings_ui()
            elif bid == "chk-antidec":
                self.decomp_prot = not self.decomp_prot
                self._refresh_settings_ui()
            elif bid == "luacomp-run-btn":
                luas_to_run = list(self.selected_luas)
                if not luas_to_run:
                    all_luas = self._list_source_luas()
                    if len(all_luas) == 1:
                        luas_to_run = all_luas
                    else:
                        self.app.push_screen(
                            FileChooserModal(
                                "Choose Lua files",
                                all_luas,
                                preselected=self.selected_luas,
                                single_select=False,
                                on_confirm=self._update_selected_luas,
                                empty_hint_dir=self.edit_lua_dir,
                            )
                        )
                        return
                cfg = {
                    "code_prot": self.code_prot,
                    "text_prot": self.text_prot,
                    "file_pad": self.file_pad,
                    "extra_prot": self.extra_prot,
                    "add_decoys": self.add_decoys,
                    "decomp_prot": self.decomp_prot,
                }
                self.app.start_task_in_log(
                    f"LUA COMPILE ({len(luas_to_run)} FILE)",
                    lambda: self.app._task_compile_selected_luas(luas_to_run, cfg),
                )

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class SingleFileHunterScreen(Screen):
        BINDINGS = [
            Binding("escape", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.org_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR
            self.selected_paks: List[Path] = []

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(f"🎯 {tr_ui('OPT_SINGLE')}", classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_SINGLE"), classes="guide-box")
                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label(tr_card("UNPACK_CHOOSE_TITLE"), classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="hunter-pak-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="hunter-choose-pak", classes="choose-btn")
                    with Vertical(classes="rj-card"):
                        yield Label("File Name(s) (comma-separated):", classes="rj-card-title")
                        yield Input(placeholder="file_util.lua, Game_Mode.uexp", id="hunter-input", classes="text-input")
                    yield Button(f"🎯 {tr_ui('OPT_SINGLE')}", id="hunter-run", classes="primary-run-btn")
            yield Footer()

        def _update_paks(self, chosen: List[Path]) -> None:
            self.selected_paks = list(chosen)
            try:
                lbl = self.query_one("#hunter-pak-lbl", Label)
                if not self.selected_paks:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_paks[:2])
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_paks), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "hunter-choose-pak":
                paks = list_paks_in_folder(self.org_dir)
                self.app.push_screen(
                    FileChooserModal(
                        "Choose PAK files",
                        paks,
                        preselected=self.selected_paks,
                        single_select=False,
                        on_confirm=self._update_paks,
                        empty_hint_dir=self.org_dir,
                    )
                )
            elif bid == "hunter-run":
                inp = self.query_one("#hunter-input", Input).value.strip()
                targets = [x.strip() for x in inp.split(",") if x.strip()]
                chosen_paks = list(self.selected_paks)
                self.app.start_task_in_log(tr_ui("OPT_SINGLE"), lambda: self.app._task_deep_hunter(targets, chosen_paks))

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class PakEncSubScreen(Screen):
        BINDINGS = [
            Binding("escape", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.input_dir = Path(BASE_DIR_NAME) / "Pak-Encrypt-Tools" / "Input-Pak"
            self.selected_paks: List[Path] = []

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(f"🔰 {tr_ui('OPT_PAK_ENC')}", classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_PAK_ENC"), classes="guide-box")
                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label("Choose PAK files · Input-Pak", classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="pakenc-sel-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="pakenc-choose-btn", classes="choose-btn")
                    with Vertical(classes="rj-card"):
                        yield Label("Custom Encryption Level (1-10):", classes="rj-card-title")
                        yield Input(value="4", id="pakenc-level", classes="text-input")
                    yield Button("🔒 1. NORMAL PAK ENCRYPTION (45 BYTES)", id="pakenc-normal", variant="success", classes="menu-btn")
                    yield Button("🔐 2. CUSTOM LEVEL PAK ENCRYPTION (LEVEL 1-10)", id="pakenc-custom", variant="warning", classes="menu-btn")
                    yield Button("🔓 3. RESTORE SIGNATURE (Original-Backup-Pak)", id="pakenc-restore", variant="primary", classes="menu-btn")
            yield Footer()

        def _update_paks(self, chosen: List[Path]) -> None:
            self.selected_paks = list(chosen)
            try:
                lbl = self.query_one("#pakenc-sel-lbl", Label)
                if not self.selected_paks:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_paks[:2])
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_paks), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "pakenc-choose-btn":
                os.makedirs(to_long_path(self.input_dir), exist_ok=True)
                files = [f for f in sorted(self.input_dir.iterdir()) if f.is_file() and f.suffix.lower() in (".pak", ".obb")]
                self.app.push_screen(
                    FileChooserModal(
                        "Choose PAK files",
                        files,
                        preselected=self.selected_paks,
                        single_select=False,
                        on_confirm=self._update_paks,
                        empty_hint_dir=self.input_dir,
                    )
                )
            elif bid == "pakenc-normal":
                sel = list(self.selected_paks)
                self.app.start_task_in_log("NORMAL PAK ENCRYPTION", lambda: self.app._task_pak_enc("normal", 4, sel))
            elif bid == "pakenc-custom":
                lv_raw = self.query_one("#pakenc-level", Input).value.strip()
                lv = int(lv_raw) if lv_raw.isdigit() else 4
                sel = list(self.selected_paks)
                self.app.start_task_in_log(f"CUSTOM PAK ENCRYPTION (LEVEL {lv})", lambda: self.app._task_pak_enc("custom", lv, sel))
            elif bid == "pakenc-restore":
                sel = list(self.selected_paks)
                self.app.start_task_in_log("PAK SIGNATURE RESTORE", lambda: self.app._task_pak_enc("restore", 4, sel))

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class AnalyzePakSubScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(f"🔍 {tr_ui('OPT_ANALYZE')}", classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_ANALYZE"), classes="guide-box")
                    yield Button("🔍 1. DEEP SCAN & EXTRACT MODS (Original-Pak vs Modded-Pak)", id="anl-scan", variant="success", classes="menu-btn")
                    yield Button("🧹 2. AUTO REMOVE CREDITS & MERGE MOD-REPACK", id="anl-rmcredit", variant="warning", classes="menu-btn")
                    yield Button(f"📝 3. {tr_ui('OPT_CREDIT')}", id="anl-addcredit", variant="primary", classes="menu-btn")
                    yield Button("🔨 4. PRO REPACK (Mod-Repack -> Result-Pak)", id="anl-prorepack", variant="success", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "anl-scan":
                self.app.start_task_in_log("PAK DEEP SCAN & EXTRACT", lambda: self.app._task_analyze_pak("scan"))
            elif bid == "anl-rmcredit":
                self.app.start_task_in_log("AUTO REMOVE CREDIT", lambda: self.app._task_analyze_pak("rmcredit"))
            elif bid == "anl-addcredit":
                self.app.push_screen(CreditToolSubScreen())
            elif bid == "anl-prorepack":
                self.app.start_task_in_log("PRO REPACK", lambda: self.app._task_analyze_pak("prorepack"))

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class EncryptAnalyzeScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
            Binding("q", "quit_app", "Quit", show=True),
        ]

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_MAIN')}", id="sub-back", classes="back-link-btn")
                    yield Label(tr_ui("TITLE_ENC_ANALYZE"), classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_ENC_MENU"), classes="guide-box")
                    yield Button(f"🔰 1. {tr_ui('OPT_PAK_ENC')} (Choose PAK)", id="opt-11", variant="success", classes="menu-btn")
                    yield Button(f"🔍 2. {tr_ui('OPT_ANALYZE')}", id="opt-6", variant="primary", classes="menu-btn")
                    yield Button(f"🔒 3. {tr_ui('OPT_ENCRYPT')} (Quick Lock All)", id="opt-5", variant="warning", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "opt-5":
                self.app.start_task_in_log(tr_ui("OPT_ENCRYPT"), lambda: run_encrypt_tool())
            elif bid == "opt-11":
                self.app.push_screen(PakEncSubScreen())
            elif bid == "opt-6":
                self.app.push_screen(AnalyzePakSubScreen())

        def action_go_back(self) -> None:
            self.app.pop_screen()

        def action_quit_app(self) -> None:
            self.app.exit()

    class SkinToolSubScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.selected_game = "BGMI_SKIN"

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_MAIN')}", id="sub-back", classes="back-link-btn")
                    yield Label(f"🎨 {tr_ui('OPT_COMBINED')} (Skin-Tools)", classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_SKIN"), classes="guide-box")
                    yield Button(f"🎮 ACTIVE PROFILE: {self.selected_game} (TAP TO SWITCH)", id="skin-toggle-game", variant="warning", classes="menu-btn")
                    yield Button("👑 1. MINI SKIN TOOL (MOD SKIN & SIZE FIX)", id="skin-mini", variant="success", classes="menu-btn")
                    yield Button("💥 2. HIT EFFECT & LOOTCRATES", id="skin-hit", variant="primary", classes="menu-btn")
                    yield Button("🏰 3. AUTO LOBBY THEME CHANGER", id="skin-lobby", variant="primary", classes="menu-btn")
                    yield Button("👻 4. ZSDIC PRO SKIN ENGINE (MOD & SIZE FIX)", id="skin-zsdic", variant="success", classes="menu-btn")
                    yield Button("🧍 5. STAND POSH HEX MODDING", id="skin-posh", variant="warning", classes="menu-btn")
                    yield Button("🚀 6. SYNC ALL OUTPUTS TO FINAL FOLDER", id="skin-final", variant="success", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "skin-toggle-game":
                self.selected_game = "PUBG_SKIN" if self.selected_game == "BGMI_SKIN" else "BGMI_SKIN"
                event.button.label = f"🎮 ACTIVE PROFILE: {self.selected_game} (TAP TO SWITCH)"
            elif bid in ("skin-mini", "skin-hit", "skin-lobby", "skin-zsdic", "skin-posh", "skin-final"):
                op = bid.split("-", 1)[1]
                self.app.start_task_in_log(f"SKIN-TOOLS ({self.selected_game} - {op.upper()})", lambda: self.app._task_skin_tool(self.selected_game, op))

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class CreditToolSubScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def __init__(self) -> None:
            super().__init__()
            self.uexp_dir = Path(BASE_DIR_NAME) / "Credit-Text-Tools" / "Original-Uexp"
            self.selected_uexps: List[Path] = []

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(f"📝 {tr_ui('OPT_CREDIT')} (Credit-Text-Tools)", classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_CREDIT"), classes="guide-box")
                    with Vertical(classes="rj-card"):
                        with Horizontal(classes="choose-row"):
                            with Vertical(classes="choose-left"):
                                yield Label("Choose UEXP/UASSET files · Original-Uexp", classes="rj-card-title")
                                yield Label(tr_card("NOT_SELECTED"), id="cred-sel-lbl", classes="rj-card-sub")
                            yield Button(tr_card("CHOOSE_BTN"), id="cred-choose-btn", classes="choose-btn")
                    with Vertical(classes="rj-card"):
                        yield Label("Custom In-Game Text / Credit (Optional for Quick Edit):", classes="rj-card-title")
                        yield Input(placeholder="https://t.me/H_Z_2OO8 ]", id="cred-custom-text", classes="text-input")
                    yield Button("📦 1. UNPACK UEXP/UASSET TO JSON (Original-Uexp)", id="cred-unpack", variant="success", classes="menu-btn")
                    yield Button("🔧 2. REPACK JSON TO UEXP (Edited-Uexp)", id="cred-repack", variant="primary", classes="menu-btn")
                    yield Button("📝 3. APPLY CUSTOM TEXT TO JSON & REPACK UEXP", id="cred-edit", variant="warning", classes="menu-btn")
            yield Footer()

        def _update_uexps(self, chosen: List[Path]) -> None:
            self.selected_uexps = list(chosen)
            try:
                lbl = self.query_one("#cred-sel-lbl", Label)
                if not self.selected_uexps:
                    lbl.update(tr_card("NOT_SELECTED"))
                else:
                    names = ", ".join(p.name for p in self.selected_uexps[:2])
                    lbl.update(tr_card("SELECTED_COUNT", count=len(self.selected_uexps), names=names))
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "cred-choose-btn":
                os.makedirs(to_long_path(self.uexp_dir), exist_ok=True)
                files = [f for f in sorted(self.uexp_dir.iterdir()) if f.is_file() and f.suffix.lower() in (".uexp", ".uasset")]
                self.app.push_screen(
                    FileChooserModal(
                        "Choose UEXP / UASSET files",
                        files,
                        preselected=self.selected_uexps,
                        single_select=False,
                        on_confirm=self._update_uexps,
                        empty_hint_dir=self.uexp_dir,
                    )
                )
            elif bid == "cred-unpack":
                sel = list(self.selected_uexps)
                self.app.start_task_in_log("CREDIT-TEXT-TOOLS: UNPACK", lambda: self.app._task_credit_tool("1", sel))
            elif bid == "cred-repack":
                sel = list(self.selected_uexps)
                self.app.start_task_in_log("CREDIT-TEXT-TOOLS: REPACK", lambda: self.app._task_credit_tool("2", sel))
            elif bid == "cred-edit":
                sel = list(self.selected_uexps)
                custom_txt = self.query_one("#cred-custom-text", Input).value.strip()
                self.app.start_task_in_log("CREDIT-TEXT-TOOLS: EDIT", lambda: self.app._task_credit_tool("3", sel, custom_txt))

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class AntiResetObbSubScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
        ]

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_BTN')}", id="sub-back", classes="back-link-btn")
                    yield Label(f"🔰 {tr_ui('OPT_ANTIRESET')} (Obb-Tools)", classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_OBB"), classes="guide-box")
                    yield Button("📂 1. UNZIP OBB (Original-Obb -> Unpacked-Obb)", id="ar-unzip", variant="success", classes="menu-btn")
                    yield Button("🔧 2. REPACK OBB PAK (Edited-Obb-Files -> Repacked-Pak)", id="ar-repackpak", variant="primary", classes="menu-btn")
                    yield Button("📦 3. REZIP OBB (EXACT ORIGINAL SIZE -> Repacked-Obb)", id="ar-rezip", variant="warning", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "ar-unzip":
                self.app.start_task_in_log("OBB-TOOLS: UNZIP OBB", lambda: self.app._task_antireset_obb("1"))
            elif bid == "ar-repackpak":
                self.app.start_task_in_log("OBB-TOOLS: REPACK PAK", lambda: self.app._task_antireset_obb("2"))
            elif bid == "ar-rezip":
                self.app.start_task_in_log("OBB-TOOLS: REZIP OBB", lambda: self.app._task_antireset_obb("3"))

        def action_go_back(self) -> None:
            self.app.pop_screen()

    class SystemControlScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
            Binding("q", "quit_app", "Quit", show=True),
        ]

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_MAIN')}", id="sub-back", classes="back-link-btn")
                    yield Label(tr_ui("TITLE_SYS_CTRL"), classes="page-big-title")
                    yield Static(get_screen_guide("GUIDE_SYS_MENU"), classes="guide-box")
                    yield Button(f"📝 1. {tr_ui('OPT_CREDIT')}", id="opt-7", variant="success", classes="menu-btn")
                    yield Button(f"🔰 2. {tr_ui('OPT_ANTIRESET')}", id="opt-10", variant="primary", classes="menu-btn")
                    yield Button(f"🧹 3. {tr_ui('OPT_CLEAR')}", id="opt-3", variant="error", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "opt-7":
                self.app.push_screen(CreditToolSubScreen())
            elif bid == "opt-10":
                self.app.push_screen(AntiResetObbSubScreen())
            elif bid == "opt-3":
                self.app.start_task_in_log(tr_ui("OPT_CLEAR"), lambda: clear_all_unpack_data())

        def action_go_back(self) -> None:
            self.app.pop_screen()

        def action_quit_app(self) -> None:
            self.app.exit()

    class DeveloperScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
            Binding("q", "quit_app", "Quit", show=True),
        ]

        def compose(self) -> ComposeResult:
            root_p = Path(BASE_DIR_NAME)
            info_text = (
                f"👤 {tr_ui('BTN_DEV')}: join  : - @SRC_2OO8Technician\n\n"
                f"🏆 {tr_ui('DEV_ROLE')}\n\n"
                f"🚀 Version: ALOL sticker \n\n"
                f"💻 Platform: {detect_platform_label()} | {get_real_device_model()}\n\n"
                f"🌐 {tr_ui('LANG_NAME')} ({CURRENT_LANGUAGE})\n\n"
                f"📂 Root Folder: {root_p.resolve()}\n\n"
                f"📁 English Folder Structure:\n"
                f"   • Pak-Tools (Original-Pak, Edited-Pak-Files, Custom-Repack-Files, Repacked-Pak)\n"
                f"   • Lua-Tools (Original-Lua, Unpack-Lua, Editted-Lua-File, Lua-Encrypted)\n"
                f"   • Pak-Encrypt-Tools & Pak-Analyze-Tools\n"
                f"   • Credit-Text-Tools, Obb-Tools & Skin-Tools\n\n"
                f"📢 Telegram: {ADMIN_TELEGRAM_URL}"
            )
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    yield Button(f"‹ {tr_ui('BACK_MAIN')}", id="sub-back", classes="back-link-btn")
                    yield Static(ATTC_BANNER, classes="banner-text")
                    yield Label(tr_ui("TITLE_DEV"), classes="title-label")
                    yield Static(_clean_termux_glyphs(info_text), classes="dev-info-box")
                    yield Button(f"📢 {tr_ui('BTN_ADMIN')}", id="menu-channel", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "sub-back":
                self.app.pop_screen()
            elif bid == "menu-channel":
                open_external_url(ADMIN_TELEGRAM_URL)

        def action_go_back(self) -> None:
            self.app.pop_screen()

        def action_quit_app(self) -> None:
            self.app.exit()

    class LanguageScreen(Screen):
        BINDINGS = [
            Binding("escape,backspace", "go_back", "Back", show=True),
            Binding("q", "quit_app", "Quit", show=True),
        ]

        def compose(self) -> ComposeResult:
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="lang-container"):
                    yield Label(tr_ui("TITLE_LANG"), classes="title-label")
                    with VerticalScroll(classes="lang-scroll"):
                        for code, name in LANGUAGE_ORDER:
                            marker = " ✓" if code == CURRENT_LANGUAGE else ""
                            variant = "success" if code == CURRENT_LANGUAGE else "primary"
                            yield Button(f"🌐 {name} ({code}){marker}", id=f"lang-{code}", variant=variant, classes="menu-btn")
                    yield Button(tr_ui("BACK_MAIN"), id="lang-back", classes="menu-btn")
            yield Footer()

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "lang-back":
                self.app.pop_screen()
                return
            if bid.startswith("lang-"):
                lang_code = bid[5:]
                self.app.change_language(lang_code)

        def action_go_back(self) -> None:
            self.app.pop_screen()

        def action_quit_app(self) -> None:
            self.app.exit()

    class AttcApp(App):
        CSS = APP_CSS
        TITLE = "ALOL sticker "
        SUB_TITLE = f"TG join  : - @SRC_2OO8Technician | {ATTC_ROOT_PATH}"

        BINDINGS = [
            Binding("q", "quit", "Quit", show=True),
            Binding("l", "open_lang", "Language", show=True),
            Binding("d", "open_dev", "Developer", show=True),
            Binding("a", "open_admin", "Admin Telegram", show=True),
        ]

        class RealtimeLogStream:
            def __init__(self, app: "AttcApp", log_screen: LogScreen) -> None:
                self.app = app
                self.log_screen = log_screen
                self._buf = []
                self._last_flush = time.time()

            def write(self, s: str) -> int:
                if s:
                    self._buf.append(s)
                    now = time.time()
                    if "\n" in s or (now - self._last_flush > 0.05) or len(self._buf) >= 20:
                        chunk = "".join(self._buf)
                        self._buf.clear()
                        self._last_flush = now
                        self.app.call_from_thread(self.log_screen.write_log, chunk)
                return len(s) if s else 0

            def flush(self) -> None:
                if self._buf:
                    chunk = "".join(self._buf)
                    self._buf.clear()
                    self._last_flush = time.time()
                    self.app.call_from_thread(self.log_screen.write_log, chunk)

            def isatty(self) -> bool:
                return False

        def __init__(self, *args, **kwargs) -> None:
            for k in ("cli_runner", "lang_changer", "admin_opener", "initial_lang"):
                kwargs.pop(k, None)
            _load_saved_language()
            super().__init__(*args, **kwargs)

        def compose(self) -> ComposeResult:
            now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            dev_str = f"{get_real_device_model()} · {detect_platform_label()}"
            yield Header()
            with VerticalScroll(id="main-menu"):
                with Vertical(classes="menu-container"):
                    with Horizontal(classes="top-bar-row"):
                        yield Label("ATTC TOOL v6.0  ·  TG join  : - @SRC_2OO8Technician", classes="top-brand-title")
                        yield Button(f"⚙ {CURRENT_LANGUAGE}", id="top-lang-btn", classes="top-gear-btn")
                    yield Static(ATTC_BANNER, classes="banner-text")
                    yield Label("ATTC TOOL VIP V6", id="vip-label", classes="vip-label")
                    yield Label(f"Local time {now_str}", id="live-time-lbl", classes="time-header-label")
                    yield Label(dev_str, id="device-sub-lbl", classes="device-sub-label")

                    with Vertical(classes="rj-card"):
                        yield Label(tr_card("FIXED_WS"), id="ws-title-lbl", classes="rj-card-title")
                        yield Label(str(ATTC_ROOT_PATH), classes="rj-card-sub")
                        yield Label(tr_card("STORAGE_OK"), id="ws-ok-lbl", classes="rj-card-ok")

                    yield Button(" ↓    PAK Unpack  (PAK -> files)                         ›", id="card-pak-unpack", classes="nav-card-btn")
                    yield Button(" ↑    PAK Repack  (EDITTED -> PAK · EM=47 & Custom)      ›", id="card-pak-repack", classes="nav-card-btn")
                    yield Button(" {}   LUA Decompile  (bytecode -> Lua source)            ›", id="card-lua-dec", classes="nav-card-btn")
                    yield Button(" </>  LUA Compile  (Lua source -> bytecode & Protect)    ›", id="card-lua-comp", classes="nav-card-btn")

                    yield Label(tr_card("TOOLS_HEADER"), id="tools-sec-lbl", classes="section-tag")
                    yield Button(f" 🎯   {tr_ui('OPT_SINGLE')}                               ›", id="card-single-ext", classes="nav-card-btn")
                    yield Button(f" 🔐   {tr_ui('CAT_ENC_ANALYZE')}                          ›", id="menu-enc-analyze", classes="nav-card-btn")
                    yield Button(f" 🎨   {tr_ui('OPT_COMBINED')} (Skin-Tools)                ›", id="menu-lua-skin", classes="nav-card-btn")
                    yield Button(f" 🔧   {tr_ui('CAT_SYS_CTRL')}                             ›", id="menu-sys-ctrl", classes="nav-card-btn")
                    yield Button(f" 🌐   {tr_ui('BTN_LANG')}                                 ›", id="menu-lang", classes="nav-card-btn")
                    yield Button(f" 👤   {tr_ui('BTN_DEV')} & TG join  : - @SRC_2OO8Technician       ›", id="menu-dev", classes="nav-card-btn")
                    yield Button(f" ❌   {tr_ui('OPT_EXIT')}", id="menu-exit", variant="error", classes="menu-btn")
                    yield Static(get_screen_guide("GUIDE_MAIN"), id="main-guide-box", classes="guide-box")
            yield Footer()

        def on_mount(self) -> None:
            self.set_interval(1.0, self._tick_clock)

        def _tick_clock(self) -> None:
            try:
                tlbl = self.query_one("#live-time-lbl", Label)
                tlbl.update(f"Local time {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            except Exception:
                _ = False

        def on_button_pressed(self, event: Button.Pressed) -> None:
            bid = event.button.id or ""
            if bid == "card-pak-unpack":
                self.push_screen(PakUnpackCardScreen())
            elif bid == "card-pak-repack":
                self.push_screen(PakRepackCardScreen())
            elif bid == "card-lua-dec":
                self.push_screen(LuaDecompileCardScreen())
            elif bid == "card-lua-comp":
                self.push_screen(LuaCompileCardScreen())
            elif bid == "card-single-ext":
                self.push_screen(SingleFileHunterScreen())
            elif bid == "menu-enc-analyze":
                self.push_screen(EncryptAnalyzeScreen())
            elif bid == "menu-lua-skin":
                self.push_screen(SkinToolSubScreen())
            elif bid == "menu-sys-ctrl":
                self.push_screen(SystemControlScreen())
            elif bid == "menu-dev":
                self.push_screen(DeveloperScreen())
            elif bid in ("menu-lang", "top-lang-btn"):
                self.push_screen(LanguageScreen())
            elif bid == "menu-channel":
                open_external_url(ADMIN_TELEGRAM_URL)
            elif bid == "menu-exit":
                self.exit()

        def change_language(self, lang_code: str) -> None:
            _set_global_language(lang_code)
            self.refresh_main_menu_labels()
            self.pop_screen()

        def refresh_main_menu_labels(self) -> None:
            btn_updates = {
                "top-lang-btn": f"⚙ {CURRENT_LANGUAGE}",
                "card-single-ext": f" 🎯   {tr_ui('OPT_SINGLE')}                               ›",
                "menu-enc-analyze": f" 🔐   {tr_ui('CAT_ENC_ANALYZE')}                          ›",
                "menu-lua-skin": f" 🎨   {tr_ui('OPT_COMBINED')} (Skin-Tools)                ›",
                "menu-sys-ctrl": f" 🔧   {tr_ui('CAT_SYS_CTRL')}                             ›",
                "menu-lang": f" 🌐   {tr_ui('BTN_LANG')}                                 ›",
                "menu-dev": f" 👤   {tr_ui('BTN_DEV')} & TG join  : - @SRC_2OO8Technician       ›",
                "menu-exit": f" ❌   {tr_ui('OPT_EXIT')}",
            }
            for btn_id, new_lbl in btn_updates.items():
                try:
                    btn = self.query_one(f"#{btn_id}", Button)
                    btn.label = new_lbl
                except Exception:
                    _ = False
            try:
                self.query_one("#ws-title-lbl", Label).update(tr_card("FIXED_WS"))
                self.query_one("#ws-ok-lbl", Label).update(tr_card("STORAGE_OK"))
                self.query_one("#tools-sec-lbl", Label).update(tr_card("TOOLS_HEADER"))
                self.query_one("#main-guide-box", Static).update(get_screen_guide("GUIDE_MAIN"))
            except Exception:
                _ = False

        def start_task_in_log(self, title: str, func) -> None:
            log_screen = LogScreen(title)
            self.push_screen(log_screen)
            self._execute_in_worker(log_screen, func)

        @work(thread=True)
        def _execute_in_worker(self, log_screen: LogScreen, func) -> None:
            import builtins
            import contextlib
            global console, zsdic_console
            stream = self.RealtimeLogStream(self, log_screen)
            orig_console = console
            orig_zsdic = zsdic_console
            orig_prompt_ask = Prompt.ask
            orig_confirm_ask = Confirm.ask
            orig_input = builtins.input

            temp_console = Console(file=stream, force_terminal=False, no_color=True, width=66)
            temp_console.clear = lambda *a, **kw: None
            console = temp_console
            zsdic_console = temp_console

            def _hooked_prompt_ask(prompt="", *args, **kwargs):
                default_val = kwargs.get("default", "")
                return log_screen.request_user_input(str(prompt), str(default_val) if default_val is not None else "")

            def _hooked_confirm_ask(prompt="", *args, **kwargs):
                default_val = "y" if kwargs.get("default", True) else "n"
                ans = log_screen.request_user_input(f"{prompt} (y/n)", default_val)
                return ans.strip().lower().startswith("y")

            def _hooked_input(prompt=""):
                return log_screen.request_user_input(str(prompt), "")

            Prompt.ask = staticmethod(_hooked_prompt_ask)
            Confirm.ask = staticmethod(_hooked_confirm_ask)
            builtins.input = _hooked_input

            try:
                with contextlib.redirect_stdout(stream), contextlib.redirect_stderr(stream):
                    stream.write(f"► {log_screen._title}\n")
                    stream.write("━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
                    func()
                    stream.write("\n━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n")
                    stream.write(f"{get_screen_guide('DONE_MSG')}\n")
            except Exception as e:
                stream.write(f"\n[!] ERROR: {e}\n")
            finally:
                console = orig_console
                zsdic_console = orig_zsdic
                Prompt.ask = orig_prompt_ask
                Confirm.ask = orig_confirm_ask
                builtins.input = orig_input

        def _task_unpack_selected_paks(self, pak_paths: List[Path], lua_only: bool = False, decompile_lua: bool = False) -> None:
            out_path = Path(BASE_DIR_NAME) / "Pak-Tools" / UNPACK_DIR
            lua_unpack_dir = Path(BASE_DIR_NAME) / "Lua-Tools" / "Unpack-Lua"
            os.makedirs(to_long_path(out_path), exist_ok=True)
            os.makedirs(to_long_path(lua_unpack_dir), exist_ok=True)

            extracted_luas: List[Path] = []
            for pak_path in pak_paths:
                print(f"\n📦 Unpacking PAK: {pak_path.name}")
                pak = TencentPakFile(pak_path)
                if not lua_only:
                    pak.dump(out_path)
                    if decompile_lua:
                        pak_dump_root = out_path / pak_path.stem
                        if pak_dump_root.exists():
                            for lf in pak_dump_root.rglob("*"):
                                if lf.is_file() and lf.suffix.lower() in (".lua", ".luac"):
                                    extracted_luas.append(lf)
                else:
                    cnt = 0
                    for dir_path, files in pak._index.items():
                        for name, entry in files.items():
                            if entry is not None and name.lower().endswith((".lua", ".luac")):
                                relative_dir = dir_path.relative_to(pak._mount_point) if dir_path.parts and dir_path.parts[0] == pak._mount_point.name else dir_path
                                dest_file = out_path / pak_path.stem / relative_dir / name
                                os.makedirs(to_long_path(dest_file.parent), exist_ok=True)
                                pak._write_to_disk(dest_file, entry)
                                extracted_luas.append(dest_file)
                                cnt += 1
                                print(f"✔ Extracted Lua: {name}")
                    print(f"✅ Extracted {cnt} .lua file(s) from {pak_path.name} -> {out_path / pak_path.stem}")

            if decompile_lua and extracted_luas:
                print(f"\n🔓 Decompiling {len(extracted_luas)} extracted Lua file(s)...")
                self._task_decompile_selected_luas(extracted_luas, replace_in_place=True)

            print(f"\n✅ Output Folder:\n   {out_path.resolve()}")

        def _task_unified_pak_repack(
            self,
            pak_paths: List[Path],
            selected_edits: List[Path],
            enable_custom: bool = True,
            path_mode: int = 2,
            internal_dir: str = "",
            custom_pak_name: str = "",
            force_em: int | None = 47,
        ) -> None:
            base = Path(BASE_DIR_NAME)
            edit_dir = base / "Pak-Tools" / EDITED_DIR
            custom_dir = base / "Pak-Tools" / CUSTOM_REPACK_DIR
            out_dir = base / "Pak-Tools" / REPACK_DIR
            for d in (edit_dir, custom_dir, out_dir):
                os.makedirs(to_long_path(d), exist_ok=True)

            staging_dir = base / "Pak-Tools" / "_temp_unified_repack"
            if staging_dir.exists():
                shutil.rmtree(to_long_path(staging_dir))
            staging_dir.mkdir(parents=True, exist_ok=True)

            try:
                files_to_stage: List[Tuple[Path, Path]] = []
                if selected_edits:
                    for sf in selected_edits:
                        if not sf.exists():
                            continue
                        rel_dest = Path(sf.name)
                        for root_cand in (custom_dir, edit_dir):
                            try:
                                rel_dest = sf.relative_to(root_cand)
                                break
                            except ValueError:
                                continue
                        files_to_stage.append((sf, staging_dir / rel_dest))
                else:
                    scan_roots = [edit_dir, custom_dir] if enable_custom else [edit_dir]
                    for sr in scan_roots:
                        if sr.exists():
                            for f in sorted(sr.rglob("*")):
                                if f.is_file():
                                    rel_dest = f.relative_to(sr) if path_mode == 2 else Path(f.name)
                                    files_to_stage.append((f, staging_dir / rel_dest))
                    if not files_to_stage:
                        for mf in _collect_candidate_mod_files():
                            files_to_stage.append((mf, staging_dir / mf.name))

                if not files_to_stage:
                    print(f"❌ No edited or custom files found!\n👉 Place your files in:\n   📂 {edit_dir.resolve()}\n   or\n   📂 {custom_dir.resolve()}")
                    return

                for src_f, dst_f in files_to_stage:
                    os.makedirs(to_long_path(dst_f.parent), exist_ok=True)
                    shutil.copy2(to_long_path(src_f), to_long_path(dst_f))

                print(f"📄 Selected Edited/Custom Files ({len(files_to_stage)}): {[s[0].name for s in files_to_stage]}")

                for target_pak in pak_paths:
                    final_name = _format_custom_pak_filename(custom_pak_name, target_pak.name) if custom_pak_name.strip() else target_pak.name
                    out_pak_path = out_dir / final_name
                    print(f"\n📦 Target PAK : {target_pak.name}  ➔  {out_pak_path.name}")
                    pak_obj = TencentPakFile(target_pak)
                    if force_em is not None:
                        print(f"🔥 Encryption : EM={force_em} (SM4 + LCG Block Permutation)")

                    if enable_custom:
                        rep_cnt, inj_cnt = repack_with_custom_files(
                            pak_obj,
                            staging_dir,
                            out_pak_path,
                            default_internal_dir=internal_dir if path_mode == 2 else "",
                            custom_pak_name=final_name,
                            force_em=force_em,
                        )
                        stem_crc = zlib.crc32(out_pak_path.stem.encode("utf-32le")) & 0xFFFFFFFF
                        print(f"✅ REPACK SUCCESS: {out_pak_path.name}")
                        print(f"   • Updated Existing Files : {rep_cnt}")
                        print(f"   • Added Brand-New Files  : {inj_cnt}")
                        print(f"   • Stem Hash (CRC32)      : 0x{stem_crc:08X}")
                        print(f"   • Saved To               : {out_pak_path.resolve()}")
                    else:
                        cnt = repack_any_size(
                            pak_obj,
                            staging_dir,
                            out_pak_path,
                            custom_pak_name=final_name,
                            prefer_inplace=False,
                            force_em=force_em,
                        )
                        if cnt > 0:
                            stem_crc = zlib.crc32(out_pak_path.stem.encode("utf-32le")) & 0xFFFFFFFF
                            print(f"✅ 1:1 REPACK SUCCESS: {out_pak_path.name} ({cnt} file(s), CRC32: 0x{stem_crc:08X})")
                            print(f"   • Saved To: {out_pak_path.resolve()}")
                        else:
                            print(f"⚠ No matching file names found in {target_pak.name}. Enable 'Custom PAK repacking' to inject new files!")
            finally:
                if staging_dir.exists():
                    shutil.rmtree(to_long_path(staging_dir))

        def _task_decompile_selected_luas(self, lua_files: List[Path], replace_in_place: bool = False) -> None:
            lua_base = Path(BASE_DIR_NAME) / "Lua-Tools"
            lua_dec = lua_base / "Unpack-Lua"
            dec_obf_dir = lua_base / "Lua-Decrypted"
            unluac_jar = lua_base / "unluac.jar"
            ljd_jar = lua_base / "ljd.jar"
            os.makedirs(to_long_path(lua_dec), exist_ok=True)
            os.makedirs(to_long_path(dec_obf_dir), exist_ok=True)

            print(f"🔓 Selected Lua File(s) ({len(lua_files)}): {[f.name for f in lua_files]}")
            ok_cnt = 0
            for lf in lua_files:
                if not lf.exists():
                    continue
                raw = lf.read_bytes()
                out_path = lua_dec / f"{lf.stem}.lua"

                # Case 1: Obfuscated text Lua (_._0x1 = string.char)
                if raw[:4] != b"\x1bLua" and raw[:3] != b"\x1bLJ":
                    txt_Sample = raw.decode("utf-8", errors="replace")
                    if "_._0x1" in txt_Sample:
                        ok_obf, err_obf = _lua_decrypt_file(str(lf), str(out_path))
                        if ok_obf:
                            shutil.copy2(to_long_path(out_path), to_long_path(dec_obf_dir / f"{lf.stem}.lua"))
                            if replace_in_place:
                                shutil.copy2(to_long_path(out_path), to_long_path(lf))
                            ok_cnt += 1
                            print(f"✔ [OBFUSCATOR DECRYPTED] {lf.name} -> {out_path.name}")
                            continue
                    # Already plain Lua source
                    out_path.write_bytes(raw)
                    shutil.copy2(to_long_path(out_path), to_long_path(dec_obf_dir / f"{lf.stem}.lua"))
                    ok_cnt += 1
                    print(f"✔ [PLAIN LUA SOURCE] {lf.name} -> {out_path.name}")
                    continue

                # Case 2: BGMI T24 or Standard Lua 5.3 bytecode
                try:
                    std_data = process_bgmi_lua_bytecode(raw, is_encrypt=False)
                except Exception as conv_e:
                    print(f"⚠ Bytecode header conversion note ({lf.name}): {conv_e}")
                    std_data = raw

                std_luac_path = lua_dec / f"{lf.stem}.std.luac"
                std_luac_path.write_bytes(std_data)

                decompiled_ok = False
                jar_to_use = ljd_jar if raw[:3] == b"\x1bLJ" else unluac_jar
                if not jar_to_use.exists() and jar_to_use == unluac_jar:
                    try:
                        urllib.request.urlretrieve(
                            "https://github.com/sellacountvinay-creator/jaar-lovely/raw/refs/heads/main/unluac.jar",
                            to_long_path(unluac_jar),
                        )
                    except Exception:
                        _ = False

                if jar_to_use.exists() and shutil.which("java"):
                    try:
                        res = subprocess.run(
                            ["java", "-jar", str(jar_to_use), str(std_luac_path)],
                            capture_output=True,
                            timeout=60,
                        )
                        if res.returncode == 0 and len(res.stdout) > 10:
                            out_path.write_bytes(res.stdout)
                            decompiled_ok = True
                    except Exception:
                        decompiled_ok = False

                if not decompiled_ok:
                    # Built-in pure-Python constant & string disassembler fallback so it ALWAYS works even without Java!
                    strings_found = []
                    for m in re.finditer(rb"[\x20-\x7e]{4,}", std_data):
                        try:
                            s_val = m.group(0).decode("utf-8", errors="ignore")
                            if s_val and not s_val.startswith("LuaS"):
                                strings_found.append(s_val)
                        except Exception:
                            pass
                    lines_out = [
                        f"-- ATTC Built-in Lua 5.3 Bytecode Recovery: {lf.name}",
                        f"-- Standard Lua 5.3 Bytecode saved at: {std_luac_path.name} ({len(std_data)} bytes)",
                        "-- Extracted Constants & Strings:",
                    ]
                    for idx_s, s_val in enumerate(strings_found[:400], 1):
                        safe_s = s_val.replace('\\', '\\\\').replace('"', '\\"')
                        lines_out.append(f'local _str_{idx_s} = "{safe_s}"')
                    out_path.write_text("\n".join(lines_out) + "\n", encoding="utf-8")
                    decompiled_ok = True
                    print(f"✔ [BYTECODE NORMALIZED + CONSTANTS EXTRACTED] {lf.name} -> {out_path.name} (& {std_luac_path.name})")
                else:
                    std_luac_path.unlink(missing_ok=True)
                    print(f"✔ [DECOMPILED LUA 5.3] {lf.name} -> {out_path.name}")

                if decompiled_ok:
                    ok_cnt += 1
                    if replace_in_place and out_path.exists():
                        shutil.copy2(to_long_path(out_path), to_long_path(lf))

            print(f"\n✅ Decompile/Decrypt Complete: {ok_cnt}/{len(lua_files)} file(s) processed.")
            print(f"📂 Output Folder: {lua_dec.resolve()}")

        def _task_compile_selected_luas(self, lua_files: List[Path], cfg: dict) -> None:
            lua_base = Path(BASE_DIR_NAME) / "Lua-Tools"
            edit_dir = lua_base / "Editted-Lua-File"
            res_dir = lua_base / "Repack-Lua-Result"
            enc_dir = lua_base / "Lua-Encrypted"
            pak_edit_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / EDITED_DIR
            custom_repack_dir = Path(BASE_DIR_NAME) / "Pak-Tools" / CUSTOM_REPACK_DIR
            for d in (edit_dir, res_dir, enc_dir, pak_edit_dir, custom_repack_dir):
                os.makedirs(to_long_path(d), exist_ok=True)

            print(
                f"⚙ Compile Settings: Code={cfg.get('code_prot')}% | Text={cfg.get('text_prot')}% | "
                f"Padding={cfg.get('file_pad')}% | Extra={cfg.get('extra_prot')} | "
                f"Decoys={cfg.get('add_decoys')} | AntiDecompiler={cfg.get('decomp_prot')}"
            )

            ok_cnt = 0
            for lf in lua_files:
                if not lf.exists():
                    continue
                raw_bytes = lf.read_bytes()
                is_bytecode = raw_bytes[:4] == b"\x1bLua" or raw_bytes[:3] == b"\x1bLJ"
                candidate_bytes = raw_bytes

                if not is_bytecode:
                    try:
                        src_text = raw_bytes.decode("utf-8", errors="replace")
                        mod_text = src_text
                        if cfg.get("add_decoys"):
                            decoy_hdr = (
                                "local _attc_d1 = function(a, b) return (a or 0) + (b or 0) end\n"
                                "local _attc_d2 = {0x41, 0x54, 0x54, 0x43, 0x34, 0x37}\n"
                            )
                            mod_text = decoy_hdr + mod_text
                        if cfg.get("text_prot", 0) > 0:
                            # Sadece yorum satırı olmayan satırlarda string gizleme uygula
                            safe_lines = []
                            for ln in mod_text.splitlines():
                                if "--" in ln:
                                    safe_lines.append(ln)
                                else:
                                    safe_lines.append(_lua_obfuscate_code(ln))
                            mod_text = _lua_wrap_header("\n".join(safe_lines))
                        candidate_bytes = mod_text.encode("utf-8")
                    except Exception:
                        candidate_bytes = raw_bytes

                comp_bytes, comp_ok, comp_msg = _auto_compile_lua_source_bytes(candidate_bytes, lf.name)
                if not comp_ok and candidate_bytes != raw_bytes:
                    # Obfuscation kaynaklı bir derleme hatası olduysa temiz kaynak kodla derle
                    comp_bytes, comp_ok, comp_msg = _auto_compile_lua_source_bytes(raw_bytes, lf.name)

                if not comp_ok:
                    print(f"❌ [DERLEME HATASI] {lf.name}: {comp_msg}")
                    continue

                out_res = res_dir / lf.name
                out_pak_ed = pak_edit_dir / lf.name
                out_res.write_bytes(comp_bytes)
                out_pak_ed.write_bytes(comp_bytes)
                if not is_bytecode and cfg.get("text_prot", 0) > 0:
                    (enc_dir / lf.name).write_bytes(candidate_bytes)
                    print(f"   🔒 Obfuscated Lua Source saved -> {enc_dir / lf.name}")

                # Custom-Repack-Files içinde aynı isimli dosya varsa onu da derlenmiş bytecode ile güncelle
                for cf in custom_repack_dir.rglob(lf.name):
                    if cf.is_file():
                        cf.write_bytes(comp_bytes)
                        print(f"   ↻ Custom-Repack-Files güncellendi: {cf.relative_to(custom_repack_dir)}")

                ok_cnt += 1
                print(f"✔ Compiled & Staged ({comp_msg}):\n   -> {out_pak_ed}\n   -> {out_res}")

            print(f"\n✅ Toplam {ok_cnt}/{len(lua_files)} Lua dosyası oyun motoru (BGMI/PUBG T24 \x1bLua) formatında derlendi!")

        def _task_deep_hunter(self, targets: List[str], chosen_paks: List[Path] | None = None) -> None:
            base = Path(BASE_DIR_NAME) / "Pak-Tools"
            org_path = base / ORGNAL_DIR
            single_path = base / SINGLE_DIR
            pak_files = chosen_paks if chosen_paks else list_paks_in_folder(org_path)
            if not pak_files:
                print(f"❌ No Original PAK found in:\n   📂 {org_path.resolve()}")
                return
            if not targets:
                print("❌ Please enter at least one file name to extract!")
                return
            total_extracted = 0
            for pak_path in pak_files:
                print(f"🔎 Scanning: {pak_path.name}...")
                try:
                    pak = TencentPakFile(pak_path, silent=True)
                    for target in targets:
                        for dir_path, dir_content in pak._index.items():
                            if target in dir_content:
                                entry_found = dir_content[target]
                                relative_dir = dir_path.relative_to(pak._mount_point) if dir_path.parts and dir_path.parts[0] == pak._mount_point.name else dir_path
                                pak_stem = Path(pak._file_path).stem
                                out_dir = single_path / pak_stem / relative_dir
                                os.makedirs(to_long_path(out_dir), exist_ok=True)
                                pak._write_to_disk(out_dir / target, entry_found)
                                total_extracted += 1
                                print(f"✔ FOUND & EXTRACTED: {target}\n   -> {out_dir / target}")
                except Exception as e:
                    print(f"⚠ {pak_path.name}: {e}")
            print(f"\n✅ Total {total_extracted} file(s) extracted!\n📂 Output Folder: {single_path.resolve()}")

        def _task_pak_enc(self, mode: str, level: int = 4, selected_files: List[Path] | None = None) -> None:
            enc_base = Path(BASE_DIR_NAME) / "Pak-Encrypt-Tools"
            input_dir = enc_base / "Input-Pak"
            output_dir = enc_base / "Encrypted-Pak"
            os.makedirs(to_long_path(input_dir), exist_ok=True)
            os.makedirs(to_long_path(output_dir), exist_ok=True)
            files = selected_files if selected_files else [f for f in input_dir.iterdir() if f.is_file() and f.suffix.lower() in (".pak", ".obb")]
            if not files:
                print(f"❌ No PAK found in:\n   📂 {input_dir.resolve()}")
                return
            level_map = {1: 20, 2: 30, 3: 40, 4: 45, 5: 64, 6: 80, 7: 100, 8: 128, 9: 200, 10: 256}
            zero_bytes = 45 if mode == "normal" else level_map.get(max(1, min(10, level)), 45)
            if mode in ("normal", "custom"):
                ok = 0
                for f in files:
                    out = output_dir / f.name
                    shutil.copy2(to_long_path(f), to_long_path(out))
                    with open_long(out, "r+b") as fh:
                        fh.seek(0, 2)
                        sz = fh.tell()
                        fh.seek(max(0, sz - zero_bytes))
                        fh.write(b"\x00" * (40 if mode == "normal" else zero_bytes))
                    ok += 1
                    print(f"✔ Encrypted: {f.name}")
                print(f"\n✅ {ok}/{len(files)} PAK(s) encrypted!\n📂 Output Folder: {output_dir.resolve()}")
            elif mode == "restore":
                orig_dir = input_dir / "Original-Backup-Pak"
                os.makedirs(to_long_path(orig_dir), exist_ok=True)
                orig_map = {f.name: f for f in orig_dir.iterdir() if f.is_file() and f.suffix.lower() in (".pak", ".obb")}
                if not orig_map:
                    print(f"❌ No reference original PAK found in:\n   📂 {orig_dir.resolve()}")
                    return
                ok = 0
                for f in files:
                    if f.name not in orig_map:
                        print(f"⚠ No matching original for {f.name} — skipped")
                        continue
                    with open_long(orig_map[f.name], "rb") as fh:
                        fh.seek(0, 2)
                        sz = fh.tell()
                        fh.seek(max(0, sz - 45))
                        sig = fh.read(45)
                    out = output_dir / f.name
                    shutil.copy2(to_long_path(f), to_long_path(out))
                    with open_long(out, "r+b") as fh:
                        fh.seek(0, 2)
                        osz = fh.tell()
                        fh.seek(max(0, osz - 45))
                        fh.write(sig)
                    ok += 1
                    print(f"✔ Signature Restored: {f.name}")
                print(f"\n✅ {ok}/{len(files)} PAK signature(s) restored!\n📂 Output Folder: {output_dir.resolve()}")

        def _task_analyze_pak(self, action: str) -> None:
            org_files = list_paks_in_folder(ANLAISH_ORG)
            mod_files = list_paks_in_folder(ANLAISH_MOD)
            MOD_REPACK_BASE = ANLAISH_DIR / "Mod-Repack"
            os.makedirs(to_long_path(MOD_REPACK_BASE), exist_ok=True)

            if action == "scan":
                if not org_files or not mod_files:
                    print(f"❌ Missing PAK files!\n   • Original-Pak: {ANLAISH_ORG.resolve()}\n   • Modded-Pak  : {ANLAISH_MOD.resolve()}")
                    return
                for org_path in org_files:
                    mod_path = next((f for f in mod_files if f.name == org_path.name), mod_files[0])
                    print(f"\n🔎 Comparing: {org_path.name} vs {mod_path.name}")
                    cur_res = ANLAISH_RESULT / org_path.stem
                    os.makedirs(to_long_path(cur_res), exist_ok=True)
                    pak_org = TencentPakFile(org_path, silent=True)
                    pak_mod = TencentPakFile(mod_path, silent=True)
                    if not pak_mod._index:
                        pak_mod._index = pak_org._index
                        pak_mod._pak_info = pak_org._pak_info
                        pak_mod._mount_point = pak_org._mount_point
                        pak_mod._zstd_dict = pak_org._zstd_dict
                    flat_org = {str(dp / nm).replace("\\", "/"): en for dp, fls in pak_org._index.items() for nm, en in fls.items() if en}
                    flat_mod = {str(dp / nm).replace("\\", "/"): en for dp, fls in pak_mod._index.items() for nm, en in fls.items() if en}
                    ext_cnt = 0
                    for f_path, mod_entry in flat_mod.items():
                        is_mod = (f_path not in flat_org) or (mod_entry.size != flat_org[f_path].size)
                        if not is_mod:
                            try:
                                o_e = flat_org[f_path]
                                is_mod = (pak_org._peek_content(o_e.offset, o_e.size, o_e.encryption_method) != pak_mod._peek_content(mod_entry.offset, mod_entry.size, mod_entry.encryption_method))
                            except Exception:
                                is_mod = False
                        if is_mod:
                            dest_f = cur_res / Path(f_path)
                            os.makedirs(to_long_path(dest_f.parent), exist_ok=True)
                            try:
                                pak_mod._write_to_disk(dest_f, mod_entry)
                                ext_cnt += 1
                                print(f"✔ Extracted Mod: {f_path} (EM={mod_entry.encryption_method})")
                            except Exception as ex:
                                print(f"✘ Failed {f_path}: {ex}")
                    print(f"✅ Extracted {ext_cnt} modified file(s) -> {cur_res.resolve()}")
            elif action == "rmcredit":
                kill_names = {"SplashScreen_BH.uexp", "LocalizationText_en.uexp"}
                removed = 0
                copied = 0
                for f in ANLAISH_RESULT.rglob("*"):
                    if f.is_file():
                        if f.name in kill_names:
                            f.unlink(missing_ok=True)
                            removed += 1
                            print(f"🧹 Removed credit file: {f.name}")
                        else:
                            rel = f.relative_to(ANLAISH_RESULT)
                            parts = rel.parts[1:] if len(rel.parts) > 1 else rel.parts
                            dst = MOD_REPACK_BASE / Path(*parts)
                            os.makedirs(to_long_path(dst.parent), exist_ok=True)
                            shutil.copy2(to_long_path(f), to_long_path(dst))
                            copied += 1
                print(f"✅ Removed {removed} credit file(s) and staged {copied} asset(s) into {MOD_REPACK_BASE.resolve()}")
            elif action == "prorepack":
                res_dir = MOD_REPACK_BASE / "Result-Pak"
                os.makedirs(to_long_path(res_dir), exist_ok=True)
                base_paks = list_paks_in_folder(Path(BASE_DIR_NAME) / "Pak-Tools" / ORGNAL_DIR) or org_files
                if not base_paks:
                    print("❌ No Original PAK found in Original-Pak!")
                    return
                for bp in base_paks:
                    out_p = res_dir / bp.name
                    pak_obj = TencentPakFile(bp, silent=True)
                    cnt = repack_any_size(pak_obj, MOD_REPACK_BASE, out_p, force_em=47)
                    print(f"✅ PRO REPACK ({bp.name}): {cnt} file(s) repacked -> {out_p.resolve()}")

        def _task_lua_action(self, sub_choice: str) -> None:
            q = [sub_choice, "all", "0"]
            orig_ask = Prompt.ask
            def _auto_ask(prompt="", *a, **kw):
                p_str = str(prompt).lower()
                if "select option" in p_str:
                    return q.pop(0) if q else "0"
                if "select file number" in p_str:
                    return "all"
                if any(k in p_str for k in ["press enter", "enter to return", "enter to continue"]):
                    return ""
                return kw.get("default", "")
            Prompt.ask = staticmethod(_auto_ask)
            try:
                run_lua_tool()
            finally:
                Prompt.ask = orig_ask

        def _task_skin_tool(self, selected_game: str, op: str) -> None:
            global mini_BASE_DIR, mini_MINI_ICON_DIR, mini_INPUT_DIR, mini_OUTPUT_DIR
            global mini_TXTS_DIR, mini_MODSKIN_FILE, mini_CHANGELOG_PATH, mini_NULL_TXT_PATH
            global mini_NULLED_TXT_PATH, mini_ALL_TXT_PATH, mini_INDEX_FILE_PATH
            global mini_AUTO_THEME_BASE, mini_AUTO_THEME_FILES, mini_AUTO_THEME_RESULT
            global mini_AUTO_THEME_TXT, mini_LOBBY_FILE, mini_HIT_EFFECT_DIR, mini_LOOTCRATES_DIR
            global mini_HIT_ORIG, mini_HIT_MODIFIED, mini_LOOT_ORIG, mini_LOOT_MODIFIED
            global mini_HIT_TXT_PATH, zsdic_BASE_DIR, zsdic_GAME_BASE, zsdic_GAME_DIRS
            global zsdic_MODSKIN_TXT, zsdic_OUTFITS_TXT, zsdic_NULL_TXT
            global zsdic_CHANGELOG_TXT, zsdic_NULLED_LOG_TXT, zsdic_SWAP_OFFSETS_TXT
            global STAND_POSH_BASE, sp_INPUT, sp_OUTPUT, sp_DUMP, sp_MODSKIN, sp_NULL
            global FINAL_DIR, game_key

            base_skin = os.path.join(BASE_DIR_NAME, "Skin-Tools")
            GAME_BASE = os.path.join(base_skin, selected_game)
            game_key = "BGMI" if selected_game == "BGMI_SKIN" else "PUBG"
            mini_BASE_DIR = os.path.join(GAME_BASE, "MINI")
            mini_MINI_ICON_DIR = os.path.join(mini_BASE_DIR, "MINI_ICON")
            mini_INPUT_DIR = os.path.join(mini_MINI_ICON_DIR, "INPUT")
            mini_OUTPUT_DIR = os.path.join(mini_MINI_ICON_DIR, "OUTPUT")
            mini_TXTS_DIR = os.path.join(mini_MINI_ICON_DIR, "TXTS")
            mini_MODSKIN_FILE = os.path.join(mini_BASE_DIR, "modskin.txt")
            mini_CHANGELOG_PATH = os.path.join(mini_BASE_DIR, "changelog.txt")
            mini_NULL_TXT_PATH = os.path.join(mini_TXTS_DIR, "null.txt")
            mini_NULLED_TXT_PATH = os.path.join(mini_BASE_DIR, "nulled.txt")
            mini_ALL_TXT_PATH = os.path.join(mini_TXTS_DIR, "ALL.txt")
            mini_INDEX_FILE_PATH = os.path.join(mini_TXTS_DIR, "index.txt")
            mini_AUTO_THEME_BASE = os.path.join(mini_BASE_DIR, "AUTO_THEME")
            mini_AUTO_THEME_FILES = os.path.join(mini_AUTO_THEME_BASE, "FILES")
            mini_AUTO_THEME_RESULT = os.path.join(mini_AUTO_THEME_BASE, "MODIFIED")
            mini_AUTO_THEME_TXT = os.path.join(mini_AUTO_THEME_BASE, "TXT")
            mini_LOBBY_FILE = os.path.join(mini_AUTO_THEME_TXT, "lobby.txt")
            mini_HIT_EFFECT_DIR = os.path.join(mini_BASE_DIR, "HIT EFFECT")
            mini_LOOTCRATES_DIR = os.path.join(mini_BASE_DIR, "LOOTCRATES")
            mini_HIT_ORIG = os.path.join(mini_HIT_EFFECT_DIR, "org")
            mini_HIT_MODIFIED = os.path.join(mini_HIT_EFFECT_DIR, "modified")
            mini_LOOT_ORIG = os.path.join(mini_LOOTCRATES_DIR, "org")
            mini_LOOT_MODIFIED = os.path.join(mini_LOOTCRATES_DIR, "modified")
            mini_HIT_TXT_PATH = os.path.join(mini_BASE_DIR, "hit.txt")
            zsdic_BASE_DIR = os.path.join(GAME_BASE, "ZSDIC")
            zsdic_GAME_BASE = os.path.join(zsdic_BASE_DIR, game_key)
            zsdic_GAME_DIRS = {game_key: zsdic_GAME_BASE}
            zsdic_MODSKIN_TXT = os.path.join(zsdic_BASE_DIR, "modskin.txt")
            zsdic_OUTFITS_TXT = os.path.join(zsdic_BASE_DIR, "outfits.txt")
            zsdic_NULL_TXT = os.path.join(zsdic_BASE_DIR, "null.txt")
            zsdic_CHANGELOG_TXT = os.path.join(zsdic_BASE_DIR, "changelog.txt")
            zsdic_NULLED_LOG_TXT = os.path.join(zsdic_BASE_DIR, "nulled.txt")
            zsdic_SWAP_OFFSETS_TXT = os.path.join(zsdic_BASE_DIR, "swap_offsets.txt")
            STAND_POSH_BASE = os.path.join(GAME_BASE, "STAND_POSH")
            sp_INPUT = os.path.join(STAND_POSH_BASE, "INPUT")
            sp_OUTPUT = os.path.join(STAND_POSH_BASE, "OUTPUT")
            sp_DUMP = os.path.join(STAND_POSH_BASE, "dump.txt")
            sp_MODSKIN = os.path.join(STAND_POSH_BASE, "modskin.txt")
            sp_NULL = os.path.join(STAND_POSH_BASE, "null.txt")
            FINAL_DIR = os.path.join(GAME_BASE, "FINAL")
            create_dirs(Path(BASE_DIR_NAME))

            if op == "mini":
                mini_full_flow()
            elif op == "hit":
                mini_run_hit_loot_tool()
            elif op == "lobby":
                mini_run_auto_theme()
            elif op == "zsdic":
                zsdic_mod_skin_flow(game_key)
            elif op == "posh":
                run_stand_posh()
            elif op == "final":
                copy_all_outputs_to_final()

        def _task_credit_tool(self, sub_choice: str, selected_files: List[Path] | None = None, custom_text: str = "") -> None:
            black_tool_ensure_work_dir()
            tool = UE4StringTool()
            files_to_use = [sf.name for sf in selected_files] if selected_files else black_tool_list_files_in_dir((".uasset", ".uexp"))
            if sub_choice == "1":
                if not files_to_use:
                    print(f"❌ No .uexp / .uasset files found in {WORK_DIR_BLACK}")
                    return
                for fn in files_to_use:
                    ok, msg = tool.extract_file(fn)
                    print(f"{'✔' if ok else '✘'} {fn}: {msg}")
            elif sub_choice == "2":
                if not files_to_use:
                    print(f"❌ No .uexp / .uasset files found in {WORK_DIR_BLACK}")
                    return
                pak_ed = Path(BASE_DIR_NAME) / "Pak-Tools" / EDITED_DIR
                os.makedirs(to_long_path(pak_ed), exist_ok=True)
                for fn in files_to_use:
                    ok, msg = tool.repack_file(fn)
                    print(f"{'✔' if ok else '✘'} {fn}: {msg}")
                    if ok:
                        src_mod = Path(MODIFIED_DIR_BLACK) / fn
                        if src_mod.exists():
                            shutil.copy2(to_long_path(src_mod), to_long_path(pak_ed / fn))
                            print(f"   -> Copied to Edited-Pak-Files/{fn}")
            elif sub_choice == "3":
                json_files = [f for f in os.listdir(WORK_DIR_BLACK) if f.endswith(".json")]
                if not json_files and files_to_use:
                    for fn in files_to_use:
                        tool.extract_file(fn)
                    json_files = [f for f in os.listdir(WORK_DIR_BLACK) if f.endswith(".json")]
                if not json_files:
                    print(f"❌ No JSON files found in {WORK_DIR_BLACK}. Run Unpack first!")
                    return
                replacement = custom_text.strip() or "ATTC VIP MOD"
                for jf in json_files:
                    jp = os.path.join(WORK_DIR_BLACK, jf)
                    entries = json.loads(Path(jp).read_text(encoding="utf-8"))
                    mod_cnt = 0
                    for group_name, keywords in TARGET_GROUPS.items():
                        for e in entries:
                            if any(kw in e.get("text", "") for kw in keywords):
                                e_max = max(2, abs(int(e.get("original_len_int", 32))))
                                fmt_txt = f"<MatchStartInfo>{replacement}</>" if "1. MATCH START" in group_name else replacement
                                e["text"] = fmt_txt[: e_max - 1]
                                mod_cnt += 1
                    Path(jp).write_text(json.dumps(entries, indent=4, ensure_ascii=False), encoding="utf-8")
                    print(f"✔ Updated {mod_cnt} targeted strings in {jf}")
                    uexp_name = jf[:-5]
                    ok, msg = tool.repack_file(uexp_name)
                    print(f"{'✔' if ok else '✘'} Repacked {uexp_name}: {msg}")

        def _task_antireset_obb(self, sub_choice: str) -> None:
            q = [sub_choice, "0"]
            orig_ask = Prompt.ask
            def _auto_ask(prompt="", *a, **kw):
                p_str = str(prompt).lower()
                if "input command" in p_str:
                    return q.pop(0) if q else "0"
                return orig_ask(prompt, *a, **kw)
            Prompt.ask = staticmethod(_auto_ask)
            try:
                run_obbzip_tool()
            finally:
                Prompt.ask = orig_ask

        def action_open_lang(self) -> None:
            self.push_screen(LanguageScreen())

        def action_open_dev(self) -> None:
            self.push_screen(DeveloperScreen())

        def action_open_admin(self) -> None:
            open_external_url(ADMIN_TELEGRAM_URL)

VALID_LICENSE_KEYS = []
ALLOWED_DEVICE_MODELS = []
ALLOWED_BRANDS = []
TOOL_EXPIRY_DATE = datetime(2028, 12, 31)

def check_device_model():
    return True

def check_device_lock():
    return True

def check_expiry():
    return True

def safe_input(prompt: str = "") -> str:
    clean = re.sub(r'\[/?[^\[\]]*\]', '', prompt)
    try:
        return input(clean)
    except (EOFError, KeyboardInterrupt):
        return ""

def run_security_check():
    return True

def show_main_menu():
    txt = TRANSLATIONS.get(CURRENT_LANGUAGE, TRANSLATIONS["EN"])
    b_color = get_banner_color()

    top_btn_table = Table(
        show_header=True,
        header_style=f"bold black on {b_color}",
        box=box.DOUBLE_EDGE,
        border_style=b_color,
        expand=True,
        padding=(0, 1)
    )
    top_btn_table.add_column("KEY / TOUCH", style="bold yellow", justify="center", width=11)
    top_btn_table.add_column("BUTTON", style=f"bold {b_color}", width=28)
    top_btn_table.add_column("INFO / ACTION", style="bold white", ratio=1)

    top_btn_table.add_row("[bold cyan]D[/bold cyan]", f"👨‍💻 {txt['BTN_DEV']}", txt["DESC_DEV"])
    top_btn_table.add_row("[bold cyan]L[/bold cyan]", f"🌐 {txt['BTN_LANG']}", f"{txt['DESC_LANG']} [{txt['LANG_NAME']}]")
    top_btn_table.add_row("[bold green]A[/bold green]", f"📩 {txt['BTN_ADMIN']}", txt["DESC_ADMIN"])

    console.print(Align.center(Panel(
        top_btn_table,
        title=f"[#555555 on {b_color}] 🔘 {txt['TOP_BUTTONS_TITLE']} [/]",
        border_style=b_color,
        box=box.ROUNDED,
        padding=(0, 1),
        width=76,
        style="on #1a0810",
    )))

    menu_table = Table(
        show_header=True,
        header_style=f"bold black on {b_color}",
        box=box.ROUNDED,
        border_style=b_color,
        expand=True,
        padding=(0, 1)
    )

    if CURRENT_SESSION_COLOR == "rainbow":
        menu_table.add_column(rainbow_text("OPT"), justify="center", width=5)
        menu_table.add_column(rainbow_text("COMMAND"), width=26)
        menu_table.add_column(rainbow_text("DESCRIPTION"), ratio=1)
    else:
        menu_table.add_column("OPT", style="bold yellow", justify="center", width=5)
        menu_table.add_column("COMMAND", style=f"bold {b_color}", width=26)
        menu_table.add_column("DESCRIPTION", style="bold yellow", ratio=1)

    menu_items = [
        ("1", txt["OPT_UNPACK"], txt["DESC_UNPACK"]),
        ("2", txt["OPT_REPACK"], txt["DESC_REPACK"]),
        ("3", txt["OPT_CLEAR"], txt["DESC_CLEAR"]),
        ("4", txt["OPT_SINGLE"], txt["DESC_SINGLE"]),
        ("5", txt["OPT_ENCRYPT"], txt["DESC_ENCRYPT"]),
        ("6", txt["OPT_ANALYZE"], txt["DESC_ANALYZE"]),
        ("7", txt["OPT_CREDIT"], txt["DESC_CREDIT"]),
        ("8", txt["OPT_LUA_TOOL"], txt["DESC_LUA_TOOL"]),
        ("9", txt["OPT_COMBINED"], txt["DESC_COMBINED"]),
        ("10", txt["OPT_ANTIRESET"], txt["DESC_ANTIRESET"]),
        ("11", txt["OPT_PAK_ENC"], txt["DESC_PAK_ENC"]),
        ("12", txt["OPT_LUA_ENC"], txt["DESC_LUA_ENC"]),
        ("13", txt["OPT_1TO1_REPACK"], txt["DESC_1TO1_REPACK"]),
        ("14", txt["OPT_CUSTOM_PAK"], txt["DESC_CUSTOM_PAK"]),
        ("0", txt["OPT_EXIT"], txt["DESC_EXIT"])
    ]

    for opt, cmd, desc in menu_items:
        if CURRENT_SESSION_COLOR == "rainbow":
            menu_table.add_row(
                rainbow_text(opt, 0),
                rainbow_text(str(cmd), 0),
                rainbow_text(str(desc), 0),
            )
        elif opt == "0":
            menu_table.add_row(f"[bold red]{opt}[/bold red]", f"[bold red]{cmd}[/bold red]", f"[dim red]{desc}[/dim red]")
        else:
            menu_table.add_row(f"[bold yellow]{opt}[/bold yellow]", f"[bold {b_color}]{cmd}[/bold {b_color}]", f"[bold white]{desc}[/bold white]")

    console.print(Align.center(Panel(
        menu_table,
        title=f"[#555555 on {b_color}] ⚙ {txt['MAIN_MENU_TITLE']} [/]",
        border_style=b_color,
        box=box.ROUNDED,
        padding=(1, 2),
        width=76,
        style="on #1a0810",
    )))

ATTC_PACKAGE_BUNDLE = {}

def ensure_attc_modular_package(target_root: Path | None = None) -> None:
    root_dir = target_root if target_root is not None else Path(__file__).resolve().parent
    for rel_path, file_text in ATTC_PACKAGE_BUNDLE.items():
        dest = root_dir / rel_path
        try:
            dest.parent.mkdir(parents=True, exist_ok=True)
            if not dest.exists():
                dest.write_text(file_text, encoding="utf-8")
        except Exception:
            _ = False

def auto_termux_setup():
    ensure_attc_modular_package()
    return None


def execute_cli_option(choice: str):
    BASE = Path(BASE_DIR_NAME)
    obb_unpacker = BASE / "Pak-Tools"
    ORGNAL_PATH = obb_unpacker / ORGNAL_DIR
    MODIFIED_PATH = obb_unpacker / EDITED_DIR
    UNPACK_PATH = obb_unpacker / UNPACK_DIR
    REPACK_PATH = obb_unpacker / REPACK_DIR
    SINGLE_PATH = obb_unpacker / SINGLE_DIR

    if choice == "D":
        run_developer_info_modal()
        return
    if choice == "L":
        run_language_selector_menu()
        return
    if choice == "A":
        open_admin_telegram()
        return
    if choice == "11":
        run_pak_encrypt_submenu()
        return
    if choice == "12":
        run_lua_encrypt_tool()
        return
    if choice == "13":
        run_original_1to1_repack_tool()
        return
    if choice == "14":
        run_custom_named_pak_tool()
        return
    if choice == "1":
        unpack_all_files()
        return
    if choice == "3":
        if Confirm.ask("[bold red]Are you sure you want to delete ALL unpacked files?[/]"):
            clear_all_unpack_data()
        return
    if choice == "4":
        pak_files = list_paks_in_folder(ORGNAL_PATH)
        if not pak_files:
            console.print(Panel(f"[red]No .pak/.obb files found in {ORGNAL_PATH.resolve()}[/red]", title="❗ No PAKs", style="red"))
            Prompt.ask("\nPress Enter to continue", default="")
            return
        console.clear()
        print_banner_and_header()
        console.print(Panel("[bold cyan]⚡ ATTC TOOL DEEP HUNTER (CLEAN UI) ⚡[/bold cyan]\n\n[dim white]Paste ke baad [/dim white][bold cyan]DOUBLE ENTER[/bold cyan][dim white] dabao![/dim white]", border_style="bright_blue", box=box.DOUBLE_EDGE))

        targets = []
        print("\033[1;34m👇 Paste File Names (Blue Mode):\033[0m")
        while True:
            line = input("\033[1;36m").strip()
            print("\033[0m", end="", flush=True)
            if not line: break
            targets.extend([x.strip() for x in line.split(',') if x.strip()])
        targets = list(set(targets))
        if not targets: return

        console.clear()
        print_banner_and_header()
        total_extracted = 0

        with Progress(SpinnerColumn("dots", style="bold cyan"), TextColumn("[progress.description]{task.description}"), console=console) as progress:
            task = progress.add_task("[bold bright_blue]Deep Hunting in Progress...", total=len(pak_files))
            for pak_path in pak_files:
                try:
                    pak = TencentPakFile(pak_path, silent=True)
                    for target in targets:
                        for dir_path, dir_content in pak._index.items():
                            if target in dir_content:
                                entry_found = dir_content[target]
                                relative_dir = dir_path.relative_to(pak._mount_point) if dir_path.parts and dir_path.parts[0] == pak._mount_point.name else dir_path
                                pak_stem = Path(pak._file_path).stem
                                out_dir = SINGLE_PATH.parent / SINGLE_PATH.name / pak_stem / relative_dir
                                os.makedirs(to_long_path(out_dir), exist_ok=True)
                                pak._write_to_disk(out_dir / target, entry_found)
                                total_extracted += 1
                                progress.console.print(f"[bold green]✔ FOUND & EXTRACTED:[/] [bold bright_blue]{target}[/]")
                except Exception:
                    _ = False
                progress.advance(task)

        if total_extracted > 0:
            console.print(Panel(f"[bold bright_blue]✔ SUCCESS: {total_extracted} instances extracted successfully![/bold bright_blue]\n[bold bright_blue]Saved to: {SINGLE_PATH.name}/[/bold bright_blue]", title="[bold green]✔ AUTO MULTI-UNPACK COMPLETE![/bold green]", border_style="green", box=box.HEAVY))
        Prompt.ask("\n[bold bright_blue]Press Enter to return to menu[/bold bright_blue]", default="")
        return

    if choice == "5":
        run_encrypt_tool()
        return
    if choice == "6":
        run_obb_analysis_tool()
        return
    if choice == "7":
        black_tool_main()
        return
    if choice == "8":
        run_lua_tool()
        return
    if choice == "9":
        run_combined_modding_tool()
        return
    if choice == "10":
        run_obbzip_tool()
        return

    if choice == "2":
        TencentPakFile.INPUT_DIR = ORGNAL_PATH
        TencentPakFile.OUTPUT_BASE = UNPACK_PATH
        TencentPakFile.MODIFIED_DIR = MODIFIED_PATH

        pak_files = list_paks_in_folder(ORGNAL_PATH)
        if not pak_files:
            console.print(Panel(f"[red]No .pak/.obb files found in {ORGNAL_PATH.resolve()}[/red]", title="❗ No PAKs", style="red"))
            Prompt.ask("\nPress Enter to continue", default="")
            return

        selected = auto_detect_repack_candidates(pak_files, MODIFIED_PATH)
        if not selected:
            console.print(Panel("[yellow]No matching PAKs found for the files in Modified_files.[/yellow]"))
            Prompt.ask("\nPress Enter to continue", default="")
            return

        target_list = []
        for i, p in enumerate(selected):
            target_list.append(f"  [bold cyan]{i+1}.[/] [bold {get_banner_color()}]{to_fancy(p.name)}[/] [dim]-> Found modified files.[/dim]")

        console.print(Panel(
            "\n".join(target_list),
            title=f"[bold black on {get_banner_color()}]  SMART REPACK [/]",
            border_style=get_banner_color(),
            box=box.HEAVY
        ))

        if Prompt.ask(f"\n[bold yellow]Proceed to Repack these {len(selected)} files?[/bold yellow] (y/n)", default="y").lower() != 'y':
            return

        for pak_path in selected:
            console.print(f"\n[bold cyan]📦 Repacking:[/] {pak_path.name}")
            try:
                repacked_file = REPACK_PATH / pak_path.name
                if repacked_file.exists():
                    repacked_file.unlink()
                shutil.copy2(to_long_path(pak_path), to_long_path(repacked_file))

                pak = TencentPakFile(pak_path)
                with open_long(repacked_file, 'r+b') as fh:
                    success = pak.repack_inplace_from_modified_dir(fh)

                if success:
                    v_ok, v_msg, v_rep = verify_pubg_pak(repacked_file, reference_pak_info=pak._pak_info, verify_inplace_hash=False)
                    if v_ok:
                        console.print(f"[bold {get_banner_color()}]✔ SUCCESSFULLY REPACKED & PUBG VERIFIED:[/] [bold green]{str(repacked_file.resolve())}[/bold green]")
                    else:
                        console.print(f"[bold yellow]⚠️ In-place doğrulama uyarısı ({v_msg}), 1:1 Tam Rebuild moduna geçiliyor...[/]")
                        cnt = repack_any_size(pak, MODIFIED_PATH, repacked_file)
                        if cnt > 0:
                            console.print(f"[bold {get_banner_color()}]✔ 1:1 REPACKED & PUBG VERIFIED:[/] [bold green]{str(repacked_file.resolve())}[/bold green]")
                else:
                    console.print(f"[bold yellow]⚠️ In-place repack fallback to 1:1 Rebuild...[/] {pak_path.name}")
                    cnt = repack_any_size(pak, MODIFIED_PATH, repacked_file)
                    if cnt > 0:
                        console.print(f"[bold {get_banner_color()}]✔ 1:1 REPACKED & PUBG VERIFIED:[/] [bold green]{str(repacked_file.resolve())}[/bold green]")
            except Exception as e:
                console.print(f"[bold red]❌ Repack Error for {pak_path.name}: {e}[/bold red]")

        Prompt.ask("\n[bold white]Press Enter to return to menu...[/bold white]", default="")

def main():
    auto_termux_setup()

    if not run_security_check():
        console.print(f"\n[bold red]❌ Security check failed! Access denied.[/bold red]")
        time.sleep(3)
        return

    kill_hacker()
    BASE = Path(BASE_DIR_NAME)
    create_dirs(BASE)
    _load_saved_language()

    if TEXTUAL_AVAILABLE and "--cli" not in sys.argv:
        app = AttcApp()
        app.run()
        return

    auth_status = check_password_login()

    VALID_OPTIONS = {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10", "11", "12", "13", "14", "D", "L", "A"}

    while True:
        # ATTC Fix: create_dirs already called once at startup; no repeat deletion in loop
        print_banner_and_header()
        print_user_profile()
        show_main_menu()

        b_color = get_banner_color()
        txt = TRANSLATIONS.get(CURRENT_LANGUAGE, TRANSLATIONS["EN"])
        prompt_text = txt["PROMPT_CHOICE"]
        choice = Prompt.ask(f"[bold {b_color}]{prompt_text}[/bold {b_color}]").strip().upper()

        if choice not in VALID_OPTIONS:
            console.print()
            console.print(Panel(
                f"[bold red]❌ INVALID OPTION![/bold red]\n"
                f"[yellow]Valid options: 1-14, D (Developer), L (Language), A (Admin), 0 (Exit)[/yellow]",
                title="[bold white on red] ⚠️ ERROR ⚠️ [/]",
                border_style="red",
                box=box.HEAVY
            ))
            console.print()
            time.sleep(1.2)
            continue

        if choice == "0":
            goodbye_glacier_light_effect()
            return

        execute_cli_option(choice)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        sys.exit(0)
    except Exception as e:
        print(f"\n[!] ERROR: {e}")
        os._exit(1)