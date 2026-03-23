import sys
import time

from keyboard import Keyboard
from plugboard import Plugboard
from rotors import Rotor
from relfector import Reflector
from enigma import Enigma

# print with a delay (looks nicer)
def display(string, x):
    for l in string:
        sys.stdout.write(l)
        sys.stdout.flush()
        time.sleep(x)

# definition of shortcuts
I = Rotor("EKMFLGDQVZNTOWYHXUSPAIBRCJ", "Q")
II = Rotor("AJDKSIRUXBLHWTMCQGZNPYFVOE", "E")
III = Rotor("BDFHJLCPRTXVZNYEIWGAKMUSQO", "V")
IV = Rotor("ESOVPZJAYQUIRHXLNFTGKDCMWB", "J")
V = Rotor("VZBRGITYUPSDNHLXAWMJQOFECK", "Z")
A = Reflector("EJMZALYXVBWFCRQUONTSPIKHGD")
B = Reflector("YRUHQSLDPXNGOKMIEBFZCWVJAT")
C = Reflector("FVPJIAOYEDRZXWGCTKUQSBNMHL")
KB = Keyboard()
PB = Plugboard(["AB", "CD", "EF"])

# definition of the Enigma machine
ENIGMA = Enigma(B,IV,II,I,PB,KB)

# initialize the rings
ENIGMA.set_rings((5,26,2))

# key definition
ENIGMA.set_key("AAA")

# message to encrypt
display("\nmessage à encrypter : ", 0.1)
message = input()
message = message.upper()
cryptext = ""
for letter in message:
    cryptext = cryptext + ENIGMA.encrypt(letter)

# print the results
display(f'\nencryption : {cryptext}', 0.1)

"""
Rotor and reflector configurations of the Wehrmacht Enigma
that was used for the longest period during World War II.
https://en.wikipedia.org/wiki/Enigma_rotor_details

I stop at rotor V -> they only have one notch ->
the essential parts of the machine are implemented here.
"""
