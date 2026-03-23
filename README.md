# Enigma Machine Simulation in Python

## Overview

This project is a simple Python simulation of the **Enigma encryption machine**.

It reproduces the main components of the machine:
- a keyboard,
- a plugboard,
- three rotors,
- a reflector,
- and the full encryption path through the machine.

The program lets the user type a message and returns the encrypted result.

## Project structure

- `main.py`
  Main entry point of the program.
  It creates the machine, initializes the rotors and rings, asks for a message, and displays the encrypted text.

- `enigma.py`
  Defines the `Enigma` class and the overall encryption process.

- `keyboard.py`
  Simulates the keyboard input/output conversion between letters and numeric signals.

- `plugboard.py`
  Simulates the plugboard letter swaps before and after the rotor path.

- `rotors.py`
  Defines the rotor behavior:
  forward path, backward path, rotation, initial key position, and ring settings.

- `relfector.py`
  Defines the reflector behavior.

## How it works

For each input letter, the program:
1. rotates the rotors according to the Enigma stepping logic,
2. converts the letter into a signal,
3. passes the signal through the plugboard,
4. sends it through the three rotors,
5. reflects it with the reflector,
6. sends it back through the rotors in reverse order,
7. passes again through the plugboard,
8. converts the final signal back into a letter.

The encrypted message is built letter by letter.

## Current configuration

In `main.py`, the machine is currently configured with:
- Reflector `B`
- Rotors `IV`, `II`, `I`
- Plugboard pairs: `AB`, `CD`, `EF`
- Ring settings: `(5, 26, 2)`
- Initial key: `AAA`

These values can be modified directly in the source code.

## Requirements

- Python 3

No external library is required beyond the Python standard library.
