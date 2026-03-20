def greet():
    """
    Prints a basic greeting
    :return: None
    """
    print("Hello")
    print("How are you?")


def greet_name():
    """
    Prints a basic greeting & and a basic name
    :param name: the name of the person to greet
    :return: None
    """
    print(f"Hello {name},nice to meet you ")
    print("How are you?")

def average(a,b):
    """
    Calculate the average of a and b
    :param a: first number
    :param b: second number
    :return: None
    """
    print(f"THE AVERAGE OF {a} and {b} is {(a+b)/2}")

def average2(a,b):
    """
    Calculate the average of a and b
    :param a: first number
    :param b: second number
    :return: None
    """
    return (a+b)/2

def average_multiple(a,b,c=0):
    """
    Calculate the average of 2 and 2
    :param a:
    :param b:
    :param c:
    :return: the average of 2 or 3 numbers
    """
    if c==0:
        return average2(a,b)
    else:
        return (a+b+c)/2

# to see something, we need to "call the function
for i in range(10):
    greet()

greet_name=("Bob")
greet_name=("Jessica")
average(10, 20)
average(20,30)
n1 = average2(20,40)
n2 = average(40,50)
print(f"I calculated 2 avergaes: {n1}, {n2} ")
average_2 = average_multiple(10,20)
average_3 = average_multiple(10,2, 90)
