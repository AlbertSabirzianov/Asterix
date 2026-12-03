# Asterix

[Русская версия](README.md)

A game about Asterix, the cleverest and bravest warrior of a small, unconquered Gaulish village!
The goal of the game is to defeat the Roman army and Julius Caesar himself. Be careful:
Asterix is invulnerable only while under the effect of the magic potion, so don't forget
to drink it before running into the Romans. To do that, you need to run up to
the flask with the potion. Have fun!

![Game screenshot](images/screenshot.png)

# Technologies
The game is written with the popular pygame library.
One goal of the project is to show that a small, complete game can be built using only Pygame.
The project does not use additional game engines or frameworks.
# Installation

The project requires Python 3.8 through 3.12 (see [`pyproject.toml`](pyproject.toml)). If you use the `venv` steps below, run `python3 --version` first to check which Python will create the environment.

Clone the repository and enter the project directory:

```sh
git clone https://github.com/AlbertSabirzianov/Asterix.git
cd Asterix
```

With Python and pip on macOS or Linux:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Or, with uv installed:

```sh
uv run python main.py
```

For a quick start, run `sh start.sh` from the project directory. The script installs the dependencies and launches the game.

If your default `python3` is outside the supported range, use an installed supported interpreter when creating a new environment, for example `PYTHON=python3.12 sh start.sh`. The script reuses an existing `.venv`, so `PYTHON` does not replace its interpreter.

## Controls

- **Arrow keys**: move Asterix.
- **Enter**: start a new game from the victory or defeat screen.
- **Esc**: quit the game.

# Settings
You can customize every aspect of the game. To do so,
open the `src/settings.py` file and find the setting
you need.
### Image and music settings
These image paths come from `src/settings.py`. In `PATH_TO_ROMANS_DIVIDERS_DICT`, each key is a Roman sprite path and each value is its size divisor.
```python
PATH_TO_LANDSCAPE = 'images/Land_scape.png'
PATH_TO_ASTERIX = 'images/Asterix_new.png'
PATH_TO_ROMANS_DIVIDERS_DICT = {
    'images/romans/roman_shield_guard.png': 2.2,
    'images/romans/roman_horn_blower.png': 1.2,
    'images/romans/roman_spear_soldier.png': 1.2,
    'images/romans/roman_armored_soldier.png': 2.4
}
PATH_TO_FLASK = 'images/Magic_flask.png'
PATH_TO_ASTERIX_AND_IDEA_FIX = 'images/Asterix_ideafix.png'
PATH_TO_CESAR = 'images/Asterix_cesar.png'
PATH_TO_SUPER_POWER = 'images/superpower_new.png'
PATH_TO_HELMET = 'images/Asterix_casca.png'
```
Or to a sound file, like here
```python
PATH_TO_GAME_MUSIC = 'music/game_music.mp3'
PATH_TO_HIT_MUSIC = 'music/hit.wav'
PATH_TO_FLASK_MUSIC = 'music/flask.wav'
PATH_TO_CRASH_MUSIC = 'music/mech-zvonkiy-yarkiy.wav'
PATH_TO_WINNING_MUSIC = 'music/fanfar.wav'
PATH_TO_ROMANS_FLY_MUSIC = 'music/romans_fly.mp3'
```
To replace the image of any character or background, or any
sound or music, simply specify the path to the new
file here.
### Asterix settings
Asterix's starting position
```python
ASTERIX_POSITION = (300, 300)
```
Asterix's starting health. The game is lost when it reaches zero or below.
```python
ASTERIX_LIVES = 100
```
Asterix's size (the larger the number, the smaller Asterix is, and vice versa)
```python
ASTERIX_SIZE_DIVIDER = 5
```
Asterix's normal speed
```python
ASTERIX_SPEED = 10
```
Speed under the effect of the magic potion
```python
ASTERIX_MAGIC_SPEED = 20
```
Duration of the magic potion's effect, counted in game frames by default. At 60 FPS, 200 frames is about 3.3 seconds.
```python
ASTERIX_SUPER_POWER_TIME_OUT = 200
```
### Romans settings
Speed of the Romans
```python
ROMANS_SPEED = 5
```
Speed at which Romans fly after being hit by Asterix
```python
ROMANS_FLY_SPEED = 50
```
Delay between new Romans appearing (how often a new Roman spawns)
```python
ROMANS_TIME_OUT = 50
```
Maximum number of Romans on the screen
```python
ROMANS_MAX_AMOUNT = 8
```
Score threshold for the Roman phase. Reaching it stops new Romans from spawning and allows Caesar to appear.
```python
ROMANS_ARMY_SIZE = 60
```
To resize a Roman sprite, change the divisor for its image path in `PATH_TO_ROMANS_DIVIDERS_DICT` in [`src/settings.py`](src/settings.py). A larger divisor makes the sprite smaller.
Smoothness of a Roman's movement
```python
ROMANS_SMOOTHNESS = 20
```
### Font settings
Font
```python
FONT = 'script'
```
Font size
```python
FONT_SIZE = 80
MINI_FONT_SIZE = 40
```
### End-of-game text
Text shown when you win
```python
WINING_GAME_TEXT = 'YOU_WIN'
```
Text shown when you lose
```python
LOSE_GAME_TEXT = 'GAME_OVER'
```
