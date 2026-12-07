# Python Notebook

**Personal revision notes: Python, NumPy, Pandas (more to come)**

Built from my course notes, assignments and code in this repo. Everything is organised so it can be revised quickly: concept first, then the exact syntax, then the gotchas.

> How to read this: each topic has a short idea, a code snippet, and a **Gotchas** list for the mistakes that are easy to make.

---

# Part 1: Python Fundamentals

## 1. Basics

### 1.1 Comments, modules and pip

```python
# single-line comment
"""
a triple-quoted string on its own line is often used
as a multi-line comment / docstring
"""

import math                 # use as math.sqrt(16)
from math import sqrt, pi   # use directly as sqrt(16)
import numpy as np          # alias
```

- A **module** is a Python file (or library) whose code you can reuse.
- **pip** installs external modules: `pip install numpy` (use `pip3` on Mac if needed).
- `dir(module)` lists everything a module offers; `help(thing)` shows its documentation.

### 1.2 Variables and data types

A variable is a name that points to a value. Python is **dynamically typed**: the type belongs to the value, not the name.

| Type | Example | Notes |
|---|---|---|
| `int` | `42` | unlimited size |
| `float` | `3.14` | decimal numbers |
| `str` | `"hello"` | text, immutable |
| `bool` | `True`, `False` | capitalised |
| `NoneType` | `None` | "no value" |
| `list` | `[1, 2, 3]` | ordered, mutable |
| `tuple` | `(1, 2, 3)` | ordered, immutable |
| `dict` | `{"a": 1}` | key-value pairs |
| `set` | `{1, 2, 3}` | unique, unordered |

```python
x = 10
print(type(x))        # <class 'int'>
a, b, c = 1, 2, 3     # multiple assignment
a, b = b, a           # swap
```

**Naming rules:** letters, digits and `_` only; cannot start with a digit; cannot be a keyword; case-sensitive. Convention: `snake_case` for variables and functions, `PascalCase` for classes.

### 1.3 Type casting and input

```python
int("42")       # 42
float("3.5")    # 3.5
str(100)        # "100"
bool(0)         # False  (0, "", [], {}, None are falsy)

name = input("Name: ")          # input() ALWAYS returns a string
age = int(input("Age: "))       # convert when you need a number
```

### 1.4 Operators

| Group | Operators |
|---|---|
| Arithmetic | `+  -  *  /  //  %  **` |
| Comparison | `==  !=  >  <  >=  <=` |
| Logical | `and  or  not` |
| Membership | `in  not in` |
| Identity | `is  is not` |
| Assignment | `=  +=  -=  *=  /=  //=  %=  **=` |

```python
7 / 2     # 3.5   (true division, always float)
7 // 2    # 3     (floor division)
7 % 2     # 1     (remainder)
2 ** 5    # 32    (power)
-7 // 2   # -4    (floors toward minus infinity, not toward zero)
```

**Gotchas**
- `==` compares values, `is` compares identity (same object in memory).
- `and` / `or` short-circuit: `False and f()` never calls `f()`.

### 1.5 Output formatting

```python
name, score = "Asha", 91.456
print("Hi", name, sep=" - ", end="!\n")
print(f"{name} scored {score:.2f}")        # Asha scored 91.46
print("{} scored {}".format(name, score))  # older style
print(f"{1234567:,}")                      # 1,234,567
print(f"{5:03d}")                          # 005
```

---

## 2. Strings

A string is an ordered, **immutable** sequence of characters.

```python
s = "Python"
s[0]        # 'P'
s[-1]       # 'n'   (negative index counts from the end)
len(s)      # 6
```

### 2.1 Slicing

`s[start:end:step]`, where `start` is inclusive and `end` is exclusive.

```python
s = "abcdefg"
s[1:4]     # 'bcd'
s[:3]      # 'abc'
s[3:]      # 'defg'
s[::2]     # 'aceg'
s[::-1]    # 'gfedcba'   (reverse)
```

### 2.2 Common methods

| Method | What it does |
|---|---|
| `upper()`, `lower()`, `title()`, `capitalize()` | change case |
| `strip()`, `lstrip()`, `rstrip()` | remove surrounding whitespace |
| `replace(old, new)` | replace all occurrences |
| `split(sep)` / `sep.join(list)` | string to list / list to string |
| `find(x)` / `index(x)` | position of `x` (`find` gives -1, `index` raises an error) |
| `count(x)` | number of occurrences |
| `startswith(x)`, `endswith(x)` | prefix / suffix test |
| `isdigit()`, `isalpha()`, `isalnum()` | character-type tests |

```python
"a,b,c".split(",")          # ['a', 'b', 'c']
"-".join(["a", "b", "c"])   # 'a-b-c'
"  hi  ".strip()            # 'hi'
```

### 2.3 Looping and escape sequences

```python
for ch in "hello":
    print(ch)

# \n newline   \t tab   \\ backslash   \" quote
print("Line1\nLine2\tTabbed")
```

**Gotchas**
- Strings never change in place. `s.upper()` returns a **new** string; you must assign it: `s = s.upper()`.
- `"5" + 5` is an error. Convert first: `"5" + str(5)` or `int("5") + 5`.

---

## 3. Lists

An ordered, **mutable** collection that can hold mixed types.

```python
nums = [10, 20, 30]
nums[0] = 99          # modify
nums[-1]              # last element
nums[1:3]             # slicing works like strings
```

### 3.1 List methods

| Method | Effect |
|---|---|
| `append(x)` | add one item at the end |
| `extend(iterable)` | add every item of another iterable |
| `insert(i, x)` | insert `x` at index `i` |
| `remove(x)` | remove first occurrence of value `x` |
| `pop(i)` | remove and return item at `i` (last by default) |
| `clear()` | empty the list |
| `index(x)`, `count(x)` | position / number of occurrences |
| `sort()`, `reverse()` | in-place sort / reverse |
| `copy()` | shallow copy |

```python
nums = [3, 1, 2]
nums.sort()                    # in place: [1, 2, 3]
sorted(nums, reverse=True)     # new list: [3, 2, 1]
```

### 3.2 Looping and list comprehension

```python
for i, value in enumerate(nums):
    print(i, value)

squares = [x**2 for x in range(5)]               # [0, 1, 4, 9, 16]
evens   = [x for x in range(10) if x % 2 == 0]   # with a filter
```

### 3.3 Linear search (pattern)

```python
def linear_search(items, target):
    for i, value in enumerate(items):
        if value == target:
            return i
    return -1          # not found
```

**Gotchas**
- `b = a` does **not** copy a list; both names point to the same list. Use `b = a.copy()` or `b = a[:]`.
- `append` adds one item; `extend` unpacks an iterable: `[1].append([2,3])` gives `[1, [2, 3]]`.
- Never remove items from a list while looping over it; build a new list instead.

---

## 4. Tuples

Ordered and **immutable**. Use them for fixed data (coordinates, records) and as dictionary keys.

```python
t = (1, 2, 3)
single = (5,)         # the comma makes it a tuple; (5) is just the number 5
x, y, z = t           # unpacking
t.count(2)            # 1
t.index(3)            # 2
```

- Only two methods exist: `count` and `index`.
- Allows duplicates, mixed types, indexing and slicing, but no item assignment.
- A tuple holding a list is only shallowly immutable: the list inside can still change.

---

## 5. Dictionaries

Key-value pairs. Keys must be **unique and hashable** (str, int, tuple; not list).

```python
student = {"name": "Asha", "age": 20}
student["age"]                # 20
student["city"] = "Pune"      # add / update
student.get("phone", "N/A")   # safe lookup with a default
```

### 5.1 Methods

| Method | Effect |
|---|---|
| `keys()`, `values()`, `items()` | views of keys / values / (key, value) pairs |
| `get(k, default)` | value or default, no error |
| `update(other)` | merge another dict in |
| `pop(k)` | remove key and return its value |
| `popitem()` | remove the last inserted pair |
| `setdefault(k, v)` | return `d[k]`, creating it with `v` if missing |
| `clear()`, `copy()` | empty / shallow copy |

```python
for key, value in student.items():
    print(key, value)

squares = {x: x**2 for x in range(4)}    # dict comprehension
```

**Gotchas**
- `d["missing"]` raises `KeyError`; `d.get("missing")` returns `None`.
- A repeated key silently overwrites the earlier value.

---

## 6. Sets

Unordered collection of **unique** items. Very fast membership tests.

```python
s = {1, 2, 3, 3}      # {1, 2, 3}
empty = set()         # {} would create an empty DICT
s.add(4)
s.discard(10)         # no error if missing
s.remove(1)           # KeyError if missing
```

### 6.1 Set operations

| Operation | Operator | Method |
|---|---|---|
| Union | `a \| b` | `a.union(b)` |
| Intersection | `a & b` | `a.intersection(b)` |
| Difference | `a - b` | `a.difference(b)` |
| Symmetric difference | `a ^ b` | `a.symmetric_difference(b)` |
| Subset test | `a <= b` | `a.issubset(b)` |

```python
unique = list(set([1, 2, 2, 3, 3]))   # remove duplicates (order not guaranteed)
```

### 6.2 Choosing the right collection

| Need | Use |
|---|---|
| Ordered, changeable | list |
| Ordered, fixed | tuple |
| Look up by key | dict |
| Unique items / fast `in` test | set |

---
## 7. Conditional Statements

```python
marks = 72
if marks >= 90:
    grade = "A"
elif marks >= 60:
    grade = "B"
else:
    grade = "C"
```

- Python uses **indentation** (4 spaces) to define blocks.
- Nested conditions are just `if` blocks inside other `if` blocks.

### 7.1 Ternary expression

```python
status = "even" if n % 2 == 0 else "odd"
```

### 7.2 match-case (Python 3.10+)

```python
match command:
    case "start":
        print("Starting")
    case "stop" | "halt":      # | means OR
        print("Stopping")
    case _:                    # default (like else)
        print("Unknown")
```

**Gotchas**
- Use `==` for comparison; `=` is assignment.
- `if x == 1 or 2:` is always true. Write `if x == 1 or x == 2:` or `if x in (1, 2):`.

---

## 8. Loops

### 8.1 while loop

Repeats while a condition stays `True`. Make sure something inside changes the condition, otherwise it never ends.

```python
i = 1
while i <= 5:
    print(i)
    i += 1
```

### 8.2 for loop and range

```python
for i in range(5):          # 0..4
    print(i)
range(2, 10, 2)             # 2, 4, 6, 8   (start, stop, step)
range(10, 0, -1)            # countdown 10..1

for a, b in zip([1, 2], ["x", "y"]):
    print(a, b)
```

### 8.3 break, continue, else

| Keyword | Meaning |
|---|---|
| `break` | leave the loop immediately |
| `continue` | skip the rest of this round, go to the next |
| `else` on a loop | runs only if the loop finished **without** `break` |

```python
for n in range(2, 10):
    if n % 5 == 0:
        break
else:
    print("no multiple of 5 found")
```

### 8.4 Patterns worth remembering

```python
# sum of first n natural numbers
total = 0
for i in range(1, n + 1):
    total += i          # or n * (n + 1) // 2

# count vowels
count = sum(1 for ch in text.lower() if ch in "aeiou")

# multiplication table
for i in range(1, 11):
    print(f"{n} x {i} = {n * i}")
```

---

## 9. Functions

```python
def greet(name, greeting="Hello"):     # default parameter
    """Return a greeting string."""    # docstring
    return f"{greeting}, {name}!"

greet("Asha")                  # Hello, Asha!
greet("Asha", greeting="Hi")   # keyword argument
```

- `return` sends a value back; a function without `return` gives `None`.
- **Parameters** are the names in the definition; **arguments** are the values you pass.
- Positional arguments come before keyword arguments.

### 9.1 *args and **kwargs

```python
def total(*args):          # args is a tuple of extra positional values
    return sum(args)

def show(**kwargs):        # kwargs is a dict of extra keyword values
    for k, v in kwargs.items():
        print(k, v)

total(1, 2, 3)             # 6
show(a=1, b=2)
```

### 9.2 Lambda functions

A small anonymous function written in one expression.

```python
square = lambda x: x * x
sorted(words, key=lambda w: len(w))
list(map(lambda x: x * 2, [1, 2, 3]))      # [2, 4, 6]
list(filter(lambda x: x > 1, [1, 2, 3]))   # [2, 3]
```

### 9.3 Useful built-in functions

`len`, `sum`, `min`, `max`, `abs`, `round`, `sorted`, `reversed`, `range`, `enumerate`, `zip`, `map`, `filter`, `any`, `all`, `type`, `isinstance`, `input`, `print`.

### 9.4 Recursion

A function that calls itself. It **must** have a base case that stops the calls and each call must move toward it.

```python
def factorial(n):
    if n <= 1:          # base case
        return 1
    return n * factorial(n - 1)
```

**Gotchas**
- A missing or unreachable base case causes `RecursionError` (Python stops at about 1000 nested calls).
- Default values are created **once**. Never use a mutable default like `def f(x=[])`; use `def f(x=None)` and create the list inside.
- Variables created inside a function are local; assigning to a global needs the `global` keyword (better: pass values in and return them).
- Always validate input that can break the logic (for example division by zero).

---

## 10. File Handling

### 10.1 Opening modes

| Mode | Meaning | Start position | Truncates file? |
|---|---|---|---|
| `r` | read (file must exist) | beginning | no |
| `w` | write (creates file) | beginning | **yes** |
| `a` | append (creates file) | end | no |
| `r+` | read and write | beginning | no |
| `w+` | write and read | beginning | **yes** |
| `a+` | append and read | end | no |

Add `b` for binary files (`rb`, `wb`).

### 10.2 Reading and writing

Always prefer `with`: it closes the file automatically, even if an error happens.

```python
with open("notes.txt", "r") as f:
    content = f.read()           # whole file as one string
    # f.readline()  -> one line
    # f.readlines() -> list of lines

with open("notes.txt", "w") as f:
    f.write("first line\n")
    f.writelines(["a\n", "b\n"])

with open("notes.txt", "a") as f:
    f.write("added at the end\n")

for line in open("notes.txt"):   # memory friendly: one line at a time
    print(line.strip())
```

### 10.3 Deleting and checking files

```python
import os
if os.path.exists("old.txt"):
    os.remove("old.txt")
```

### 10.4 JSON

| Function | Purpose |
|---|---|
| `json.dump(obj, file)` | write Python object to a file |
| `json.load(file)` | read JSON from a file |
| `json.dumps(obj)` | Python object to JSON **string** |
| `json.loads(text)` | JSON **string** to Python object |

```python
import json
data = {"city": "Pune", "pop": 7000000}
with open("data.json", "w") as f:
    json.dump(data, f, indent=2)
with open("data.json") as f:
    loaded = json.load(f)
```

The trailing **s** in `dumps` / `loads` stands for "string".

### 10.5 Exception handling

```python
try:
    value = int(input("Number: "))
    print(10 / value)
except ValueError:
    print("That was not a number")
except ZeroDivisionError:
    print("Cannot divide by zero")
else:
    print("No error happened")
finally:
    print("Always runs")
```

Common exceptions: `ValueError`, `TypeError`, `KeyError`, `IndexError`, `FileNotFoundError`, `ZeroDivisionError`.

**Gotchas**
- Mode `"w"` wipes the file the moment you open it.
- `json.dump` writes numbers you stored as strings back as strings (a population typed with `input()` stays text unless you convert it).

---

## 11. Object-Oriented Programming (OOP)

OOP groups **data (attributes)** and **behaviour (methods)** into objects. A **class** is the blueprint; an **object** (instance) is something built from it.

```python
class Student:
    school = "ABC College"              # class attribute (shared by all)

    def __init__(self, name, cgpa):     # constructor, runs on creation
        self.name = name                # instance attributes (per object)
        self.cgpa = cgpa

    def info(self):                     # instance method
        return f"{self.name}: {self.cgpa}"

s1 = Student("Asha", 8.7)
print(s1.info())
```

- `self` is the object the method is working on; Python passes it automatically.
- `__init__` is the constructor. Types: default (no arguments besides `self`) and parameterised.

### 11.1 Types of methods

| Type | Decorator | First parameter | Use for |
|---|---|---|---|
| Instance method | none | `self` | work on one object's data |
| Class method | `@classmethod` | `cls` | work on class-level data, alternative constructors |
| Static method | `@staticmethod` | none | utility function that lives in the class |

```python
class Circle:
    pi = 3.14159

    @classmethod
    def change_pi(cls, value):
        cls.pi = value

    @staticmethod
    def is_valid_radius(r):
        return r > 0
```

### 11.2 The four pillars

#### Encapsulation

Bundle data with the methods that use it and control access.

| Style | Syntax | Meaning |
|---|---|---|
| Public | `name` | free to use anywhere |
| Protected | `_name` | convention: "internal, please do not touch" |
| Private | `__name` | name-mangled to `_ClassName__name` |

```python
class BankAccount:
    def __init__(self, balance):
        self.__balance = balance          # private

    @property
    def balance(self):                    # getter
        return self.__balance

    @balance.setter
    def balance(self, value):             # setter with validation
        if value < 0:
            raise ValueError("balance cannot be negative")
        self.__balance = value
```

Python has no true privacy: `obj._BankAccount__balance` still works. Private names are a signal and protection against accidental clashes, not security.

#### Inheritance

A child class reuses and extends a parent class.

```python
class Animal:
    def __init__(self, name):
        self.name = name
    def speak(self):
        return "..."

class Dog(Animal):                  # single inheritance
    def __init__(self, name, breed):
        super().__init__(name)      # call the parent constructor
        self.breed = breed
    def speak(self):                # method overriding
        return "Woof"
```

| Type | Shape |
|---|---|
| Single | one parent, one child |
| Multi-level | grandparent, parent, child |
| Multiple | one child with several parents: `class C(A, B)` |

Python resolves methods using the **MRO** (method resolution order); see it with `C.__mro__`.

#### Abstraction

Hide the details and expose only what matters. An **abstract class** cannot be instantiated and forces child classes to implement certain methods.

```python
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self):
        pass

class Square(Shape):
    def __init__(self, side):
        self.side = side
    def area(self):
        return self.side ** 2
```

#### Polymorphism

"Many forms": the same call behaves differently depending on the object.

- **Method overriding:** a child gives its own version of a parent method.
- **Duck typing:** if an object has the method you call, it works, regardless of its class ("if it quacks like a duck...").

```python
for animal in [Dog("Rex", "Lab"), Animal("Generic")]:
    print(animal.speak())      # each class answers in its own way
```

### 11.3 Handy dunder (magic) methods

| Method | Triggered by |
|---|---|
| `__init__` | creating an object |
| `__str__` | `print(obj)` and `str(obj)` (readable text) |
| `__repr__` | developer-friendly text in the console |
| `__len__` | `len(obj)` |
| `__eq__` | `obj1 == obj2` |

**Gotchas**
- Forgetting `self` as the first parameter gives "takes 1 positional argument but 2 were given".
- Attributes defined at class level are shared by every object; assigning to `obj.attr` creates a separate instance attribute that hides it.
- Always call `super().__init__(...)` in a child constructor when the parent sets up data.

---
# Part 2: NumPy

NumPy provides the **ndarray**: a fixed-type, multi-dimensional array stored in one continuous block of memory. It is the base of almost the whole Python data stack (Pandas, scikit-learn, Matplotlib).

```python
import numpy as np
```

## 12. Why NumPy instead of lists

| | Python list | NumPy array |
|---|---|---|
| Element types | mixed | one type (`dtype`) |
| Speed | slow loops | fast, vectorised C code |
| Memory | high (each item is an object) | compact |
| Math on whole data | needs loops | `arr * 2` works directly |

## 13. Creating arrays

```python
np.array([1, 2, 3])                 # from a list
np.array([[1, 2], [3, 4]])          # 2-D from nested lists
np.zeros((2, 3))                    # 2x3 of 0.0
np.ones((2, 3))                     # 2x3 of 1.0
np.full((2, 2), 7)                  # filled with 7
np.eye(3)                           # identity matrix
np.arange(0, 10, 2)                 # [0 2 4 6 8]   (stop is excluded)
np.linspace(0, 1, 5)                # 5 evenly spaced points, stop INCLUDED
```

### 13.1 Random numbers

```python
rng = np.random.default_rng(42)     # seed makes results repeatable
rng.random((2, 3))                  # floats in [0, 1)
rng.integers(1, 10, size=5)         # ints from 1 to 9
np.random.rand(3)                   # older style, still common
np.random.randint(1, 10, 5)
np.random.seed(0)
```

## 14. Array properties

| Attribute | Meaning |
|---|---|
| `arr.ndim` | number of dimensions |
| `arr.shape` | size along each dimension, e.g. `(2, 3)` |
| `arr.size` | total number of elements |
| `arr.dtype` | element data type |
| `arr.itemsize` | bytes per element |

## 15. Reshaping, indexing, slicing

```python
a = np.arange(12)
b = a.reshape(3, 4)        # total size must stay 12
a.reshape(-1, 2)           # -1 means "work this dimension out"
b.flatten()                # always returns a copy
b.ravel()                  # a view when possible
b.T                        # transpose

b[1, 2]                    # row 1, column 2
b[0]                       # first row
b[:, 1]                    # all rows, column 1
b[0:2, 1:3]                # sub-matrix
b[b > 5]                   # boolean mask: only elements > 5
```

### 15.1 Copy vs view

- A **slice** returns a **view**: changing it changes the original.
- Boolean and fancy indexing return **copies**.
- Make a safe independent copy with `arr.copy()`.

```python
v = a[2:5]
v[0] = 99        # also changes a[2]!
c = a[2:5].copy()
```

## 16. Axes and aggregation

For a 2-D array, `axis=0` runs **down the rows** (one result per column) and `axis=1` runs **across the columns** (one result per row).

```python
m = np.array([[1, 2, 3], [4, 5, 6]])
m.sum()           # 21   (everything)
m.sum(axis=0)     # [5 7 9]   column totals
m.sum(axis=1)     # [ 6 15]   row totals
```

For 3-D arrays the same idea extends: the axis you name is the one that disappears.

## 17. Data types

| Family | dtypes |
|---|---|
| Integer | `int8`, `int16`, `int32`, `int64` |
| Float | `float32`, `float64` |
| Boolean | `bool` |
| Complex | `complex64`, `complex128` |
| Object | `object` (generic Python objects) |

```python
arr = np.array([1, 2, 3], dtype=np.float32)
arr.astype(np.int64)      # convert (returns a new array)
```

**Why dtype matters:** memory use (`int8` is 8x smaller than `int64`), speed, and compatibility with other libraries. NumPy picks the "widest" type needed if you mix types in one array (`[1, 2.5]` becomes float).

## 18. Vectorisation and broadcasting

**Vectorisation:** apply an operation to the whole array without writing a loop.

```python
arr = np.array([2, 4, 5, 6, 8])
arr ** 2        # [ 4 16 25 36 64]
arr + 5         # [ 7  9 10 11 13]
arr * arr       # element-wise product (NOT matrix multiplication)
```

**Broadcasting** lets arrays of different shapes work together. NumPy compares shapes **from the last dimension backwards**; two dimensions are compatible when they are **equal** or one of them is **1**. The size-1 dimension is stretched to match.

```python
a = np.array([[1, 2, 3],
              [4, 5, 6]])     # shape (2, 3)
b = np.array([10, 20, 30])    # shape (3,)
a + b                         # b is applied to every row
```

If shapes cannot be matched (for example `(2, 3)` with `(2,)`), NumPy raises a `ValueError`.

## 19. Useful mathematical functions

| Group | Functions |
|---|---|
| Aggregation | `sum`, `prod`, `min`, `max`, `mean`, `median`, `std`, `var` |
| Position | `argmin`, `argmax` (index of the smallest / largest) |
| Power | `square`, `sqrt`, `power` (also `np.pow` in NumPy 2.x) |
| Log / exp | `log` (natural), `log10`, `log2`, `exp` |
| Rounding | `round`, `floor`, `ceil`, `trunc` |
| Misc | `unique`, `sort`, `abs`, `cumsum` |

```python
np.round(2.47)    # 2.0   nearest integer
np.floor(3.69)    # 3.0   next integer below
np.ceil(4.29)     # 5.0   next integer above
np.trunc(4.29)    # 4.0   cut off the decimals (toward zero)
np.unique([1, 9, 3, 3, 2, 2])    # [1 2 3 9]   sorted unique values
```

### 19.1 Z-score normalisation

Rescales data to mean 0 and standard deviation 1: `z = (x - mean) / std`.

```python
arr = np.array([[1, 2], [3, 4]])
normalized = (arr - np.mean(arr)) / np.std(arr)
```

**Gotchas**
- Arrays hold **one** dtype. Mixing ints and strings turns everything into strings.
- `arr1 * arr2` is element-wise; use `arr1 @ arr2` or `np.dot` for matrix multiplication.
- Printing a huge array floods the screen and bloats notebook files. Print a slice such as `arr[:10]`.

---

# Part 3: Pandas

Pandas gives two table-like structures built on NumPy: **Series** (one labelled column) and **DataFrame** (a table of columns).

```python
import pandas as pd
```

## 20. Series and DataFrame

```python
s = pd.Series([10, 20, 30], index=["a", "b", "c"])
s["b"]                        # 20

df = pd.DataFrame({
    "name": ["Asha", "Ravi"],
    "age": [20, 22],
})
```

### 20.1 Reading and writing data

```python
df = pd.read_csv("data.csv")
df = pd.read_json("data.json")
df.to_csv("out.csv", index=False)    # index=False avoids an extra "Unnamed: 0" column
df.to_json("out.json")
```

**Gotcha:** `to_csv` without `index=False` saves the row index as a column; reading the file back shows a useless `Unnamed: 0` column that you then have to drop.

## 21. Inspecting a DataFrame

| Call | Shows |
|---|---|
| `df.head(n)`, `df.tail(n)` | first / last `n` rows (default 5) |
| `df.sample(n)` | `n` random rows |
| `df.shape` | `(rows, columns)` |
| `df.info()` | column names, non-null counts, dtypes, memory |
| `df.describe()` | count, mean, std, min, quartiles, max (numeric columns) |
| `df.columns`, `df.index`, `df.dtypes` | structure |
| `df.nunique()` | number of distinct values per column |
| `df["col"].value_counts()` | frequency of each value |

## 22. Selecting and filtering

```python
df["age"]                     # one column (Series)
df[["name", "age"]]           # several columns (DataFrame)

df.loc[0, "name"]             # by LABEL:    row label, column label
df.loc[0:2, "name":"age"]     # label slices include the END
df.iloc[0, 1]                 # by POSITION: row number, column number
df.iloc[0:2, 0:2]             # position slices exclude the END

df[df["age"] > 20]                            # boolean filter
df[(df["age"] > 20) & (df["name"] == "Ravi")] # combine with & | ~ and brackets
df[df["name"].isin(["Asha", "Ravi"])]
```

## 23. Data cleaning

### 23.1 Missing values

```python
df.isnull()              # True where a value is missing
df.isnull().sum()        # missing count per column
df.dropna()              # drop rows that contain any missing value
df.dropna(axis=1)        # drop columns instead
df.fillna(0)             # fill with a constant
df["age"] = df["age"].fillna(df["age"].mean())   # fill with the mean
df.ffill()               # copy the previous value forward
df.bfill()               # copy the next value backward
```

### 23.2 Duplicates and types

```python
df.duplicated()                  # True for repeated rows
df = df.drop_duplicates()
df["age"] = df["age"].astype("int64")    # fill NaN first: int cannot hold NaN
```

### 23.3 Strings, apply, map, replace

```python
df["gender"] = df["gender"].str.lower()          # also .upper() .capitalize()
df["name"].str.split(" ")
df["country"].str.contains("india", case=False)

df["tax"] = df["income"].apply(lambda x: "20%" if x >= 50000 else "10%")
df["gender"] = df["gender"].map({"Male": "M", "Female": "F"})   # unmapped values become NaN
df["country"] = df["country"].replace("US", "United States")
df = df.assign(new_income=df["income"] * 1.1)    # add a column, returns a new frame
```

| Method | Use it for |
|---|---|
| `apply(func)` | any function, row- or element-wise |
| `map(dict_or_func)` | translate values of **one Series** |
| `replace(old, new)` | swap specific values |
| `assign(col=...)` | create columns in a chain |

### 23.4 Renaming, sorting, ranking, column order

```python
df.columns = ["ID", "Name", "Age"]                 # rename all
df = df.rename(columns={"Income": "Salary"})       # rename some

df.sort_values("Age", ascending=False)
df.sort_values(["Age", "Salary"], ascending=[False, True])
df.sort_index()
df = df.reset_index(drop=True)                     # rebuild 0..n-1 index

df["Rank"] = df["Age"].rank(ascending=True)

cols = [c for c in df.columns if c != "id"] + ["id"]   # move "id" to the end
df = df[cols]
```

**Gotcha:** most methods return a **new** DataFrame. Assign the result (`df = df.dropna()`) or use `inplace=True`. Use `df.copy()` before experimenting so the original stays safe.

## 24. Grouping and aggregation

Group rows by a column, then compute something per group.

```python
df.groupby("Gender")["Income"].mean()
df.groupby("Country")["Income"].max()
df.groupby("Country").agg({"Income": ["min", "max", "mean"], "Age": "mean"})
df.groupby(["Country", "Gender"])["Income"].sum()
```

Think of it as three steps: **split** into groups, **apply** a function, **combine** the results.

## 25. Combining DataFrames

### 25.1 concat: stacking

```python
pd.concat([df1, df2])                       # rows (axis=0, default)
pd.concat([df1, df2], ignore_index=True)    # renumber the index
pd.concat([df1, df2], axis=1)               # side by side (columns)
```

### 25.2 merge: SQL-style joins

```python
pd.merge(customers, orders, on="customer_id")                  # inner (default)
pd.merge(customers, orders, on="customer_id", how="left")
pd.merge(customers, orders, on="customer_id", how="right")
pd.merge(customers, orders, on="customer_id", how="outer")
```

| `how` | Keeps |
|---|---|
| `inner` | only keys present in **both** tables |
| `left` | every row of the left table, matches from the right (else NaN) |
| `right` | every row of the right table |
| `outer` | everything from both |

## 26. Reshaping: melt and pivot

**melt** turns a wide table into a long one; **pivot** does the reverse.

```python
long_df = df.melt(
    id_vars=["Country", "Year"],        # columns to keep as they are
    value_vars=["Sales", "Profit"],     # columns to unpivot
    var_name="Metric",
    value_name="Value",
)

wide_df = long_df.pivot(index=["Country", "Year"], columns="Metric", values="Value")
```

`pivot` fails if the same index/column pair appears twice; use `pivot_table(..., aggfunc="sum")` to aggregate duplicates.

## 27. Quick plotting with Pandas

Pandas plots through Matplotlib.

```python
df["Age"].hist()                                   # distribution
df.plot(kind="scatter", x="Age", y="Salary")       # relation between two numbers
df.plot(kind="bar", x="Name", y="Salary")          # comparison across categories
df.plot(kind="line")
```

---

# Part 4: Upcoming Topics

These sections are placeholders. They will be filled in as the course and my practice progress.

## 28. Matplotlib (planned)

- Figure, axes, `plt.plot`, `plt.scatter`, `plt.bar`, `plt.hist`
- Titles, labels, legends, colours, subplots, saving figures

## 29. SQL (planned)

- `SELECT`, `WHERE`, `ORDER BY`, `GROUP BY`, `HAVING`
- Joins, subqueries, constraints, indexes

## 30. C++ for DSA (planned)

- Syntax basics, STL containers (`vector`, `map`, `set`, `stack`, `queue`)
- Complexity analysis, sorting and searching, recursion, core data structures

---

# Appendix: Coverage Tracker

Update this table whenever a topic is added or improved.

| Topic | Status | Source in repo |
|---|---|---|
| Python basics, strings | Done | `Learning-Python` Parts 1 to 3, CWH handbook |
| Lists, tuples, dicts, sets | Done | Part 3 notes and `Codes/Data Types` |
| Conditionals, loops, functions | Done | Part 2 notes and code |
| File I/O, JSON, exceptions | Done | Part 5 code (`File-IO`) |
| OOP | Done | Part 4 notes and code |
| NumPy | Done | `Data Science/Numpy` |
| Pandas | Done | `Data Science/Pandas` |
| Matplotlib | Not started | |
| SQL | Not started | |
| C++ for DSA | Not started | |
