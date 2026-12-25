import sys
import time


lyrics = [
    "Unki tareef mein kahein kya",
    "Alfaaz hi nahi hain",
    "Jo kuch mera hai sab kuch, unka",
    "Unsay zayada kasam se humko",
    "Koi khaas hi nahi hai",
    "Khayaal hai bara, unka",
]

for line in lyrics:
    words = line.split()
    for word_index, word in enumerate(words):
        delay = 0.7 / len(word)
        for letter in word:
            sys.stdout.write(letter)
            sys.stdout.flush()
            time.sleep(delay)
        if word_index < len(words) - 1:
            sys.stdout.write(" ")
            sys.stdout.flush()
    print()