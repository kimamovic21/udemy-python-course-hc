# Pydantic

This folder corresponds to **Udemy section 19: All that you should know about Pydantic** and follows [Asyncio in Python](../13_async_python/README.md). The local folder number is `14`; the course section number is `19`.

**Status: in progress — current course section.** The user, product, cart, and blog-post models introduce runtime validation, required fields, defaults, collection types, and optional values.

[Main project overview](../README.md#folder-overview)

## Learning order and files

Start with [01_basics/first_model.py](01_basics/first_model.py). **This was the first Python file created in this section and is the starting point for learning or revisiting the examples.** It belongs to `01_basics`, the first folder. Follow the documented lesson order as more files are added, even if the editor sorts them differently.

| File | Lesson and purpose |
| --- | --- |
| [01_basics/first_model.py](01_basics/first_model.py) | Video 141, **Why Pydantic is important**: define a user model, unpack input data, and observe validation of an invalid integer. |
| [01_basics/product_model.py](01_basics/product_model.py) | Continue with a product model: required fields, the `in_stock=True` default, and errors for missing `id` and `price`. |
| [01_basics/field_example.py](01_basics/field_example.py) | Continue with `Cart` and `BlogPost`: typed collections, optional values, dictionary unpacking, and printing a validated cart. |

New examples will be documented as the section grows. Video-progress notes remain in `documentation.txt`, maintained by the repository owner.

## Installation and running

Pydantic is a third-party package. Install it in the Python environment used to run the course:

```powershell
python -m pip install pydantic
python "14_pydantic/01_basics/first_model.py"
python "14_pydantic/01_basics/product_model.py"
python "14_pydantic/01_basics/field_example.py"
```

The missing-package fix was verified with Python 3.15 and Pydantic 2.14.4. Opening the file and pressing **Ctrl + S** also uses the existing Python Run on Save configuration.

If Pylance still reports an unresolved import, use **Python: Select Interpreter** to select the same environment used for installation. Compare it with `python -c "import sys; print(sys.executable)"` in the terminal. Reload the VS Code window if needed.

Run the scripts separately. The current user example demonstrates an invalid ID; the product example demonstrates missing required fields. Their validation errors are explained below. The field example successfully creates and prints a cart. None of these scripts creates files or needs a browser or network connection after installation.

## How the first model works

1. `from pydantic import BaseModel` imports Pydantic's base class for data models.
2. `class User(BaseModel):` defines a model with the fields `id: int`, `name: str`, and `is_active: bool`. These fields are required because no default values are defined.
3. `input_data` contains the values supplied to the model.
4. `User(**input_data)` unpacks the dictionary into named arguments, equivalent to passing `id=...`, `name=...`, and `is_active=...`.
5. Pydantic validates the values and performs supported conversions under its default, non-strict behavior. A successful call creates a `User` instance; invalid input raises `ValidationError`.
6. `print(user)` displays the model's fields after successful construction.

Python type annotations by themselves do not generally validate runtime input. In this example, inheriting from `BaseModel` supplies the runtime validation.

## Current input: a validation error is expected

The supplied example currently uses:

```python
input_data = {"id": "101a", "name": "Chaicode", "is_active": True}
```

`"101a"` cannot be parsed as an integer. Pydantic therefore raises a `ValidationError` for the `id` field with the error type `int_parsing`. Model construction stops, so `print(user)` is not reached.

This is different from `ModuleNotFoundError: No module named 'pydantic'`:

| Message | Meaning |
| --- | --- |
| `ModuleNotFoundError` | Pydantic is missing from the interpreter being used. Install it in that environment. |
| `ValidationError` for `"101a"` | Pydantic is installed and rejects input that does not satisfy the model. |

The Python file retains this invalid input as a validation demonstration.

## Trying valid input

For a successful example, the input could instead be:

```python
input_data = {"id": 101, "name": "Chaicode", "is_active": True}
```

Expected model display:

```text
id=101 name='Chaicode' is_active=True
```

The numeric string `"101"` is also accepted and converted to the integer `101` with the current model's default settings. The string `"101a"` is rejected rather than partially converted. Both successful cases and rejection of the original input were checked without changing the lesson file.

## Product model: required fields and defaults

Continue with [01_basics/product_model.py](01_basics/product_model.py), the second example in this section, after `first_model.py`.

`Product(BaseModel)` defines four fields:

| Field | Type | Required? |
| --- | --- | --- |
| `id` | `int` | Yes. |
| `name` | `str` | Yes. |
| `price` | `float` | Yes. |
| `in_stock` | `bool` | No; defaults to `True` when omitted. |

The file demonstrates three construction attempts:

1. `product_one` supplies all four fields and is created successfully.
2. `product_two` supplies `id`, `name`, and `price`. Pydantic supplies `in_stock=True` from the model's default.
3. `product_three = Product(name="keyboard")` omits the required `id` and `price` fields. Pydantic raises a `ValidationError` with two `missing` errors, so this assignment does not complete.

There are no `print()` calls in this file. The first two models are created without terminal output; the third construction produces the validation traceback. This demonstrates missing required data rather than a package-installation problem.

For comparison, an input containing the required fields would succeed:

```python
Product(id=3, name="keyboard", price=49.99)
```

Its `in_stock` value would default to `True`. This valid alternative is a documentation example; the Python file keeps the supplied incomplete third input.

## Collection fields, optional values, and dictionary unpacking

Continue with [01_basics/field_example.py](01_basics/field_example.py), the third example in `01_basics`.

The file defines two models:

| Model | Fields and behavior |
| --- | --- |
| `Cart` | Required `user_id: int`, `items: List[str]`, and `quantities: Dict[str, int]`. |
| `BlogPost` | Required `title: str` and `content: str`; `image_url: Optional[str] = None` accepts a string or `None` and defaults to `None` when omitted. |

`List[str]` describes a list of strings, and `Dict[str, int]` describes a dictionary with string keys and integer values. `List`, `Dict`, and `Optional` come from Python's standard-library `typing` module and require no additional installation.

The `= None` gives `image_url` its default. `Optional[str]` describes the accepted types; it does not by itself supply a default in Pydantic v2. The current script defines `BlogPost` but does not create or print a blog-post instance.

The cart is built from `cart_data`:

```python
cart = Cart(**cart_data)
print(cart)
```

Here `**` unpacks dictionary keys and values into named arguments. It is equivalent to:

```python
cart = Cart(
    user_id=123,
    items=["Laptop", "Mouse", "Keyboard"],
    quantities={"laptop": 1, "mouse": 2, "keyboard": 3},
)
```

Pydantic validates the field values, and the final `print(cart)` displays:

```text
user_id=123 items=['Laptop', 'Mouse', 'Keyboard'] quantities={'laptop': 1, 'mouse': 2, 'keyboard': 3}
```

The initial version created the cart without printing it, so a successful run had no terminal output. The added `print(cart)` makes the result visible. No files are created.

## Useful links and package source

- [Pydantic documentation](https://docs.pydantic.dev/latest/): official overview and guides.
- [Pydantic installation](https://docs.pydantic.dev/latest/install/): installing the package in a Python environment.
- [Models](https://docs.pydantic.dev/latest/concepts/models/): `BaseModel`, fields, model creation, and validation.
- [Field defaults](https://docs.pydantic.dev/latest/concepts/fields/#default-values): defaults such as `in_stock=True` and `image_url=None`, and how they differ from optional type annotations.
- [Unpacking argument lists](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists): passing dictionary entries as keyword arguments with `**`.
- [Missing-field validation errors](https://docs.pydantic.dev/latest/errors/validation_errors/#missing): errors raised for required data absent from an input.
- [Pydantic — GitHub](https://github.com/pydantic/pydantic): official source repository.
