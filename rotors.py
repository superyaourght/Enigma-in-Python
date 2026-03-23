class Rotor:

    def __init__(self, wiring, notch):
        self.left = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
        self.right = wiring
        self.notch = notch

    # first pass -> kb -> pb -> rotors -> reflector
    def forward(self, signal):
        letter = self.right[signal]
        signal = self.left.find(letter)
        return signal

    # second pass -> reflector -> rotors -> pb -> kb
    def backward(self, signal):
        letter = self.left[signal]
        signal = self.right.find(letter)
        return signal

    # simulates rotor rotation
    def rotate(self, n=1, forward=True):
        for i in range(n):
            if forward:
                self.left = self.left[1:] + self.left[0]
                self.right = self.right[1:] + self.right[0]
            else:
                self.left = self.left[25] + self.left[:25]
                self.right = self.right[25] + self.right[:25]

    # allows the rotors to be initialized to a specific letter
    def rotate_to_letter(self, letter):
        n = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".find(letter)
        self.rotate(n)

    # allows the use of ring settings
    def set_rings(self, n):

        # rotate the rotor backwards
        self.rotate(n-1, forward=False)

        # adjust with the notch
        n_notch = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".find(self.notch)
        self.notch = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"[(n_notch - n) % 26]

"""
The rotors could be initialized to a very specific position,
which increased the difficulty of decrypting messages,
since keys could be generated very easily.

Each time an input passed through a rotor, the rotor rotated,
which changed the encryption for every input.
In addition, if a rotor reached the notch, which could also be modified,
the following rotors would rotate as well.

However, the system had weaknesses because a letter could be encrypted
as any other letter except itself.
This made decryption significantly easier.

Not to mention that the handling of the key's secrecy was compromised
in Wehrmacht weather communications, which repeated
the same sequence of words in the hash.

The Enigma decryption algorithm, "the Bomb", relied on the technical
and social weaknesses surrounding the machine.
The Bomb can be simplified as a brute-force process based on a binary tree
that could break Enigma efficiently.
"""
