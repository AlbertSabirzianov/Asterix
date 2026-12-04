# Roadmap

Asterix is a pygame action game where Asterix fights the Roman army and Julius Caesar, staying invulnerable only while under the effect of the magic potion.
Going forward, the project aims to make installation easy on any platform and to provide documentation in English as well as Russian.

## How the code is organised

- [`main.py`](main.py) holds `Game` and its loop: each frame it handles Esc, shows the win or lose menu when the game ends, draws everything and waits for the next frame.
- [`game_components.py`](src/game_components.py) builds `Game` as one chain of components, each subclassing the one before it: `GameInitializer` (screen, images, sounds and sprite groups), `EventHandler` (keys and Asterix's movement), `RomansController` (sending in the Romans), `FlaskController` (the magic potion and how long its power lasts), `GameOverMenu` (the win or lose menu and resetting the game), `CesarController` (bringing in Caesar once the Roman army is beaten, and checking for a win or Asterix's death) and `GameRenderer` (drawing each part on screen).
- [`characters.py`](src/characters.py) holds the sprites, each reacting to Asterix in its `update()`: a `Roman` costs Asterix lives, or flies away and adds to the score while the potion works; the `MagicFlask` gives him the potion; touching `Cesar` wins the game, even without an active potion.
- [`settings.py`](src/settings.py) holds every value the game is tuned by (speeds, lives, sizes, image and sound paths). The ones marked `# <-` change during play and are put back for a new game.
- [`utils.py`](src/utils.py) provides `get_size_of_character()`, the shared helper that computes sprite dimensions by floor-dividing the source width and height by the scale divisor. See its [unit test](tests/test_utils.py).

To add a Roman sprite variant, put its image in [`images/romans/`](images/romans/) and add its path (relative to the repository root) and a positive size divisor to `PATH_TO_ROMANS_DIVIDERS_DICT` in [`src/settings.py`](src/settings.py). Each new Roman picks randomly from the entries in that mapping.

## Testing

Use Python's built-in `unittest` framework. Install the project's dependencies (including Pygame), then run `python3 -m unittest discover` from the repository root.
Keep test files in `tests/`, including [`tests/test_spawn.py`](tests/test_spawn.py).

## Contributing

Start with an [open issue](https://github.com/AlbertSabirzianov/Asterix/issues), or [open a new issue](https://github.com/AlbertSabirzianov/Asterix/issues/new) if your proposed change isn't listed.
Open a pull request and link it to the issue it addresses. Thanks for contributing!
