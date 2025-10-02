def reverse_string(s):
    if s == "":  # Base case: Empty string returns itself
        return s
    return reverse_string(s[1:]) + s[0]  # Recursive call with
    # the rest of the string + first character

print(reverse_string("hello"))  # Output: "olleh"
