import unittest
from hex_color import find_hex_colors, is_hex_color


class TestHexColor(unittest.TestCase):

    def test_valid_full_form(self):
        # корректные цвета в формате #RRGGBB
        self.assertTrue(is_hex_color('#FF0000'))
        self.assertTrue(is_hex_color('#abcdef'))
        self.assertTrue(is_hex_color('#123ABC'))

    def test_valid_short_form(self):
        # короткий формат #RGB
        self.assertTrue(is_hex_color('#fff'))
        self.assertTrue(is_hex_color('#0aF'))

    def test_invalid_length(self):
        # неверная длина
        self.assertFalse(is_hex_color('#FF00'))
        self.assertFalse(is_hex_color('#FF00000'))

    def test_invalid_chars(self):
        # недопустимые символы
        self.assertFalse(is_hex_color('#GGGGGG'))
        self.assertFalse(is_hex_color('#12 345'))

    def test_no_hash(self):
        # без решётки
        self.assertFalse(is_hex_color('FF0000'))

    def test_find_all(self):
        # поиск в тексте
        text = "Цвета: #fff, #123456, #GGGGGG, #ff00, #ABCDEF"
        result = find_hex_colors(text)
        self.assertEqual(result, ['#fff', '#123456', '#ABCDEF'])

    def test_no_colors(self):
        # текст без цветов
        self.assertEqual(find_hex_colors("просто текст"), [])

    def test_empty_string(self):
        # пустая строка
        self.assertFalse(is_hex_color(''))
        self.assertEqual(find_hex_colors(''), [])


if __name__ == '__main__':
    unittest.main()
