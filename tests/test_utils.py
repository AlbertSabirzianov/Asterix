import unittest
from unittest.mock import Mock

from src.utils import get_size_of_character


class CharacterSizeTest(unittest.TestCase):
    def test_divides_both_image_dimensions(self):
        image = Mock()
        image.get_rect.return_value = Mock(width=120, height=80)

        self.assertEqual(get_size_of_character(image, 4), (30, 20))


if __name__ == "__main__":
    unittest.main()
