from langchain_text_splitters import Language, RecursiveCharacterTextSplitter

text = """
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print(f"Name: {self.name}")
        print(f"Age: {self.age}")


class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b


def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)


def greet(name):
    return f"Hello, {name}!"


student = Student("Keerthy", 21)
student.display()

calc = Calculator()
print(calc.add(10, 20))
print(factorial(5))
print(greet("World"))
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language=Language.PYTHON,
    chunk_size=300,
    chunk_overlap=0
)

chunks = splitter.split_text(text)

print("Number of chunks:", len(chunks))

print(chunks[0])