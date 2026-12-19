import os
import json
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.popup import Popup
from kivy.uix.textinput import TextInput
from kivy.core.window import Window
from kivy.metrics import dp

PURPLE = (0.65, 0.25, 0.95, 1)
DARK = (0.07, 0.04, 0.12, 1)

DEFAULTS = {
    "General": 95, "Red Dot": 90, "2X Scope": 85,
    "4X Scope": 80, "Sniper Scope": 50, "Free Look": 75
}

WEAPONS = {
    "SKS": [195,185,180,160,100,150],
    "SVD": [190,180,175,165,110,145],
    "Woodpecker": [195,190,180,170,100,150],
    "Desert Eagle": [200,190,175,160,100,150],
    "P90": [190,185,170,155,90,145],
    "KORD": [185,180,170,160,90,145]
}

class SNOOBApp(App):
    def build(self):
        self.title = "SNOOB FF BLACK HEART"
        Window.clearcolor = DARK
        self.file = os.path.join(self.user_data_dir, "settings.json")
        self.settings = self.load_settings()

        root = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))

        header = Label(
            text="[b]🐉 SNOOB FF V2.0[/b]\n[color=bb66ff]BLACK HEART EDITION 🦋💜[/color]",
            markup=True, font_size="23sp", size_hint_y=None, height=dp(95)
        )
        root.add_widget(header)

        scroll = ScrollView()
        menu = BoxLayout(orientation="vertical", spacing=dp(8), size_hint_y=None)
        menu.bind(minimum_height=menu.setter("height"))

        items = [
            ("🎯 CUSTOM SENSITIVITY", self.custom),
            ("✏️ EDIT SENSITIVITY", self.edit),
            ("🔫 WEAPON SETTINGS", self.weapons),
            ("⚡ DRAG HEADSHOT GUIDE", self.drag),
            ("📱 DEVICE OPTIMIZER", self.optimizer),
            ("💾 VIEW SAVED SETTINGS", self.view),
            ("👑 ABOUT SNOOB FF", self.about),
            ("🔄 RESET DEFAULT", self.reset),
            ("🧠 SMART SENSITIVITY", self.smart),
            ("📱 DEVICE PROFILE", self.profile),
            ("🎮 FPS & GRAPHICS GUIDE", self.fps),
            ("🎯 HEADSHOT TRAINING", self.training),
            ("📊 AIM ACCURACY TRACKER", self.accuracy),
        ]

        for title, action in items:
            btn = Button(
                text=title, size_hint_y=None, height=dp(52),
                background_normal="", background_color=(0.20,0.08,0.32,1),
                color=(1,1,1,1), font_size="15sp"
            )
            btn.bind(on_release=lambda instance, fn=action: fn())
            menu.add_widget(btn)

        scroll.add_widget(menu)
        root.add_widget(scroll)

        root.add_widget(Label(
            text="[color=bb66ff]BLACK HEART 🖤 | SNOOB FF[/color]",
            markup=True, size_hint_y=None, height=dp(30)
        ))
        return root

    def load_settings(self):
        try:
            with open(self.file, "r") as f:
                return json.load(f)
        except:
            return DEFAULTS.copy()

    def save(self):
        with open(self.file, "w") as f:
            json.dump(self.settings, f, indent=4)

    def popup(self, title, message):
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(10))
        scroll = ScrollView()
        label = Label(text=message, size_hint_y=None, halign="left", valign="top")
        label.bind(texture_size=lambda obj, size: setattr(obj, "size", (size[0], size[1])))
        scroll.add_widget(label)
        content.add_widget(scroll)
        close = Button(text="FERMER", size_hint_y=None, height=dp(48),
                       background_normal="", background_color=PURPLE)
        content.add_widget(close)
        pop = Popup(title=title, content=content, size_hint=(.9,.8))
        close.bind(on_release=pop.dismiss)
        pop.open()

    def ask(self, title, fields, callback):
        content = BoxLayout(orientation="vertical", padding=dp(12), spacing=dp(8))
        inputs = {}
        for name in fields:
            content.add_widget(Label(text=name, size_hint_y=None, height=dp(28)))
            field = TextInput(multiline=False, input_filter="int",
                              size_hint_y=None, height=dp(45))
            inputs[name] = field
            content.add_widget(field)

        buttons = BoxLayout(size_hint_y=None, height=dp(48), spacing=dp(8))
        save = Button(text="SAVE", background_normal="", background_color=PURPLE)
        cancel = Button(text="CANCEL")
        buttons.add_widget(save)
        buttons.add_widget(cancel)
        content.add_widget(buttons)
        pop = Popup(title=title, content=content, size_hint=(.9,.8))
        save.bind(on_release=lambda *_: (callback(inputs), pop.dismiss()))
        cancel.bind(on_release=pop.dismiss)
        pop.open()

    def custom(self):
        def update(inputs):
            try:
                for name, field in inputs.items():
                    value = int(field.text)
                    if not 0 <= value <= 200:
                        raise ValueError()
                    self.settings[name] = value
                self.save()
                self.popup("SUCCESS", "✅ SENSITIVITY SAVED!")
            except:
                self.popup("ERROR", "Antre valè ant 0 ak 200.")
        self.ask("CUSTOM SENSITIVITY", list(self.settings), update)

    def edit(self):
        self.custom()

    def view(self):
        self.popup("SAVED SETTINGS", "\n".join(
            f"{k}: {v}" for k,v in self.settings.items()))

    def weapons(self):
        self.popup("WEAPON SETTINGS",
            "Desert Eagle: Drag Headshot\nWoodpecker: Precise Aim\n"
            "SKS / SVD: Controlled Drag\nP90 / KORD: Short Drag")

    def drag(self):
        self.popup("DRAG HEADSHOT GUIDE",
            "1. Aim near upper chest.\n2. Drag smoothly upward.\n"
            "3. Practice in Training Ground.")

    def optimizer(self):
        self.popup("DEVICE OPTIMIZER",
            "• Close background apps.\n• Keep storage free.\n"
            "• Keep phone cool.\n• Use stable internet.")

    def about(self):
        self.popup("ABOUT SNOOB FF",
            "🐉 SNOOB FF V2.0\nBLACK HEART EDITION 🖤\nCreated by BLACK HEART.")

    def reset(self):
        def confirm(*args):
            self.settings = DEFAULTS.copy()
            self.save()
            self.popup("RESET", "✅ DEFAULT SETTINGS RESTORED!")
        self.ask("RESET DEFAULT", ["Tape 1 pou konfime"], 
                 lambda fields: confirm() if fields["Tape 1 pou konfime"].text == "1" else None)

    def smart(self):
        def choose(inputs):
            weapon = inputs["Weapon"].text.strip().lower()
            names = ["General","Red Dot","2X Scope","4X Scope","Sniper Scope","Free Look"]
            for key, values in WEAPONS.items():
                if weapon == key.lower():
                    self.settings.update(dict(zip(names, values)))
                    self.save()
                    self.popup("SMART SENSITIVITY", key + " settings saved!\nApply manually in Free Fire.")
                    return
            self.popup("ERROR", "Weapon: SKS, SVD, Woodpecker, Desert Eagle, P90, KORD")
        self.ask("SMART SENSITIVITY", ["Weapon"], choose)

    def profile(self):
        self.popup("SAMSUNG GALAXY XCover Pro",
            "Recommended starting sensitivity:\nGeneral 190\nRed Dot 185\n"
            "2X Scope 180\n4X Scope 170\nSniper 100\nFree Look 150\n\n"
            "Keep phone cool and close background apps.")

    def fps(self):
        self.popup("FPS & GRAPHICS GUIDE",
            "Graphics: Smooth\nHigh FPS: ON if stable\n"
            "High Resolution: OFF if lagging\nShadows: OFF if available.\n"
            "Test stability in Training Ground.")

    def training(self):
        self.popup("HEADSHOT TRAINING",
            "DESERT EAGLE: short upward drag.\n"
            "WOODPECKER: precise aim.\nSKS / SVD: controlled shots.\n"
            "P90 / KORD: short movements.\n\n"
            "Daily challenge: practice in Training Ground.")

    def accuracy(self):
        def calculate(inputs):
            try:
                shots = int(inputs["Total shots"].text)
                heads = int(inputs["Headshots"].text)
                if shots <= 0 or heads < 0 or heads > shots:
                    raise ValueError()
                percent = heads / shots * 100
                result = f"Shots: {shots}\nHeadshots: {heads}\nAccuracy: {percent:.2f}%"
                result += "\n🔥 EXCELLENT AIM!" if percent >= 70 else (
                    "\n💪 GOOD WORK!" if percent >= 40 else "\n🎯 KEEP TRAINING!")
                self.popup("TRAINING RESULTS", result)
            except:
                self.popup("ERROR", "Verifye kantite shots ak headshots yo.")
        self.ask("AIM ACCURACY TRACKER", ["Total shots", "Headshots"], calculate)

import traceback

app = SNOOBApp()

try:
    app.run()
except Exception:
    try:
        with open(os.path.join(app.user_data_dir, "crash.log"), "w", encoding="utf-8") as f:
            traceback.print_exc(file=f)
    except Exception:
        pass
    raise
