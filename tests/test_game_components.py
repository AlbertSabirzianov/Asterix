import unittest
from collections import defaultdict
from unittest.mock import Mock, patch

import pygame

from src import characters, settings
from src.game_components import (
    CesarController,
    EventHandler,
    FlaskController,
    GameInitializer,
    GameOverMenu,
    GameRenderer,
    RomansController,
)


class GameInitializerTest(unittest.TestCase):
    def test_initializes_playfield(self):
        pygame.display.init()
        self.addCleanup(pygame.display.quit)
        pygame.font.init()
        self.addCleanup(pygame.font.quit)
        screen = pygame.display.set_mode((800, 600))

        # Use the real surfaces and assets without audio or a fullscreen window.
        with patch.object(pygame, 'init'), patch.object(pygame, 'mixer'), \
                patch.object(pygame.display, 'set_mode', return_value=screen):
            game = GameInitializer()

        self.assertEqual(game.landscape.get_size(), (800, 600))
        self.assertEqual(game.asterix_rect.center, settings.ASTERIX_POSITION)


class EventHandlerTest(unittest.TestCase):
    @patch.object(settings, 'ASTERIX_HAS_SUPER_POWER', False)
    @patch.object(settings, 'ASTERIX_SPEED', 10)
    def test_arrow_keys_keep_asterix_inside_playfield(self):
        game = EventHandler.__new__(EventHandler)
        game.screen = pygame.Surface((100, 80))
        game.asterix_rect = pygame.Rect(78, 58, 20, 20)

        keys = defaultdict(bool, {pygame.K_RIGHT: True, pygame.K_DOWN: True})
        game.asterix_go(keys)

        self.assertEqual(game.asterix_rect.bottomright, (100, 80))
        self.assertTrue(game.asterix_is_right)


class RomansControllerTest(unittest.TestCase):
    @patch.object(settings, 'START_SCORE', 0)
    def test_spawns_roman_when_timeout_expires_and_restarts_timer(self):
        game = RomansController.__new__(RomansController)
        game.asterix_rect = pygame.Rect(0, 0, 20, 20)
        game.romans = pygame.sprite.Group()
        game.time_out = 2 * settings.ROMANS_TIME_OUT_ENDS_SPEED
        game.hit_music = Mock()
        game.crash_music = Mock()
        game.romans_fly_music = Mock()
        roman = pygame.sprite.Sprite()
        roman.rect = pygame.Rect(40, 40, 10, 10)

        with patch.object(characters, 'Roman', return_value=roman):
            game.romans_go()
            self.assertFalse(game.romans)
            game.romans_go()

        self.assertEqual(game.romans.sprites(), [roman])
        self.assertEqual(game.time_out, settings.ROMANS_TIME_OUT)


class FlaskControllerTest(unittest.TestCase):
    @patch.object(settings, 'ASTERIX_HAS_SUPER_POWER', True)
    @patch.object(
        settings, 'ASTERIX_SUPER_POWER_TIME_OUT',
        settings.ASTERIX_SUPER_POWER_ENDS_SPEED,
    )
    def test_expiring_super_power_allows_a_new_flask(self):
        game = FlaskController.__new__(FlaskController)
        game.asterix_rect = pygame.Rect(0, 0, 20, 20)
        game.flasks = pygame.sprite.Group()
        game.flask_music = Mock()
        flask = pygame.sprite.Sprite()
        flask.rect = pygame.Rect(40, 40, 10, 10)

        with patch.object(characters, 'MagicFlask', return_value=flask):
            game.flask_go()

        self.assertFalse(settings.ASTERIX_HAS_SUPER_POWER)
        self.assertEqual(game.flasks.sprites(), [flask])


class GameOverMenuTest(unittest.TestCase):
    @patch.object(settings, 'START_SCORE', settings.ROMANS_ARMY_SIZE)
    @patch.object(settings, 'ASTERIX_LIVES', 0)
    @patch.object(settings, 'ASTERIX_HAS_SUPER_POWER', True)
    @patch.object(settings, 'ASTERIX_SUPER_POWER_TIME_OUT', 0)
    @patch.object(settings, 'GAMER_ALREADY_WIN', True)
    def test_reset_restores_starting_state_and_clears_romans(self):
        game = GameOverMenu.__new__(GameOverMenu)
        game.romans = pygame.sprite.Group(pygame.sprite.Sprite())

        game.game_reset()

        self.assertEqual(settings.START_SCORE, game.START_SCORE)
        self.assertEqual(settings.ASTERIX_LIVES, game.ASTERIX_LIVES)
        self.assertEqual(
            settings.ASTERIX_HAS_SUPER_POWER, game.ASTERIX_HAS_SUPER_POWER
        )
        self.assertEqual(
            settings.ASTERIX_SUPER_POWER_TIME_OUT, game.ASTERIX_SUPER_POWER_TIME_OUT
        )
        self.assertFalse(settings.GAMER_ALREADY_WIN)
        self.assertFalse(game.romans)


class CesarControllerTest(unittest.TestCase):
    @patch.object(settings, 'START_SCORE', settings.ROMANS_ARMY_SIZE - 1)
    def test_cesar_enters_only_after_the_roman_army_is_defeated(self):
        game = CesarController.__new__(CesarController)
        game.asterix_rect = pygame.Rect(0, 0, 20, 20)
        game.cesar = pygame.sprite.Group()
        cesar = pygame.sprite.Sprite()
        cesar.rect = pygame.Rect(40, 40, 10, 10)

        with patch.object(characters, 'Cesar', return_value=cesar):
            game.cesar_go()
            self.assertFalse(game.cesar)
            settings.START_SCORE = settings.ROMANS_ARMY_SIZE
            game.cesar_go()

        self.assertEqual(game.cesar.sprites(), [cesar])


class GameRendererTest(unittest.TestCase):
    def test_draws_asterix_flipped_when_facing_left(self):
        game = GameRenderer.__new__(GameRenderer)
        game.screen = pygame.Surface((4, 3))
        game.asterix_surf = pygame.Surface((2, 1))
        game.asterix_surf.set_at((0, 0), (255, 0, 0))
        game.asterix_surf.set_at((1, 0), (0, 0, 255))
        game.asterix_rect = game.asterix_surf.get_rect(topleft=(1, 1))
        game.asterix_is_right = False

        held_keys = defaultdict(bool)
        with patch.object(pygame.key, 'get_pressed', return_value=held_keys):
            game.blit_asterix_to_screen()

        self.assertEqual(game.screen.get_at((1, 1)), (0, 0, 255, 255))
        self.assertEqual(game.screen.get_at((2, 1)), (255, 0, 0, 255))
