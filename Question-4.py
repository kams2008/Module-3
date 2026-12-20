# Strings: Palindrome Check (Without Built-in Functions)

text = "google"
reversed_text = text[::-1]

print("Original string:", text)
print("Reversed string:", reversed_text)

if text == reversed_text:
    print(f'"{text}" is a palindrome.')
else:
    print(f'"{text}" is not a palindrome.')
