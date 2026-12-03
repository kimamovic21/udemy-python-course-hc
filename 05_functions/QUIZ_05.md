# Quiz 05: Functions in Python

Section 5 · 16 questions


## Question 01

You’re working on a weather app and need to convert Celsius to Fahrenheit in multiple places. What’s the best way to avoid writing the same formula again and again?


**Answer:** Write a function.


## Question 02

Why is breaking your logic into small functions considered good practice?


**Answer:** It helps separate concerns and improves readability.


## Question 03

What is the correct way to define and call a function in Python?


**Answer:**

```python
def greet():
    # logic
    pass

greet()
```


## Question 04

Which of the following is a benefit of using functions?


**Answer:** Reduces complexity.


## Question 05

What is the difference between a parameter and an argument?


**Answer:** Parameters are placeholders in the function definition; arguments are actual values passed.


## Question 06

What will this function return?

```python
def square(x):
    return x * x

print(square(4))
```


**Answer:** `16`


## Question 07

Which of the following is in the correct order of scope resolution?


**Answer:** Local → Enclosing → Global → Built-in


## Question 08

What will this code output?

```python
x = "global"

def outer():
    x = "enclosing"

    def inner():
        x = "local"
        print(x)

    inner()

outer()
```


**Answer:** `local`


## Question 09

Which keyword lets you modify a global variable inside a function?


**Answer:** `global`


## Question 10

What will this code output?

```python
def outer():
    count = 0

    def inner():
        nonlocal count
        count += 1
        return count

    return inner()

print(outer())
```


**Answer:** `1`


## Question 11

Which function call is valid for this definition?

```python
def greet(name="back"):
    print(f"Welcome, {name}!")
```


**Answer:** Both.


## Question 12

What is the purpose of `*args` in a function?


**Answer:** To accept any number of positional arguments.


## Question 13

Which function call handles both positional and keyword arguments?


**Answer:** `profile(1, 2, age=34, city="Jaipur")`


## Question 14

Which of these is a pure function?


**Answer:** A function that returns a value and doesn’t change external state.


## Question 15

What is a key characteristic of recursive functions?


**Answer:** They call themselves.


## Question 16

Which of these is an example of a lambda function?


**Answer:** `lambda x: x * x`
