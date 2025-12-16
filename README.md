# 📐 Polygon Calculator

## Overview

The **Polygon Calculator** is a Python project that demonstrates object-oriented programming (OOP) concepts by modeling geometric shapes. It implements a `Rectangle` class and a `Square` class (which inherits from `Rectangle`) to calculate properties such as area, perimeter, diagonal length, and visual representations using text.

This project emphasizes **inheritance**, **method overriding**, and **code reuse**, while ensuring the behavior of squares stays mathematically correct.

---

## Key Concepts Used

* Object-Oriented Programming (OOP)
* Class inheritance
* Method overriding
* Encapsulation
* Polymorphism
* Mathematical computations using Python’s `math` module

---

## Rectangle Class

### Purpose

The `Rectangle` class represents a rectangle defined by a width and a height. It provides methods to compute common geometric properties and utility functions for visualization and comparison.

### Initialization

```python
Rectangle(width, height)
```

When a rectangle is created, it stores the given `width` and `height` as attributes.

---

### Rectangle Methods

#### `set_width(width)`

Updates the rectangle’s width.

#### `set_height(height)`

Updates the rectangle’s height.

#### `get_area()`

Returns the area of the rectangle:

```
area = width × height
```

#### `get_perimeter()`

Returns the perimeter of the rectangle:

```
perimeter = 2 × (width + height)
```

#### `get_diagonal()`

Returns the length of the diagonal using the Pythagorean theorem:

```
√(width² + height²)
```

#### `get_picture()`

Returns a string visualization of the rectangle using `*` characters.

* Each row contains `width` stars
* There are `height` rows
* Each row ends with a newline (`\n`)
* If either dimension exceeds 50, it returns:

```
Too big for picture.
```

#### `get_amount_inside(shape)`

Determines how many times another shape (rectangle or square) can fit inside the rectangle **without rotation or overlap**.

It uses floor division to ensure only whole shapes are counted.

#### `__str__()`

Provides a readable string representation:

```
Rectangle(width=5, height=10)
```

---

## Square Class

### Purpose

The `Square` class represents a square, which is a special case of a rectangle where all sides are equal. It inherits from `Rectangle` to reuse existing functionality while enforcing square-specific rules.

### Initialization

```python
Square(side)
```

The side length is assigned to both `width` and `height` using the parent `Rectangle` constructor.

---

### Square Methods

#### `set_width(width)`

Overrides the rectangle method to ensure both width and height stay equal.

#### `set_height(height)`

Overrides the rectangle method to ensure both width and height stay equal.

#### `set_side(side)`

Sets both the width and height to the given side length.

#### `__str__()`

Returns a square-specific string representation:

```
Square(side=9)
```

---

## Why Inheritance Is Used

* A square **is a rectangle**, so it makes sense to reuse rectangle logic.
* Inheritance prevents duplicated code for:

  * Area
  * Perimeter
  * Diagonal
  * Picture rendering
* Method overriding ensures mathematical correctness when changing a square’s dimensions.

---

## Example Usage

```python
rect = Rectangle(10, 5)
print(rect.get_area())
rect.set_height(3)
print(rect.get_perimeter())
print(rect)
print(rect.get_picture())

sq = Square(9)
print(sq.get_area())
sq.set_side(4)
print(sq.get_diagonal())
print(sq)
print(sq.get_picture())

rect.set_height(8)
rect.set_width(16)
print(rect.get_amount_inside(sq))
```

### Output

```
50
26
Rectangle(width=10, height=3)
**********
**********
**********

81
5.656854249492381
Square(side=4)
****
****
****
****

8
```

---

## Summary

This project cleanly models rectangles and squares using object-oriented design. It shows how inheritance and method overriding can be used to create flexible, reusable, and mathematically accurate code while keeping behavior intuitive and easy to extend.

It’s a strong example of applying OOP principles to a real-world problem in Python.
