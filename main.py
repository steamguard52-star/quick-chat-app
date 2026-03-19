import tkinter as tk
from tkinter import messagebox, ttk
import pyautogui
import pyperclip
import json
import os
import time

# Имя файла для хранения данных
DATA_FILE = "answers.json"

def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "Привет": "Здравствуйте!",
        "Минутку": "Сейчас проверю...",
        "Ок": "Принято!"
    }

def save_data(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)

class ChatApp:
    def __init__(self, root):
        self.root = root
        self.root.title("QuickChat Pro")
        self.root.attributes("-topmost", True)
        self.root.geometry("250x450")
        self.root.configure(bg="#2c3e50")
        
        self.data = load_data()
        self.buttons_frame = tk.Frame(root, bg="#2c3e50")
        self.buttons_frame.pack(fill="both", expand=True)
        
        self.create_main_menu()

    def create_main_menu(self):
        # Очистка старых кнопок
        for widget in self.buttons_frame.winfo_children():
            widget.destroy()

        tk.Label(self.buttons_frame, text="Ваши ответы:", fg="white", bg="#2c3e50", font=("Arial", 10, "bold")).pack(pady=10)

        for label, content in self.data.items():
            btn = tk.Button(
                self.buttons_frame, text=label,
                command=lambda c=content: self.paste_text(c),
                width=25, bg="#3498db", fg="white", relief="flat", pady=5
            )
            btn.pack(pady=3, padx=10)

        # Кнопка настроек в самом низу
        settings_btn = tk.Button(root, text="⚙ Настройки", command=self.open_settings, bg="#95a5a6", fg="black")
        settings_btn.pack(side="bottom", fill="x", pady=5)

    def paste_text(self, text):
        pyperclip.copy(text)
        time.sleep(0.1)
        pyautogui.hotkey('ctrl', 'v')

    def open_settings(self):
        settings_win = tk.Toplevel(self.root)
        settings_win.title("Настройки ответов")
        settings_win.geometry("300x400")
        settings_win.attributes("-topmost", True)

        tk.Label(settings_win, text="Добавить/Изменить (введите название):").pack(pady=5)
        name_entry = tk.Entry(settings_win, width=30)
        name_entry.pack()

        tk.Label(settings_win, text="Текст ответа:").pack(pady=5)
        text_entry = tk.Text(settings_win, width=30, height=5)
        text_entry.pack()

        def add_item():
            name = name_entry.get().strip()
            content = text_entry.get("1.0", tk.END).strip()
            if name and content:
                self.data[name] = content
                save_data(self.data)
                self.create_main_menu()
                messagebox.showinfo("Успех", f"Кнопка '{name}' добавлена!")
            else:
                messagebox.showwarning("Ошибка", "Заполните все поля")

        def delete_item():
            name = name_entry.get().strip()
            if name in self.data:
                del self.data[name]
                save_data(self.data)
                self.create_main_menu()
                messagebox.showinfo("Удалено", f"Кнопка '{name}' удалена")
            else:
                messagebox.showerror("Ошибка", "Такой кнопки нет")

        tk.Button(settings_win, text="Сохранить / Обновить", command=add_item, bg="#2ecc71").pack(pady=10)
        tk.Button(settings_win, text="Удалить по названию", command=delete_item, bg="#e74c3c", fg="white").pack()
        
        tk.Label(settings_win, text="\nСписок текущих кнопок:", font=("Arial", 8, "italic")).pack()
        for k in self.data.keys():
            tk.Label(settings_win, text=f"• {k}", font=("Arial", 8)).pack()

if __name__ == "__main__":
    root = tk.Tk()
    app = ChatApp(root)
    root.mainloop()
