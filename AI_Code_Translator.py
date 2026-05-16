# AI Code Translator
# Objective:

print("=====AI Code Translator=====")

print("\nLanguage Supported")
print("1. Python → Javascript")
print("2. Python → C++")
print("3. Javascript → Python")

choice = input("\nSelect Option(1-3):")
code = input("\nPaste Your Code:")

print("=====Translated Code=====")

if choice == "1":
    translated = code.replace("print(", "console.log(")

elif choice == "2":
    translated = code.replace("print(", "cout << ") \
                     .replace("True", "true") \
                     .replace("False", "false")

elif choice == "3":
    translated = code.replace("console.log(", "print(")

else:
    translated = "Invalid Choice"

print(translated)
