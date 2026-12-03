# Quiz 09: Object-Oriented Programming

Section 9 · 13 questions


## Question 01

You’re creating a blueprint for a Car that can be used to create multiple cars like Honda, Tesla, etc. What is this blueprint called?


**Answer:** Class.


## Question 02

When you create a car using `Car("Tesla")`, what is that created instance called?


**Answer:** Object.


## Question 03

What is the use of the `self` keyword inside a class method?


**Answer:** It refers to the current object.


## Question 04

Which method is automatically called when a new object is created from a class?


**Answer:** `__init__`


## Question 05

What will this code output?

```python
class A:
    x = 10

obj = A()
obj.x = 20
print(A.x, obj.x)
```


**Answer:** `10 20`


## Question 06

What is the term for when an instance variable hides a class variable with the same name?


**Answer:** Shadowing.


## Question 07

Which syntax is used to make one class inherit from another?


**Answer:** `(ParentClass)`


## Question 08

What is composition in object-oriented programming?


**Answer:** Using a class inside another class.


## Question 09

You want to reuse the parent class constructor in a child class. Which function do you use?


**Answer:** `super()`


## Question 10

What does MRO stand for in Python OOP?


**Answer:** Method Resolution Order.


## Question 11

Which method is not tied to any instance and doesn’t access `self` or `cls`?


**Answer:** Static method.


## Question 12

What is the difference between `@classmethod` and `@staticmethod`?


**Answer:** A class method receives the class (`cls`); a static method receives neither `self` nor `cls`.


## Question 13

What is the purpose of the `@property` decorator in Python?


**Answer:** It makes a method accessible like an attribute.
