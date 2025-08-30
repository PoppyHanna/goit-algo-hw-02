from collections import deque
import string

def is_palindrome(text):
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    d = deque(cleaned)

    while len(d) > 1:
        if d.popleft() != d.pop():
            return False
    return True

examples = [
    "Аргентина манить негра",
    "Я несу гусеня",
    "Не паліндром",
    "А роза упала на лапу Азора"
]

for phrase in examples:
    result = is_palindrome(phrase)
    print(f"'{phrase}' → {'паліндром' if result else 'не паліндром'}")
