# Quiz 03: Conditionals in Python

Section 3 · 10 questions

Test your understanding of conditionals in Python introduced in Section 3.


## Question 01

You’re building a ride-sharing app. You want to check if the user’s age is above 18 before booking a ride. Which keyword will you use?


**Answer:** `if`


## Question 02

You’re developing a movie ticket system. If the user is a student, give 50% off. Otherwise, charge full price. How do you write this in Python?


**Answer:**

```python
if student:
    price = 50
else:
    price = 100
```


## Question 03

Your grocery app asks the user to input how many items they want to buy. Which function helps you get that input?


**Answer:** `input()`


## Question 04

You’re writing a quiz app. If the answer is A, give 5 points; if B, give 3 points; else give 0. What do you use?


**Answer:** `elif`


## Question 05

In a banking app, you first check if the user is logged in. If yes, then check if they have enough balance. What kind of condition is this?


**Answer:** Nested condition (`if` inside another `if`).


## Question 06

In your e-commerce project, you want to know the type of cart_total. What function helps you check that?


**Answer:** `type()`


## Question 07

A user enters their age as text in a travel booking form. How do you safely convert that to an integer?


**Answer:** `int(age)` converts the age text to an integer. Use `try`/`except ValueError` to handle invalid input safely.

```python
try:
    age = int(age)
except ValueError:
    print("Please enter a valid whole number.")
```


## Question 08

You’re building a food delivery app. You want to assign “Free Delivery” if bill > 500, else “50 bucks” delivery charge. What’s the cleanest one-liner?


**Answer:** `"Free" if bill > 500 else "50 bucks"`


## Question 09

Python 3.10 introduced a new way to handle multiple user roles like ‘admin’, ‘editor’, or ‘viewer’. What is it?


**Answer:** `match`/`case`.


## Question 10

You’re building a smart home app. Based on the voice command, perform an action: “play music”, “turn off lights”, etc. What does this code do?

```python
command = "play music"
match command:
    case "play music":
        print("Launching Spotify")
    case "turn off lights":
        print("Lights off")
```


**Answer:** Prints `"Launching Spotify"`.
