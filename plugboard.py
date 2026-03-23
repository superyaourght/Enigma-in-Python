class Plugboard:

    def __init__ (self, pairs):

        self.left = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.right = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

        for pair in pairs:
            A = pair[0]
            B = pair[1]
            pos_A = self.left.find(A)
            pos_B = self.left.find(B)
            self.left = self.left[:pos_A] + B + self.left[pos_A+1:]
            self.left = self.left[:pos_B] + A + self.left[pos_B+1:]


    def forward(self, signal):
        letter = self.right[signal]
        signal = self.left.find(letter)
        return signal

    def backward(self, signal):
        letter = self.left[signal]
        signal = self.right.find(letter)
        return signal


"""
p = Plugboard(["AB","EH"])
print(p.forward(0))

This test makes it possible to see how the system works
in a bit more detail.

The character string is converted into a number -> A = 0

The wiring/plugboard simulates the cable that connects two letters
-> A = 0    B = 1   ->    we go from 0 to 1
-> E = 4    H = 7   ->    we go from 4 to 7

Be careful: computers start counting from 0,
which explains why A = 0.

-> the alphabet goes from 0 to 25 -> 26 letters
"""
