Cyber Tamagochi

A tiny terminal-based virtual pet game written in Python. Feed it, play with it, and keep an eye on hunger and happiness. Saves progress to a JSON file so you can continue later.

Script source: module2py.py. See the uploaded file for the full implementation. 

module2py

Features

Simple, interactive terminal gameplay (Feed / Play / Save & Exit).

Pet stats: name, age, hunger, happiness.

Automatic aging (time-based) and hunger increase on birthday.

Persistent save to pet.json.

Creators

This project file contains credits to the authors and team: OrdoGlobalis &InCo, with leadership credited to Roman Kim and a special mention of Google Gemini.

Requirements

Python 3.7+ (uses only standard library modules: os, json, time)
No external packages required.

Installation

Clone or copy the repository (or just place module2py.py in a folder):

git clone https://github.com/yourname/cyber-tamagochi.git
cd cyber-tamagochi


Or if you already have the file, just run it:

python module2py.py


(See the source file referenced above for the exact filename and behaviour.) 

module2py

Usage

When you run the script it will:

Load pet.json if it exists (resume your saved pet).

Otherwise prompt you to create a new pet name and start a new session.

Show current stats and offer options:

1 — Feed (reduces hunger)

2 — Play (increases happiness, increases hunger)

3 — Save & Exit (writes save file and quits)

The game automatically checks for birthdays using elapsed real time and increments the pet's age (and increases hunger when the pet grows a day older).

Save file

The script saves a JSON file named pet.json. Current fields written by the script are:

{
  "name": "...",
  "Age": <number>,
  "hunger": <number>,
  "happiness": <number>
}


Note: the saved file uses a capitalized "Age" key (as implemented in the source). 

module2py

Code overview (important parts)

Pet class — holds name, hunger, happiness, age, lastday.

growup() — checks time.time() vs lastday and increments age when threshold reached.

feed() / play() — change hunger/happiness values with clamping.

is_dead() — pet dies if hunger >= 100 (file removed on death).

Main loop — shows menu, handles choices, and saves state to pet.json.

For exact implementation details, refer to the included module2py.py file. 

module2py

Improvements / To do (suggestions)

Make the time-to-age threshold configurable (currently hard-coded to 100 seconds).

Improve save format consistency ("age" vs "Age").

Add command-line flags (start with a seed pet, set difficulty, change thresholds).

Add nicer UI (curses-based or tiny web UI).

Add tests for Pet behavior (aging, feed/play effects, death conditions).

Contributing

Fork the repo

Create a branch: git checkout -b feature/your-feature

Commit your changes: git commit -m "Add <feature>"

Push: git push origin feature/your-feature

Open a pull request

If you'd like, open an issue to discuss larger changes before implementing.
