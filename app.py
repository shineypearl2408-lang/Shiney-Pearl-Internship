import streamlit as st

# PAGE SETTINGS
st.set_page_config(
    page_title="Personal Python Chatbot",
    page_icon="🐍",
    layout="centered"
)

# PYTHON KNOWLEDGE BASE
knowledge_base = {
    "python": {
        "answer": "Python is a high-level, interpreted programming language known for its simple syntax.",
        "example": "print('Hello, World!')"
    },
    "variable": {
        "answer": "A variable is a name used to store data in Python.",
        "example": "name = 'Shiney'\nage = 20\nprint(name)"
    },
    "data types": {
        "answer": "Python data types include int, float, string, boolean, list, tuple and dictionary.",
        "example": "age = 20\nprice = 99.5\nname = 'Python'\nprint(type(age))"
    },
    "list": {
        "answer": "A list is an ordered and changeable collection of elements.",
        "example": "numbers = [10, 20, 30]\nnumbers.append(40)\nprint(numbers)"
    },
    "tuple": {
        "answer": "A tuple is an ordered collection that cannot be changed after creation.",
        "example": "colors = ('red', 'blue', 'green')\nprint(colors)"
    },
    "dictionary": {
        "answer": "A dictionary stores data in key-value pairs.",
        "example": "student = {'name': 'Ravi', 'age': 20}\nprint(student['name'])"
    },
    "set": {
        "answer": "A set is an unordered collection of unique elements.",
        "example": "numbers = {1, 2, 2, 3}\nprint(numbers)"
    },
    "loop": {
        "answer": "A loop is used to execute a block of code repeatedly.",
        "example": "for i in range(5):\n    print(i)"
    },
    "for": {
        "answer": "A for loop is used to iterate over a sequence of elements.",
        "example": "for i in range(1, 6):\n    print(i)"
    },
    "while": {
        "answer": "A while loop repeats code as long as a condition is true.",
        "example": "count = 1\nwhile count <= 5:\n    print(count)\n    count += 1"
    },
    "function": {
        "answer": "A function is a reusable block of code that performs a specific task.",
        "example": "def greet():\n    print('Hello!')\n\ngreet()"
    },
    "lambda": {
        "answer": "A lambda function is a small anonymous function written in a single expression.",
        "example": "square = lambda x: x * x\nprint(square(5))"
    },
    "oops": {
        "answer": "Object-Oriented Programming is a programming approach based on classes and objects.",
        "example": "class Student:\n    name = 'Ravi'\n\ns = Student()\nprint(s.name)"
    },
    "class": {
        "answer": "A class is a blueprint used to create objects.",
        "example": "class Car:\n    color = 'Red'\n\ncar1 = Car()\nprint(car1.color)"
    },
    "inheritance": {
        "answer": "Inheritance allows one class to use the properties and methods of another class.",
        "example": "class Animal:\n    def sound(self):\n        print('Animal sound')\n\nclass Dog(Animal):\n    pass\n\nd = Dog()\nd.sound()"
    },
    "exception": {
        "answer": "Exception handling is used to manage errors using try and except blocks.",
        "example": "try:\n    print(10 / 0)\nexcept ZeroDivisionError:\n    print('Cannot divide by zero')"
    },
    "file": {
        "answer": "File handling allows us to create, read and write files using Python.",
        "example": "with open('notes.txt', 'w') as file:\n    file.write('Hello Python')"
    },
    "module": {
        "answer": "A module is a Python file containing reusable functions, classes and variables.",
        "example": "import math\nprint(math.sqrt(25))"
    },
    "string": {
        "answer": "A string is a sequence of characters enclosed in quotation marks.",
        "example": "message = 'Hello Python'\nprint(message)"
    },
    "casting": {
        "answer": "Type casting means converting one data type into another.",
        "example": "number = '100'\nnumber = int(number)\nprint(number)"
    }
}

# AVAILABLE TOPICS
topics = [
    "Python Basics",
    "Data Structures",
    "Loops",
    "Functions",
    "Object-Oriented Programming",
    "Other Python Concepts"
]

# FUNCTION TO FIND ANSWERS
def get_answer(question):

    question = question.lower().strip()
    words = question.split()

    for word in words:
        if word in knowledge_base:
            return knowledge_base[word]

    for key, value in knowledge_base.items():
        if key in question:
            return value

    return None

# PAGE TITLE
st.title("🐍 Personal Python Chatbot")

st.write(
    "Hello! Welcome to your Python Question-Answering Chatbot. "
    "I am here to help you learn Python."
)

# AVAILABLE TOPICS
st.subheader("📚 Available Python Topics")

for topic in topics:
    st.write("•", topic)

st.divider()

# INITIALIZE CHAT HISTORY
if "messages" not in st.session_state:
    st.session_state.messages = []

# DISPLAY PREVIOUS MESSAGES
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# CHAT INPUT
question = st.chat_input("Ask a Python question...")

if question:

    # DISPLAY USER QUESTION
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    # GENERATE ANSWER
    if question.lower().strip() in ["hi", "hello", "hey"]:

        answer = "Hello! What would you like to learn about Python?"

    elif question.lower().strip() == "help":

        answer = "You can ask me about Python, variables, data types, lists, tuples, dictionaries, loops, functions, classes, inheritance and more."

    else:

        result = get_answer(question)

        if result:
            answer = (
                result["answer"]
                + "\n\n**Python Example:**\n"
                + "```python\n"
                + result["example"]
                + "\n```"
            )
        else:
            answer = "Sorry, I don't know that answer yet. Please try another Python keyword."

    # SAVE CHATBOT RESPONSE
    st.session_state.messages.append({
        "role": "assistant",
        "content": answer
    })

    # REFRESH PAGE
    st.rerun()

# CLEAR CHAT BUTTON
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
