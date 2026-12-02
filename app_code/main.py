import json
import os

from kivy.app import App
from kivy.clock import Clock
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.checkbox import CheckBox
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from kivy.utils import escape_markup

try:
    import updater  # provided by the .exe; absent when running main.py directly
except ImportError:
    updater = None

HERE = os.path.dirname(os.path.abspath(__file__))
# Saved NEXT to app_code (not inside it), so an update never wipes your tasks
DATA_FILE = os.path.join(os.path.dirname(HERE), "tasks.json")


def read_version():
    try:
        with open(os.path.join(HERE, "version.txt"), encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return "?"


class TodoLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=12, spacing=8, **kwargs)
        self.tasks = self.load()

        self.add_widget(Label(text="To-Do List", font_size=26, size_hint=(1, None), height=48))

        row = BoxLayout(size_hint=(1, None), height=48, spacing=8)
        self.input = TextInput(hint_text="New task, then press Enter", multiline=False,
                               font_size=18)
        self.input.bind(on_text_validate=self.add_from_input)
        add_btn = Button(text="Add", size_hint=(None, 1), width=90)
        add_btn.bind(on_press=self.add_from_input)
        row.add_widget(self.input)
        row.add_widget(add_btn)
        self.add_widget(row)

        scroll = ScrollView()
        self.list_box = GridLayout(cols=1, spacing=4, size_hint_y=None)
        self.list_box.bind(minimum_height=self.list_box.setter("height"))
        scroll.add_widget(self.list_box)
        self.add_widget(scroll)

        self.summary = Label(text="", size_hint=(1, None), height=30)
        self.add_widget(self.summary)
        clear_btn = Button(text="Clear completed", size_hint=(1, None), height=44,background_normal="",background_color=(0.1,0.7,0.2,1))
        clear_btn.bind(on_press=self.clear_done)
        self.add_widget(clear_btn)

        self.version = Label(text="To-Do  -  Version " + read_version(), font_size=13,
                             size_hint=(1, None), height=22)
        self.notice = Label(text="", font_size=13, size_hint=(1, None), height=22)
        self.add_widget(self.version)
        self.add_widget(self.notice)

        self.refresh()
        Clock.schedule_interval(self.check_update_notice, 5)

    # ---- data ---------------------------------------------------------------
    def load(self):
        try:
            with open(DATA_FILE, encoding="utf-8") as f:
                data = json.load(f)
            return [{"text": str(t["text"]), "done": bool(t.get("done"))}
                    for t in data if isinstance(t, dict) and "text" in t]
        except (OSError, ValueError, TypeError):
            return []

    def save(self):
        try:
            tmp = DATA_FILE + ".tmp"
            with open(tmp, "w", encoding="utf-8") as f:
                json.dump(self.tasks, f)
            os.replace(tmp, DATA_FILE)
        except OSError:
            self.notice.text = "Could not save tasks to " + DATA_FILE

    # ---- actions ------------------------------------------------------------
    def add_task(self, text):
        text = text.strip()[:200]
        if not text:
            return False
        self.tasks.append({"text": text, "done": False})
        self.save()
        self.refresh()
        return True

    def add_from_input(self, *_):
        if self.add_task(self.input.text):
            self.input.text = ""
        Clock.schedule_once(lambda dt: setattr(self.input, "focus", True), 0.05)

    def set_done(self, index, value):
        if 0 <= index < len(self.tasks):
            self.tasks[index]["done"] = bool(value)
            self.save()
            Clock.schedule_once(lambda dt: self.refresh(), 0)  # redraw the strike-through

    def delete(self, index):
        if 0 <= index < len(self.tasks):
            del self.tasks[index]
            self.save()
            self.refresh()

    def clear_done(self, *_):
        self.tasks = [t for t in self.tasks if not t["done"]]
        self.save()
        self.refresh()

    # ---- display ---------------------------------------------------------------
    def summary_text(self):
        if not self.tasks:
            return "Nothing to do - add a task above"
        done = sum(1 for t in self.tasks if t["done"])
        return "%d of %d done" % (done, len(self.tasks))

    def refresh(self):
        self.list_box.clear_widgets()
        for i, task in enumerate(self.tasks):
            row = BoxLayout(size_hint_y=None, height=44, spacing=8)
            box = CheckBox(active=task["done"], size_hint=(None, 1), width=44)
            box.bind(active=lambda cb, value, i=i: self.set_done(i, value))
            text = escape_markup(task["text"])
            label = Label(text="[s]%s[/s]" % text if task["done"] else text, markup=True,
                          halign="left", valign="middle",
                          color=(0.6, 0.6, 0.6, 1) if task["done"] else (1, 1, 1, 1))
            label.bind(size=lambda lbl, size: setattr(lbl, "text_size", size))
            remove = Button(text="X", size_hint=(None, 1), width=44)
            remove.bind(on_press=lambda btn, i=i: self.delete(i))
            for w in (box, label, remove):
                row.add_widget(w)
            self.list_box.add_widget(row)
        self.summary.text = self.summary_text()

    def check_update_notice(self, dt):
        """Tell the user when a downloaded update is waiting for a restart."""
        if updater:
            v = updater.staged_version()
            if v:
                self.notice.text = "Update %s downloaded - restart the app to install it" % v


class TodoApp(App):
    title = "To-Do"

    def build(self):
        return TodoLayout()


if __name__ == "__main__":
    TodoApp().run()
