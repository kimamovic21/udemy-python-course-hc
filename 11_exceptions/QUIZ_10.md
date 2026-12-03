# Quiz 10: Exception Handling

Section 10 · 8 questions


## Question 01

You’re writing a calculator app. What kind of error will be raised if the user tries to divide by zero?


**Answer:** `ZeroDivisionError`


## Question 02

Which block lets you handle a runtime error without crashing your program?


**Answer:** The `except` block.


## Question 03

Which block will execute no matter what, whether an error occurred or not?


**Answer:** `finally`


## Question 04

You want to raise your own custom error in a signup system when the password is too short. What keyword do you use?


**Answer:** `raise`


## Question 05

Which is the correct way to define a custom exception class?


**Answer:**

```python
class CustomError(Exception):
    pass
```


## Question 06

What type of error is raised when you try to open a file that does not exist?


**Answer:** `FileNotFoundError`


## Question 07

How can you safely read a file and ensure it closes properly?


**Answer:** `Using try-finally`


## Question 08

What is a better alternative to ensure a file is always closed, even if an error occurs?


**Answer:** The `with` statement (context manager).