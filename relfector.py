class Reflector:

    def __init__(self, wiring):
        self.left = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.right = wiring

    def reflect(self, signal):
        letter = self.right[signal]
        signal = self.left.find(letter)
        return signal

"""
The reflector is a much simpler kind of rotor.

It can be seen as a mirror that reflects the input
while modifying its value.

The only difference is that the reflector does not rotate.
"""
