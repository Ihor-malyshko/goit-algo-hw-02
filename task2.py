from collections import deque


def is_palindrome(s):
    cleaned_string = ''.join(s.lower().split())
    char_deque = deque(cleaned_string)
    
    while len(char_deque) > 1:
        if char_deque.popleft() != char_deque.pop():
            return False
    return True


tests = [
    "12321",
    "12345",
    "hello",
    "helloolleh",
    ]




for string in tests:
    result = is_palindrome(string)
    print(f"{string} -> {'Паліндром' if result else 'Не паліндром'}")