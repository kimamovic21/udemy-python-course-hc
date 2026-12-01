# Pydantic

This folder corresponds to **Udemy section 19: All that you should know about Pydantic** and follows [Asyncio in Python](../13_async_python/README.md). The local folder number is `14`; the course section number is `19`.

**Status: in progress — current course section.** The first lesson introduces data models and runtime validation with `BaseModel`.

[Main project overview](../README.md#folder-overview)

## Learning order and files

Start with [01_basics/first_model.py](01_basics/first_model.py). **This was the first Python file created in this section and is the starting point for learning or revisiting the examples.** It belongs to `01_basics`, the first folder. Follow the documented lesson order as more files are added, even if the editor sorts them differently.

| File | Lesson and purpose |
| --- | --- |
| [01_basics/first_model.py](01_basics/first_model.py) | Video 141, **Why Pydantic is important**: define a user model, unpack input data, and observe validation of an invalid integer. |

New examples will be documented as the section grows. Video-progress notes remain in `documentation.txt`, maintained by the repository owner.

## Installation and running

Pydantic is a third-party package. Install it in the Python environment used to run the course:

```powershell
python -m pip install pydantic
python "14_pydantic/01_basics/first_model.py"
```

The missing-package fix was verified with Python 3.15 and Pydantic 2.14.4. Opening the file and pressing **Ctrl + S** also uses the existing Python Run on Save configuration.

If Pylance still reports an unresolved import, use **Python: Select Interpreter** to select the same environment used for installation. Compare it with `python -c "import sys; print(sys.executable)"` in the terminal. Reload the VS Code window if needed.

The script creates no files and needs no browser or network connection after installation.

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

## Useful links and package source

- [Pydantic documentation](https://docs.pydantic.dev/latest/): official overview and guides.
- [Pydantic installation](https://docs.pydantic.dev/latest/install/): installing the package in a Python environment.
- [Models](https://docs.pydantic.dev/latest/concepts/models/): `BaseModel`, fields, model creation, and validation.
- [Pydantic — GitHub](https://github.com/pydantic/pydantic): official source repository.
