# Quiz 02: Data Types in Python

Section 2 · 43 questions


## Question 01

Which of the following data types is immutable in Python?


**Answer:** String


## Question 02

What does the id() function return in Python?


**Answer:** Memory address of the object


## Question 03

What is the output of the following code?

```python
a = 5
b = 5
print(id(a) == id(b))
```


**Answer:** `True`


## Question 04

Which of the following values is NOT a valid integer in Python?


**Answer:** `2.5`


## Question 05

What is the output of the following logical operation?

```python
True and False
```


**Answer:** `False`


## Question 06

What does this return?

```python
"Python"[0]
```


**Answer:** `'P'`


## Question 07

What is the output of this slice?

```python
"Programming"[0:5]
```


**Answer:** `'Progr'`


## Question 08

Which of the following statements is correct about string slicing?


**Answer:** You can slice backwards using a negative step


## Question 09

Which encoding will fail to encode the following string: "café"?


**Answer:** ascii


## Question 10

Which of the following is a valid tuple in Python?


**Answer:** `(1, 2, 3)`


## Question 11

Which of these statements is not true about tuples in Python?


**Answer:** Tuples can be changed after creation


## Question 12

Which operator is used for membership testing in tuples?


**Answer:** `in`


## Question 13

What will this output be?

```python
t = ("apple", "banana", "cherry")
print("mango" in t)
```


**Answer:** `False`


## Question 14

Which method adds an element at the end of a list?


**Answer:** `append()`


## Question 15

What list method can add multiple elements at once?


**Answer:** `extend()`


## Question 16

What does list.pop() do by default?


**Answer:** Removes the last element


## Question 17

Which list method removes a specific value?


**Answer:** `remove()`


## Question 18

How do you insert an item at a specific index in a list?


**Answer:** `list.insert(index, item)`


## Question 19

What does the reverse() method do?


**Answer:** reverses the list in place


## Question 20

Which method sorts a list in ascending order by default?


**Answer:** `sort()`


## Question 21

What does max([1, 5, 3]) return?


**Answer:** `5`


## Question 22

What is the output of min(["z", "a", "m"])?


**Answer:** `'a'`


## Question 23

What does "hello" + "world" return in Python?


**Answer:** `'helloworld'`


## Question 24

Which operator is overloaded in the expression [1, 2] + [3, 4]?


**Answer:** `+`


## Question 25

What is the result of list("abc")?


**Answer:** `['a', 'b', 'c']`


## Question 26

Which of the following is a valid set in Python?


**Answer:** `{1, 2, 3}`


## Question 27

Which method returns a set containing all unique elements from two sets?


**Answer:** `union()`


## Question 28

Which method returns elements present in one set but not in the other?


**Answer:** `difference()`


## Question 29

Which method returns only the common elements between two sets?


**Answer:** `intersection()`


## Question 30

What will the expression "apple" in {"apple", "banana"} return?


**Answer:** `True`


## Question 31

What is a key difference between set and frozenset in Python?


**Answer:** frozenset is immutable


## Question 32

Which of the following operations is not allowed on a frozenset?


**Answer:** `add()`


## Question 33

How do you create an empty dictionary in Python?


**Answer:** `dict = {}`


## Question 34

Which syntax correctly adds a new key-value pair to a dictionary?


**Answer:** `dict["name"] = "Alice"`


## Question 35

How do you access the value of the "age" key in the "person" dictionary?


**Answer:** `person["age"]`


## Question 36

Which method safely accesses a key and avoids errors if the key is missing in a dictionary?


**Answer:** `person.get("age")`


## Question 37

How do you delete a key "email" from a dictionary user?


**Answer:** `del user["email"]`


## Question 38

Which method removes and returns the last inserted key-value pair from a dictionary?


**Answer:** `popitem()`


## Question 39

Which method merges another dictionary into the current one?


**Answer:** `update()`


## Question 40

What does the keys() method return?


**Answer:** A view object of all keys


## Question 41

Which method returns all the values in a dictionary?


**Answer:** `values()`


## Question 42

What does the items() method return in a dictionary?


**Answer:** A view object of (key, value) pairs


## Question 43

What is the result of "name" in person if person is a dictionary?


**Answer:** checks if "name" is a key

