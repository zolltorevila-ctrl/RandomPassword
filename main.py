import tkinter as tk
from tkinter import ttk, messagebox
from password_generator import PasswordGenerator

class PasswordGeneratorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Random Password Generator")
        self.root.geometry("850x600")
        self.root.resizable(True, True)
        
        # Инициализация генератора
        try:
            self.generator = PasswordGenerator()
        except Exception as e:
            messagebox.showerror("Ошибка", f"Не удалось загрузить генератор: {e}")
            self.root.quit()
            return
        
        self.setup_ui()
        self.update_history_display()
    
    def setup_ui(self):
        main_frame = ttk.Frame(self.root, padding="15")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # ===== Левая панель: Настройки =====
        settings_frame = ttk.LabelFrame(main_frame, text="Настройки пароля", padding="15")
        settings_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=False, padx=(0, 15))
        
        # Ползунок длины
        ttk.Label(settings_frame, text="Длина пароля:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(0, 5))
        
        length_frame = ttk.Frame(settings_frame)
        length_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.length_var = tk.IntVar(value=12)
        self.length_scale = ttk.Scale(length_frame, from_=4, to=50, orient=tk.HORIZONTAL, 
                                       variable=self.length_var, command=self.update_length_label)
        self.length_scale.pack(side=tk.LEFT, fill=tk.X, expand=True)
        
        self.length_label = ttk.Label(length_frame, text="12", width=5)
        self.length_label.pack(side=tk.RIGHT, padx=(10, 0))
        
        # Чекбоксы
        ttk.Label(settings_frame, text="Включить символы:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        self.use_digits = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, text="🔢 Цифры (0-9)", variable=self.use_digits).pack(anchor=tk.W, pady=2)
        
        self.use_letters = tk.BooleanVar(value=True)
        ttk.Checkbutton(settings_frame, text="🔤 Буквы (A-Z, a-z)", variable=self.use_letters).pack(anchor=tk.W, pady=2)
        
        self.use_symbols = tk.BooleanVar(value=False)
        ttk.Checkbutton(settings_frame, text="✨ Спецсимволы (!@#$%...)", variable=self.use_symbols).pack(anchor=tk.W, pady=2)
        
        # Кнопка генерации
        self.generate_btn = ttk.Button(settings_frame, text="🔐 Сгенерировать пароль", 
                                        command=self.generate_password, width=25)
        self.generate_btn.pack(pady=(20, 10))
        
        # Отображение сгенерированного пароля
        ttk.Label(settings_frame, text="Сгенерированный пароль:", font=("Arial", 10, "bold")).pack(anchor=tk.W, pady=(10, 5))
        
        self.password_text = tk.Text(settings_frame, height=2, font=("Consolas", 12), wrap=tk.WORD)
        self.password_text.pack(fill=tk.X, pady=(0, 10))
        
        # Кнопка копирования
        self.copy_btn = ttk.Button(settings_frame, text="📋 Копировать", command=self.copy_to_clipboard)
        self.copy_btn.pack(fill=tk.X)
        
        # ===== Правая панель: История =====
        history_frame = ttk.LabelFrame(main_frame, text="История паролей", padding="10")
        history_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)
        
        # Кнопка очистки
        btn_frame = ttk.Frame(history_frame)
        btn_frame.pack(fill=tk.X, pady=(0, 10))
        
        self.clear_btn = ttk.Button(btn_frame, text="🗑 Очистить историю", command=self.clear_history)
        self.clear_btn.pack(side=tk.RIGHT)
        
        # Таблица истории
        columns = ("Дата", "Пароль", "Длина", "Сложность")
        self.history_tree = ttk.Treeview(history_frame, columns=columns, show="headings", height=18)
        
        self.history_tree.heading("Дата", text="Дата и время")
        self.history_tree.heading("Пароль", text="Пароль")
        self.history_tree.heading("Длина", text="Длина")
        self.history_tree.heading("Сложность", text="Сложность")
        
        self.history_tree.column("Дата", width=140)
        self.history_tree.column("Пароль", width=180)
        self.history_tree.column("Длина", width=60)
        self.history_tree.column("Сложность", width=80)
        
        scrollbar = ttk.Scrollbar(history_frame, orient=tk.VERTICAL, command=self.history_tree.yview)
        self.history_tree.configure(yscrollcommand=scrollbar.set)
        
        self.history_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
    
    def update_length_label(self, value=None):
        """Обновляет отображение длины"""
        length = int(self.length_scale.get())
        self.length_var.set(length)
        self.length_label.config(text=str(length))
    
    def generate_password(self):
        """Генерирует пароль"""
        length = self.length_var.get()
        use_digits = self.use_digits.get()
        use_letters = self.use_letters.get()
        use_symbols = self.use_symbols.get()
        
        password, error = self.generator.generate(length, use_digits, use_letters, use_symbols)
        
        if error:
            messagebox.showerror("Ошибка", error)
            self.password_text.delete(1.0, tk.END)
        else:
            self.password_text.delete(1.0, tk.END)
            self.password_text.insert(1.0, password)
            self.update_history_display()
    
    def copy_to_clipboard(self):
        """Копирует пароль в буфер обмена"""
        password = self.password_text.get(1.0, tk.END).strip()
        if password:
            self.root.clipboard_clear()
            self.root.clipboard_append(password)
            messagebox.showinfo("Успех", "Пароль скопирован в буфер обмена!")
        else:
            messagebox.showwarning("Внимание", "Нет пароля для копирования!")
    
    def update_history_display(self):
        """Обновляет историю"""
        for item in self.history_tree.get_children():
            self.history_tree.delete(item)
        
        for record in self.generator.get_history():
            self.history_tree.insert("", tk.END, values=(
                record["timestamp"],
                record["password"],
                record["length"],
                record["complexity"]
            ))
    
    def clear_history(self):
        """Очищает историю"""
        if messagebox.askyesno("Подтверждение", "Вы уверены, что хотите очистить всю историю?"):
            self.generator.clear_history()
            self.update_history_display()

if __name__ == "__main__":
    root = tk.Tk()
    app = PasswordGeneratorApp(root)
    root.mainloop()