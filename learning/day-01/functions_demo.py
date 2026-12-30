def simple_interest(amount, rate, years=1):
    """Return the simple interest on a loan. Rate is a yearly percentage."""
    return amount * rate * years / 100

print(simple_interest(50000, 10))                        # 5000.0
print(simple_interest(50000, 10, 3))                     # 15000.0
print(simple_interest(amount=50000, years=3, rate=10))   # 15000.0

# def creates it, brackets () run it.
# Parameter = placeholder (amount). Argument = actual value (50000).
# years=1 is a default. Parameters with defaults go last.
# When you pass values by name, their order doesn't matter.

# Return and Print: print only shows a value. return gives it back so you can use it later, and it ends the function. With no return, you get None.
# print is for people, return is for code.

def total(*args):
    return sum(args)

def show(**kwargs):
    print(kwargs)

total(10, 20, 30)           # 60
show(city="Pune", age=25)   # {'city': 'Pune', 'age': 25}

# One star = tuple, two stars = dictionary.

def demo(*args, **kwargs):
    print(args)
    print(kwargs)

demo(10, 20, city="Pune")
# (10, 20)             values without a name go into a tuple
# {'city': 'Pune'}     values with a name go into a dictionary

# Mixing with normal parameters:
def train(model_name, *scores, **settings):
    print(model_name, scores, settings)

train("tree", 0.81, 0.84, max_depth=5)
# tree (0.81, 0.84) {'max_depth': 5}

def demo(*args, **kwargs):
    print(args)
    print(kwargs)

demo(10, 20, city="Pune")
demo([1, 2], x=3)
demo(*[1, 2], x=3)
# (10, 20)             values without a name go into a tuple
# {'city': 'Pune'}     values with a name go into a dictionary

def add_item(item, items=[]):
    items.append(item)
    return items

print(add_item("A"))   # ['A']
print(add_item("B"))   # ['A', 'B']

def add_item(item, items=None):
    if items is None:      # no list was given
        items = []         # so make a new one, in this call
    items.append(item)
    return items

print(add_item("A"))   # ['A']
print(add_item("B"))   # ['B']

a = [5, 2]
b = a.append(9)
print(a, b)


# lambda : is a one-line function without a name.
# (When we want to use a function only once, we can use lambda instead of defining a function with def.)
# Read it as lambda input: output. There's no def, no name and no return, because the result is returned automatically.
def double(x):
    return x * 2

double = lambda x: x * 2     # same job

print(double(5))             # 10

# Where it's really used: as a small rule given to another function
people = [("Asha", 700), ("Ravi", 650)]

print(sorted(people, key=lambda p: p[1])) # [('Ravi', 650), ('Asha', 700)]

# key tells sorted what to compare. For each person p, the lambda gives p[1], the score. So it compares 700 and 650, and Ravi comes first.

# Decorator skeleton:
def NAME(func):
    def wrapper(*args, **kwargs):
        # BEFORE: your code here
        result = func(*args, **kwargs)
        # AFTER: your code here
        return result
    return wrapper
# To use it:
@NAME
def any_function():
    ...

#eg: 
def border(func):
    def wrapper(*args, **kwargs):
        print("----------")
        result = func(*args, **kwargs)
        print("----------")
        return result
    return wrapper

@border
def add(a, b):
    print("Adding")
    return a + b

print(add(2, 3))
# one more eg:
def add_item(item, items=[]):
    print("before:", items)
    items.append(item)
    print("after: ", items)
    return items

add_item("X", ["P"])
add_item("Y")
add_item("Z")

# *args collects extra positional arguments into a tuple. **kwargs collects extra keyword arguments into a dictionary.