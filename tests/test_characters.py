import unittest
from unittest.mock import Mock, patch

import pygame

from src import settings
from src.characters import Cesar, MagicFlask, Roman


class CharacterCollisionTest(unittest.TestCase):
    def setUp(self):
        pygame.display.init()
        self.addCleanup(pygame.display.quit)
        pygame.display.set_mode((800, 600))

    def make_character(self, character_class):
        image = pygame.Surface((64, 64), pygame.SRCALPHA)
        with patch.object(pygame.image, "load", return_value=image):
            with patch("src.characters.random.randint", return_value=200):
                return character_class()

    @patch.object(settings, "ASTERIX_HAS_SUPER_POWER", False)
    @patch.object(settings, "ASTERIX_LIVES", 100)
    def test_roman_collision_drains_lives_without_super_power(self):
        roman = self.make_character(Roman)
        hit_music, crush_music, fly_music = Mock(), Mock(), Mock()

        with patch.object(roman, "go"):
            roman.update(roman.rect.copy(), hit_music, crush_music, fly_music)

        self.assertAlmostEqual(
            settings.ASTERIX_LIVES, 100 - settings.ASTERIX_LIVES_ENDS_SPEED
        )
        crush_music.play.assert_called_once_with()
        hit_music.play.assert_not_called()
        fly_music.play.assert_not_called()

    @patch.object(settings, "ASTERIX_HAS_SUPER_POWER", False)
    @patch.object(settings, "ASTERIX_SUPER_POWER_TIME_OUT", 0)
    def test_flask_collision_grants_super_power_and_removes_flask(self):
        flask = self.make_character(MagicFlask)
        group = pygame.sprite.Group(flask)
        flask_music = Mock()

        flask.update(flask.rect.copy(), flask_music)

        self.assertTrue(settings.ASTERIX_HAS_SUPER_POWER)
        self.assertEqual(
            settings.ASTERIX_SUPER_POWER_TIME_OUT, flask.SUPER_POWER_TIME_OUT
        )
        flask_music.play.assert_called_once_with()
        self.assertNotIn(flask, group)

    @patch.object(settings, "GAMER_ALREADY_WIN", False)
    def test_cesar_collision_marks_game_won_and_removes_cesar(self):
        cesar = self.make_character(Cesar)
        group = pygame.sprite.Group(cesar)

        with patch.object(cesar, "go"):
            cesar.update(cesar.rect.copy())

        self.assertTrue(settings.GAMER_ALREADY_WIN)
        self.assertNotIn(cesar, group)
