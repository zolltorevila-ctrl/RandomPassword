import unittest
import os
import json
from password_generator import PasswordGenerator

class TestPasswordGenerator(unittest.TestCase):
    
    def setUp(self):
        self.test_file = "test_history.json"
        self.generator = PasswordGenerator(self.test_file)
    
    def tearDown(self):
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
    
    # ===== ПОЗИТИВНЫЕ ТЕСТЫ =====
    def test_generate_valid_password(self):
        """Тест генерации корректного пароля"""
        password, error = self.generator.generate(12, True, True, True)
        self.assertIsNone(error)
        self.assertEqual(len(password), 12)
    
    def test_generate_with_digits_only(self):
        """Тест генерации только цифр"""
        password, error = self.generator.generate(10, True, False, False)
        self.assertIsNone(error)
        self.assertTrue(password.isdigit())
    
    def test_generate_with_letters_only(self):
        """Тест генерации только букв"""
        password, error = self.generator.generate(10, False, True, False)
        self.assertIsNone(error)
        self.assertTrue(password.isalpha())
    
    # ===== НЕГАТИВНЫЕ ТЕСТЫ =====
    def test_generate_too_short(self):
        """Тест слишком короткого пароля"""
        password, error = self.generator.generate(3, True, True, True)
        self.assertIsNotNone(error)
        self.assertIn("не менее", error)
    
    def test_generate_too_long(self):
        """Тест слишком длинного пароля"""
        password, error = self.generator.generate(100, True, True, True)
        self.assertIsNotNone(error)
        self.assertIn("не более", error)
    
    def test_generate_no_characters_selected(self):
        """Тест: ни один тип символов не выбран"""
        password, error = self.generator.generate(12, False, False, False)
        self.assertIsNotNone(error)
        self.assertIn("хотя бы один", error)
    
    # ===== ГРАНИЧНЫЕ ТЕСТЫ =====
    def test_minimum_length(self):
        """Тест минимальной длины"""
        password, error = self.generator.generate(4, True, True, True)
        self.assertIsNone(error)
        self.assertEqual(len(password), 4)
    
    def test_maximum_length(self):
        """Тест максимальной длины"""
        password, error = self.generator.generate(50, True, True, True)
        self.assertIsNone(error)
        self.assertEqual(len(password), 50)
    
    def test_history_save_load(self):
        """Тест сохранения и загрузки истории"""
        self.generator.generate(12, True, True, True)
        self.assertEqual(len(self.generator.history), 1)
        
        new_generator = PasswordGenerator(self.test_file)
        self.assertEqual(len(new_generator.history), 1)
    
    def test_clear_history(self):
        """Тест очистки истории"""
        self.generator.generate(12, True, True, True)
        self.generator.clear_history()
        self.assertEqual(len(self.generator.history), 0)

if __name__ == "__main__":
    unittest.main()