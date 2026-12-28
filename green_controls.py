import json

PATH = "app_pojavlauncher/src/main/assets/default.json"

BG = -1726259680      # سبز تیره نیمه‌شفاف (#991B5E20)
STROKE = -10027162    # سبز نئونی (#FF66FF66)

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
    button["bgColor"] = BG
    button["strokeColor"] = STROKE
    button["strokeWidth"] = 2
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
for j in data.get("mJoystickDataList", []):
    j["bgColor"] = BG
    j["strokeColor"] = STROKE
    j["strokeWidth"] = 2

with open(PATH, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False)
print("green controls applied")
