# Strings: Remove Nth Index Character from a String

def remove(s):
    n = int(input("Enter the index to remove: "))
    a = ""
    for i in range(len(s)):
        if i != n:
            a += s[i]
    return a


text = input("Enter a string: ")
result = remove(text)
print("String after removing nth index character:", result)
