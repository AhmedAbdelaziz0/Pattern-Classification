# Python Basics

## Input/Output Statements


```python
# display a message
print("Hello World")

# get input from user
name = input()  # name is a string variable
```

## Strings

```python
# regular string
str_var = "Hello"

# formtaed string
str_var2 = f"Hello {name}"
str_var2 = "Hello {}".format(name)
str_var2 = "Hello {0}".format(name)

firt_name = "First"
last_name = "Last"
myvar = firt_name + last_name # concat
```

## Operations

```python
a = 2
b = 5

print(f"a + b = {a + b}")
print(f"a * b = {a * b}")
print((a == 2) and (b is not None))
```

## Datatypes

```python
string_var = "Hello, World!"
int_var = 10
float_var = 3.14
bool_var = True
list_var = [1, 2, 3]
tuple_var = (1, 2, 3)
set_var = {1, 2, 3}
dict_var = {"key": "value"}
none_var = None
```

## Control Flow
```python
if condition:
    # code block
elif another_condition:
    # another block
else:
    # final block

for i in range(5):
    if i == 3:
        continue
    print(i)

while True:
    if some_condition:
        break
```

## Comprehensions

```python
squared = [i**2 for i in range(10)]
```

## Functions

```python
def myFunction(first, second):
    return first + second

add = lambda x, y : x + y  # inline function
```


## Classes

```python
class MyClass:
    def __init__(self, value):
        self.value = value

    def display(self):
        print(self.value)
```


## Modules

```python
import math
from math import sqrt
import numpy as np
```
