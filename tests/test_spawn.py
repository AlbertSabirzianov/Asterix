import unittest
from unittest.mock import Mock, patch

import pygame

from src import settings
from src.game_components import CesarController


class SpawnTest(unittest.TestCase):
    def setUp(self):
        pygame.display.init()
        self.addCleanup(pygame.display.quit)
        pygame.display.set_mode((800, 600))
        self.game = CesarController.__new__(CesarController)
        self.game.asterix_rect = pygame.Rect(300, 200, 100, 100)
        self.game.romans = pygame.sprite.Group()
        self.game.cesar = pygame.sprite.Group()
        self.game.flasks = pygame.sprite.Group()
        self.game.flask_music = Mock()

    @patch.object(settings, 'START_SCORE', settings.ROMANS_ARMY_SIZE)
    @patch.object(settings, 'GAMER_ALREADY_WIN', False)
    def test_cesar_retries_after_overlapping_spawn(self):
        with patch('src.characters.random.randint', side_effect=[350, 250, 600, 400]):
            self.game.cesar_go()
            self.assertFalse(settings.GAMER_ALREADY_WIN)
            self.assertFalse(self.game.cesar)
            self.game.cesar_go()
        self.assertEqual(len(self.game.cesar), 1)

    def test_roman_retries_after_overlapping_spawn(self):
        with patch('src.characters.random.randint', side_effect=[350, 250, 600, 400]):
            self.game.add_roman_to_romans()
            self.assertFalse(self.game.romans)
            self.game.add_roman_to_romans()

        self.assertEqual(len(self.game.romans), 1)

    @patch.object(settings, 'ASTERIX_HAS_SUPER_POWER', False)
    @patch.object(settings, 'ASTERIX_SUPER_POWER_TIME_OUT', 0)
    def test_flask_retries_after_overlapping_spawn(self):
        with patch('src.characters.random.randint', side_effect=[350, 250, 600, 400]):
            self.game.flask_go()
            self.assertFalse(settings.ASTERIX_HAS_SUPER_POWER)
            self.game.flask_music.play.assert_not_called()
            self.game.flask_go()
        self.assertEqual(len(self.game.flasks), 1)
