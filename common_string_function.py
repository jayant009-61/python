# # All Common String Functions and Methods in Python

# # 1. String Creation and Conversion
# example = str(123)  # '123'

# # 2. String Inspection
# s = "Hello123"
# print(len(s))
# print('lo' in s)
# print(s.isalnum())
# print(s.isalpha())
# print(s.isdigit())
# print(s.islower())
# print(s.isupper())
# print(s.isspace())
# print("Hello World".istitle())
# print("var_1".isidentifier())
# print("printable?".isprintable())

# # 3. String Modification
# s = "  Hello World  "
# print(s.lower())
# print(s.upper())
# print(s.title())
# print(s.capitalize())
# print(s.swapcase())
# print(s.casefold())
# print(s.strip())
# print(s.lstrip())
# print(s.rstrip())
# print(s.replace("World", "Python"))
# table = str.maketrans("H", "J")
# print(s.translate(table))
# print("Hello\tWorld".expandtabs(5))

# # 4. String Searching
# s = "Hello World Hello"
# print(s.find("Hello"))
# print(s.rfind("Hello"))
# print(s.index("World"))
# print(s.rindex("Hello"))
# print(s.count("Hello"))
# print(s.startswith("Hello"))
# print(s.endswith("Hello"))

# # 5. String Splitting and Joining
# s = "apple,banana,cherry"
# print(s.split(","))
# print(s.rsplit(","))
# print("Line1\nLine2".splitlines())
# print("key=value=other".partition("="))
# print("key=value=other".rpartition("="))
# print("-".join(["2025", "06", "25"]))

# # 6. String Formatting
# name = "Alice"
# age = 30
# print("Name: {} Age: {}".format(name, age))
# print("Name: {n} Age: {a}".format(n=name, a=age))
# print(f"Name: {name} Age: {age}")
# print("42".zfill(10))
# print("center".center(10,"*"))
# print("left".ljust(10, "-"))
# print("right".rjust(10, "-"))

# # 7. Encoding and Decoding
# s = "hello"
# encoded = s.encode("utf-8")
# print(encoded)
# print(encoded.decode("utf-8"))

# # 8. Character Type Conversion
# print(ord('A'))  # 65
# print(chr(65))   # 'A'

# # 9. Unicode and Escaping
# print(ascii("café"))
# print(repr("line\nbreak"))