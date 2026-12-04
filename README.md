# Asterix

[English README](README.en.md)

Игра про Астерикса, самого хитрого и отважного война одной непокорной гальской деревушки!
Цель игры - победить армию римлян и самого Юлия Цезаря. Будте осторожны -
Астерикс неуязвим только под действием волшебного напитка, так что не забывайте 
выпить его перед столкновением с римлянами, для этого вам нужно подбежать к
фляге с напитком. Весёлой Игры!

# Скриншот
![Скриншот игры](images/screenshot.png)

# Технологии
Игра написана на популярано библиотеке pygame
Одна из целей проекта — показать, что небольшую законченную игру можно создать только с библиотекой Pygame.
Проект не использует дополнительные игровые движки или фреймворки.
# Установка

Для проекта нужен Python версий от 3.8 до 3.12 включительно (см. [`pyproject.toml`](pyproject.toml)). Перед созданием виртуального окружения с помощью `venv` проверьте версию командой `python3 --version`.

Клонируйте репозиторий и перейдите в каталог проекта:

```sh
git clone https://github.com/AlbertSabirzianov/Asterix.git
cd Asterix
```

С помощью Python и pip на macOS или Linux:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
python main.py
```

Или, если у вас установлен uv:

```sh
uv run python main.py
```

Быстрый запуск: в каталоге проекта выполните `sh start.sh`. Скрипт установит зависимости и запустит игру.

## Управление

- **← / → / ↑ / ↓**: перемещение Астерикса.
- **Enter**: начать новую игру на экране победы или поражения.
- **Esc**: выйти из игры.

# Настройки
Все аспекты игры вы можете настроить под себя, для этого
вам необходимо открыть файл src/settings.py и найти ту настройку,
которая вам нужна
### Настройка Изображений и музыки
Примеры путей к изображениям из `src/settings.py`. В `PATH_TO_ROMANS_DIVIDERS_DICT` ключ задаёт путь к спрайту римлянина, а значение — делитель его размера.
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
Или до звуковых файлов, как здесь
```python
PATH_TO_GAME_MUSIC = 'music/game_music.mp3'
PATH_TO_HIT_MUSIC = 'music/hit.wav'
PATH_TO_FLASK_MUSIC = 'music/flask.wav'
PATH_TO_CRASH_MUSIC = 'music/mech-zvonkiy-yarkiy.wav'
PATH_TO_WINNING_MUSIC = 'music/fanfar.wav'
PATH_TO_ROMANS_FLY_MUSIC = 'music/romans_fly.mp3'
```
Чтобы заменить изображение любого персанажа, фона или
звукового сопровождения достаточно указать путь до нового
файла здесь.

Относительные пути к изображениям и звукам отсчитываются от текущего рабочего каталога. При запуске через `python main.py` используйте корневой каталог проекта.

### Настройки Астерикса
Настройка первоначальной позиции Астерикса
```python
ASTERIX_POSITION = (300, 300)
``` 
Начальный запас здоровья Астерикса. Когда здоровье падает до нуля, Астерикс проигрывает.
```python
ASTERIX_LIVES = 100
```
Размер Астерикса (чем больше число - тем меньше Астерикс и наоборот)
```python
ASTERIX_SIZE_DIVIDER = 5
```
Обычная скорость Астерикса
```python
ASTERIX_SPEED = 10
```
Скорость под действием волшебного зелья
```python
ASTERIX_MAGIC_SPEED = 20
```
Время действия волшебного зелья по умолчанию измеряется в кадрах. При 60 FPS 200 кадров — это примерно 3,3 секунды.
```python
ASTERIX_SUPER_POWER_TIME_OUT = 200 
```
### Настройки Римлян
Скорость римлян
```python
ROMANS_SPEED = 5
```
Скорость полёта от удара Астерикса
```python
ROMANS_FLY_SPEED = 50
```
Скорость появления нового римлянина
```python
ROMANS_TIME_OUT = 50
```
Максимальное количество римлян на экране
```python
ROMANS_MAX_AMOUNT = 8
```
Порог очков в бою с римлянами. Когда счёт достигает этого значения, новые римляне перестают появляться и может появиться Цезарь.
```python
ROMANS_ARMY_SIZE = 60
```
Размер каждого римлянина задаётся отдельно: измените делитель для его изображения в `PATH_TO_ROMANS_DIVIDERS_DICT` в `src/settings.py`. Чем больше делитель, тем меньше спрайт.
Плавность движения Римлянина
```python
ROMANS_SMOOTHNESS = 20
```
### Настройки шрифта
Шрифт
```python
FONT = 'script'
```
Размер шрифта
```python
FONT_SIZE = 80
MINI_FONT_SIZE = 40
```
### Текст конца игры
Текст в случае выйгрыша
```python
WINING_GAME_TEXT = 'YOU_WIN'
```
Текст в случае проигрыша
```python
LOSE_GAME_TEXT = 'GAME_OVER'
```


