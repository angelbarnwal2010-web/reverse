class StringReverse:
    def __init__(self, text):
        self.text = text

    def reverse_string(self):
        return self.text[::-1]   # slicing method


# Taking input from user
user_input = input("Enter a string: ")

# Creating object
obj = StringReverse(user_input)

# Calling method
print("Reversed string:", obj.reverse_string())
