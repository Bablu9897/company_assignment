# Rectangle Class – Custom Iteration in Python

## Objective

The objective of this assignment is to create a custom Python class named `Rectangle` that stores the length and width of a rectangle and allows iteration over its instance.

## Requirements

1. The Rectangle class must accept two integer arguments: `length` and `width`.
2. An instance of the Rectangle class must be iterable.
3. When iterating over the instance, it must return:
   - First: `{'length': value_of_length}`
   - Second: `{'width': value_of_width}`

## Implementation

### rectangle.py

```python
class Rectangle:

    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        yield {'length': self.length}
        yield {'width': self.width}


# Create Rectangle object
rectangle = Rectangle(10, 5)

# Iterate over Rectangle object
for item in rectangle:
    print(item)
```

## Explanation

### 1. Constructor (`__init__`)

The `__init__()` method initializes the Rectangle object with two parameters: length and width.

Both values are stored as instance attributes using `self.length` and `self.width`.

### 2. Iterator (`__iter__`)

The `__iter__()` method makes the Rectangle object iterable.

It allows us to use a `for` loop directly on the Rectangle instance.

### 3. Yield Keyword

The `yield` keyword returns values one at a time.

- The first yield returns the length in dictionary format.
- The second yield returns the width in dictionary format.

This ensures that the values are returned in the required order.

## Expected Output

```text
{'length': 10}
{'width': 5}
```

## Conclusion

The Rectangle class successfully meets all the given requirements.

It accepts length and width as integer arguments, supports iteration, and returns the length first followed by the width in the required dictionary format.