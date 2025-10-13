def countvowels(string):
    num_vowels=0
    for char in string:
        if char in "aeiouyAEIOUY":
           num_vowels = num_vowels+1
    return num_vowels

def encrypt(text,s):
    result = ""

    # traverse text
    for i in range(len(text)):
        char = text[i]

        # Encrypt uppercase characters
        if (char.isupper()):
            result += chr((ord(char) + s-65) % 26 + 65)

        # Encrypt lowercase characters
        else:
            result += chr((ord(char) + s - 97) % 26 + 97)

    return result