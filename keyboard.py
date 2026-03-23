from cgitb import grey
from operator import le

class Keyboard:

    def forward(self, letter): # first pass of the letters through the machine
        signal = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".find(letter)
        return signal

    def backward(self, signal): # second pass of the letters through the machine
        letter = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[signal]
        return letter
