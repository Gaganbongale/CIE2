import sys

if len(sys.argv) == 2:
    script_name = sys.argv[0]
    name = sys.argv[1]
else:
    name = "defalut"

if name == name[::-1]:
    print(" is a Palindrome")
else:
    print("Not a palindrome")

    print("name:", name)