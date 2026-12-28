import json

PATH = "app_pojavlauncher/src/main/assets/default.json"

NAMES = {
    "Jump": "پرش", "Off\nHand": "دست\nدوم", "Offhand": "دست دوم", "Menu": "منو",
    "Crouch": "خم شدن", "Right\nClick": "کلیک\nراست", "Left\nClick": "کلیک\nچپ",
    "Middle\nClick": "کلیک\nوسط", "Inv.": "کوله", "Sprint": "دویدن",
    "Hide\nGUI": "مخفی\nکردن", "Pause": "توقف", "Inventory": "کوله",
    "Exit\nMenu": "خروج از\nمنو", "CTRL": "کنترل", "Shift": "شیفت",
    "Third\nPerson": "دید\nسوم شخص", "Debug\nMenu": "اطلاعات\nبازی",
    "Mouse\nToggle": "موس", "Chat": "چت", "Keyboard": "کیبورد",
    "HUD\nToggle": "نمایش\nHUD", "Drop\nItem": "انداختن\nآیتم",
    "Player\nList": "لیست\nبازیکنان", "More": "بیشتر",
}

def paint(button):
    name = button.get("name", "")
    if name.startswith("Welcome"):
        button["name"] = "به ویرایشگر خوش آمدید.\nبرای تغییر، روی دکمه بزنید.\nگزینه‌های بیشتر در چرخ‌دنده بالاست."
    else:
        button["name"] = NAMES.get(name, name)

with open(PATH, encoding="utf-8") as f:
    data = json.load(f)

for b in data["mControlDataList"]:
    paint(b)
for drawer in data.get("mDrawerDataList", []):
    paint(drawer["properties"])
    for b in drawer["buttonProperties"]:
        paint(b)
with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
print("green controls applied")

# چیدمان‌های آماده، ساخته‌شده از روی چیدمان پیش‌فرض
import copy, os

def preset(filename, hide, bigger, opacity):
    d = copy.deepcopy(data)
    for b in d["mControlDataList"]:
        key = b.get("keycodes", [0])[0]
        if key in hide:
            b["displayInGame"] = False
        if key in bigger:
            b["width"] *= 1.1
            b["height"] *= 1.1
        b["opacity"] = opacity
    with open(os.path.join(os.path.dirname(PATH), filename), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False)

# کلیدها: 32 پرش، 340 خم شدن، -3 کلیک چپ، -4 کلیک راست، -6 کلیک وسط، 70 دست دوم
preset("gl_bedwars.json", hide={-6, 70}, bigger={32, 340, -4}, opacity=0.8)
preset("gl_pvp.json", hide={-6}, bigger={32, -3}, opacity=0.7)
preset("gl_build.json", hide=set(), bigger={-4, -6, 340}, opacity=0.6)
