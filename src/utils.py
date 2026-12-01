"""Shared utility helpers for the game."""
from typing import Tuple


def get_size_of_character(img_srf, divider) -> Tuple[int, int]:
    """Return dimensions for a scaled character image.
    The divider controls how much the source image is reduced.
    """
    rect = img_srf.get_rect()
    width = rect.width // divider
    height = rect.height // divider
    return width, height
