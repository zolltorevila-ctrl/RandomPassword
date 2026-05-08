import json
import random
import string
from datetime import datetime
from typing import List, Dict, Tuple

class PasswordGenerator:
    def __init__(self, history_file: str = "history.json"):
        self.history_file = history_file
        self.history: List[Dict] = []
        self.min_length = 4
        self.max_length = 50
        self.load_history()
    
    def generate(self, length: int, use_digits: bool, use_letters: bool, use_symbols: bool) -> Tuple[str, str]:
        """
        Генерирует случайный пароль
        Возвращает (пароль, сообщение об ошибке)
        """
        # Валидация длины
        if length < self.min_length:
            return "", f"Длина пароля должна быть не менее {self.min_length} символов!"
        if length > self.max_length:
            return "", f"Длина пароля должна быть не более {self.max_length} символов!"
        
        # Проверка, что выбран хотя бы один тип символов
        if not (use_digits or use_letters or use_symbols):
            return "", "Выберите хотя бы один тип символов!"
        
        # Формируем пул символов
        characters = ""
        if use_digits:
            characters += string.digits
        if use_letters:
            characters += string.ascii_letters
        if use_symbols:
            characters += "!@#$%^&*()_+-=[]{}|;:,.<>?"
        
        # Генерируем пароль
        password = ''.join(random.choice(characters) for _ in range(length))
        
        # Сохраняем в историю
        self._add_to_history(password, length, use_digits, use_letters, use_symbols)
        
        return password, None
    
    def _add_to_history(self, password: str, length: int, use_digits: bool, use_letters: bool, use_symbols: bool):
        """Добавляет пароль в историю"""
        # Определяем сложность
        complexity = "Слабый"
        if use_digits and use_letters and use_symbols:
            complexity = "Сильный"
        elif (use_digits and use_letters) or (use_letters and use_symbols) or (use_digits and use_symbols):
            complexity = "Средний"
        
        record = {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "password": password,
            "length": length,
            "use_digits": use_digits,
            "use_letters": use_letters,
            "use_symbols": use_symbols,
            "complexity": complexity
        }
        self.history.append(record)
        self.save_history()
    
    def save_history(self):
        """Сохраняет историю в JSON"""
        try:
            with open(self.history_file, 'w', encoding='utf-8') as f:
                json.dump(self.history, f, ensure_ascii=False, indent=2)
        except Exception as e:
            print(f"Ошибка сохранения: {e}")
    
    def load_history(self):
        """Загружает историю из JSON"""
        try:
            with open(self.history_file, 'r', encoding='utf-8') as f:
                self.history = json.load(f)
        except FileNotFoundError:
            self.history = []
            self.save_history()
        except json.JSONDecodeError:
            self.history = []
    
    def clear_history(self):
        """Очищает историю"""
        self.history = []
        self.save_history()
    
    def get_history(self) -> List[Dict]:
        """Возвращает историю"""
        return self.history.copy()
    
    def get_length_range(self) -> Tuple[int, int]:
        """Возвращает минимальную и максимальную длину"""
        return self.min_length, self.max_length