# ================================
# 1. Different ways creating a string
# ================================

# Using single quotes
str1 = 'Hello'

# Using double quotes
str2 = "World"

# Using triple quotes (multi-line string)
str3 = """This is
a multi-line
string"""

print("1. String Creation:")
print(str1, str2)
print(str3)


# ================================
# 2. Concatenating two strings using + operator
# ================================

concat_str = str1 + " " + str2
print("\n2. Concatenation:")
print(concat_str)


# ================================
# 3. Finding the length of the string
# ================================

length = len(concat_str)
print("\n3. Length of string:")
print(length)


# ================================
# 4. Extract a string using Substring (Slicing in Python)
# ================================

# Extract from index 0 to 5 (not including 5)
substring = concat_str[0:5]
print("\n4. Substring:")
print(substring)


# ================================
# 5. Searching in strings using index()
# ================================

# Find position of 'World'
index_val = concat_str.index("World")
print("\n5. Index of 'World':")
print(index_val)


# ================================
# 6. Matching a String Against a Regular Expression
# ================================

import re

pattern = r"Hello World"
match_result = re.fullmatch(pattern, concat_str)

print("\n6. Regex Match:")
if match_result:
    print("Matched")
else:
    print("Not Matched")


# ================================
# 7. Comparing strings
# ================================

strA = "apple"
strB = "banana"

print("\n7. String Comparison:")
print(strA == strB)   # Equal or not
print(strA > strB)    # Lexicographical comparison


# ================================
# 8. startsWith(), endsWith() and compareTo()
# ================================

print("\n8. startswith() and endswith():")
print(concat_str.startswith("Hello"))   # True if starts with Hello
print(concat_str.endswith("World"))     # True if ends with World

# Python doesn't have compareTo(), but we can simulate it
def compare_to(a, b):
    if a == b:
        return 0
    elif a > b:
        return 1
    else:
        return -1

print("CompareTo result:", compare_to(strA, strB))


# ================================
# 9. Trimming strings with strip()
# ================================

str_with_spaces = "   Hello Python   "
trimmed = str_with_spaces.strip()

print("\n9. Trim (strip):")
print(trimmed)


# ================================
# 10. Replacing characters in strings with replace()
# ================================

replaced = concat_str.replace("World", "Python")
print("\n10. Replace:")
print(replaced)


# ================================
# 11. Splitting strings with split()
# ================================

split_str = concat_str.split(" ")
print("\n11. Split:")
print(split_str)


# ================================
# 12. Converting integer objects to Strings
# ================================

num = 100
num_str = str(num)

print("\n12. Integer to String:")
print(num_str, type(num_str))


# ================================
# 13. Converting to uppercase and lowercase
# ================================

print("\n13. Case Conversion:")
print(concat_str.upper())   # Uppercase
print(concat_str.lower())   # Lowercase