def is_uppercase(inp):
    if not any(ch.isalpha() for ch in inp):
            return True
    return inp.isupper()