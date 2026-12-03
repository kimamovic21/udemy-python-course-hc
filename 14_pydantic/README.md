# Pydantic

This folder corresponds to **Udemy section 19: All that you should know about Pydantic** and follows [Asyncio in Python](../13_async_python/README.md). The local folder number is `14`; the course section number is `19`.

**Status: complete — final course section.** The examples cover model validation, nested and recursive data, and serialization. Study `01_basics` before `02_serialization`; the section ends with Role Play 4, documented at the end of this README.

[Main project overview](../README.md#folder-overview)

## Learning order and files

Start with [01_basics/first_model.py](01_basics/first_model.py). **This was the first Python file created in this section and is the starting point for learning or revisiting the examples.** It belongs to `01_basics`, the first folder. Follow the documented lesson order as more files are added, even if the editor sorts them differently.

| File | Lesson and purpose |
| --- | --- |
| [01_basics/first_model.py](01_basics/first_model.py) | Video 141, **Why Pydantic is important**: define a user model, unpack input data, and observe validation of an invalid integer. |
| [01_basics/product_model.py](01_basics/product_model.py) | Continue with a product model: required fields, the `in_stock=True` default, and errors for missing `id` and `price`. |
| [01_basics/field_example.py](01_basics/field_example.py) | Continue with `Cart` and `BlogPost`: typed collections, optional values, dictionary unpacking, and printing a validated cart. |
| [01_basics/employee_model.py](01_basics/employee_model.py) | Continue with `Field` length limits, salary bounds, defaults, and JSON Schema examples. The original code is preserved below. |
| [01_basics/field_validation.py](01_basics/field_validation.py) | Custom username and password-matching validators, successful inputs, and caught validation errors with terminal output. Original code is preserved below. |
| [01_basics/computed_property.py](01_basics/computed_property.py) | Calculated product and booking totals with `@property`, `@computed_field`, and `model_dump()`. |
| [01_basics/advance_validators.py](01_basics/advance_validators.py) | Reuse a validator across fields, normalize email text, parse dollar-prefixed prices, and validate date order. Original code is preserved below. |
| [01_basics/nested_model.py](01_basics/nested_model.py) | Nest an `Address` inside `User`, pass model instances or dictionaries, and access nested attributes. |
| [01_basics/self_reference.py](01_basics/self_reference.py) | Recursive comments and replies, forward references, `model_rebuild()`, and formatted JSON output. |
| [01_basics/advance_nested_model.py](01_basics/advance_nested_model.py) | Optional employee/company data, text-or-image article sections, and multi-level organization addresses with a JSON demo. |
| [02_serialization/serial.py](02_serialization/serial.py) | Python model representation, dictionary/JSON serialization, and JSON-only date formatting. See the [serialization guide](02_serialization/README.md) for the original source reference. |

The table records the examples covered in this completed section. Video-progress notes remain in `documentation.txt`, maintained by the repository owner.

## Installation and running

Pydantic is a third-party package. Install it in the Python environment used to run the course:

```powershell
python -m pip install pydantic
python "14_pydantic/01_basics/first_model.py"
python "14_pydantic/01_basics/product_model.py"
python "14_pydantic/01_basics/field_example.py"
python "14_pydantic/01_basics/employee_model.py"
python "14_pydantic/01_basics/field_validation.py"
python "14_pydantic/01_basics/computed_property.py"
python "14_pydantic/01_basics/advance_validators.py"
python "14_pydantic/01_basics/nested_model.py"
python "14_pydantic/01_basics/self_reference.py"
python "14_pydantic/01_basics/advance_nested_model.py"
python "14_pydantic/02_serialization/serial.py"
```

The missing-package fix was verified with Python 3.15 and Pydantic 2.14.4. Opening the file and pressing **Ctrl + S** also uses the existing Python Run on Save configuration.

If Pylance still reports an unresolved import, use **Python: Select Interpreter** to select the same environment used for installation. Compare it with `python -c "import sys; print(sys.executable)"` in the terminal. Reload the VS Code window if needed.

Run the scripts separately. The current user example demonstrates an invalid ID; the product example demonstrates missing required fields. Their validation errors are explained below. The field example successfully creates and prints a cart. The employee example creates a valid employee and prints its fields, default department, and skills. The custom-validator example prints successful cases and catches its intentionally invalid inputs to show concise error messages. None of these scripts creates files or needs a browser or network connection after installation.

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

## Employee model: field constraints and schema metadata

Continue with [01_basics/employee_model.py](01_basics/employee_model.py), the fourth example in `01_basics`.

The working version follows **Hardik's comment on Udemy lecture 145**, supplied by the repository owner. It defines these fields:

| Field | Rule |
| --- | --- |
| `id` | Required integer. |
| `name` | Required string, 3–50 characters. |
| `department` | A string or `None`; defaults to `"No Department Allocated"`. |
| `primary_skills` | Required list of strings with 4–7 items. |
| `skill_set_proficiency` | Required dictionary of string keys and integer values with 4–7 entries. |
| `salary` | Required float between 10,000 and 100,000,000, inclusive. |

`min_length` and `max_length` constrain the length of strings or collections. `ge` and `le` set inclusive numeric bounds. `Field(...)` explicitly marks a required field; `skill_set_proficiency` is also required because its `Field()` has no default.

`description` and `json_schema_extra={"example": ...}` describe fields in generated JSON Schema. Example values are metadata, not defaults or automatically created employee data.

The runnable example creates a valid `Employee` named `Kerim`, with four skills, four proficiency entries, and a salary of `50_000`. It omits `department` to demonstrate the default. It prints the complete model, the default department, and the skills list. The example runs under `if __name__ == "__main__":`, so importing the model does not execute the demo. It creates no files and needs no new package beyond Pydantic.

### Original code retained as a reference

The owner obtained the following version from the course's GitHub files. It is archived here exactly as it was before replacing the working module:

```python
from typing import Optional
from pydantic import BaseModel, Field
import re


class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        examples="Hitesh Choudhary",
    )
    department: Optional[str] = "General"
    salary: float = Field(..., ge=10000)


class User(BaseModel):
    email: str = Field(..., regex=r"")
    phone: str = Field(..., regex=r"")
    age: int = Field(
        ...,
        ge=0,
        le=150,
        description="Age in years",
    )
    discount: float = Field(..., ge=0, le=100, description="Discount percentage")
```

The original `User` definition uses `regex=`, which was removed from `Field` in Pydantic v2; the replacement keyword is `pattern=`. Empty patterns would not validate actual email or phone formats. The working file now contains the supplied `Employee` version, while the earlier `User` example remains in this reference.

The original `examples="Hitesh Choudhary"` passes a string where the documented `examples` argument expects a list. The comment's version instead stores an `example` through `json_schema_extra`. The `examples` parameter itself is still supported.

## Custom field and model validators

Continue with [01_basics/field_validation.py](01_basics/field_validation.py), after the employee model.

- `User` validates `username` with `@field_validator("username")`. The explicitly declared class method receives the field value as `v`, rejects strings shorter than four characters, and returns an accepted value.
- `SignupData` validates the relationship between `password` and `confirm_password` with `@model_validator(mode="after")`. This runs after the fields have been validated, receives the model instance as `self`, and returns that instance if the passwords match.
- A raised `ValueError` becomes part of Pydantic's `ValidationError` when model construction fails.

The original after-model validator used `cls, values`. Pydantic 2.12 deprecated this class-method form for `mode="after"`; it should be an instance method. The working code now uses `self.password`, `self.confirm_password`, and `return self`. The error message was also corrected to `Passwords do not match`.

The runnable demo creates and prints `User(username="Kerim")`, confirms matching signup passwords, and then tries a short username and mismatched passwords. The invalid cases are caught as `ValidationError` and printed as concise messages, so the demonstration finishes without an unhandled traceback. The demo is inside `if __name__ == "__main__":`, so importing the models does not run it.

### Demo output and error handling

Running `field_validation.py` directly, or saving it with the configured Run on Save extension, displays:

```text
Valid user: username='Kerim'
Matching passwords: validation passed
Username validation failed: Value error, Username must be at least 4 characters
Password validation failed: Value error, Passwords do not match
```

The first two lines show successful model creation. The last two show intentionally invalid inputs, handled by separate `try`/`except ValidationError` blocks. These messages are expected demonstration results, and the program finishes normally.

`error.errors()` returns structured error details. `[0]["msg"]` selects the first error's message for a concise terminal display instead of printing the full traceback. This does not disable validation or create a valid model from the rejected input.

### Original validator code

The following code is preserved as it appeared before the compatibility fix:

```python
from pydantic import BaseModel, field_validator, model_validator


class User(BaseModel):
    username: str

    @field_validator("username")
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters")
        return v


class SignupData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def password_match(cls, values):
        if values.password != values.confirm_password:
            raise ValueError("Password do not match")
        return values
```

## Computed properties and model serialization

Continue with [01_basics/computed_property.py](01_basics/computed_property.py), after the custom-validator example.

The file defines two calculated properties:

| Model | Input fields used | Computed property |
| --- | --- | --- |
| `Product` | `price` and `quantity` | `total_price = price * quantity`. |
| `Booking` | `nights` and `rate_per_night` | `total_amount = nights * rate_per_night`. |

`@property` makes the method accessible as an attribute, such as `booking.total_amount`, without calling it with parentheses. `@computed_field` includes that property in Pydantic serialization, including `model_dump()`.

The booking's `nights` field is required and constrained by `Field(..., ge=1)`. The supplied example creates a booking for three nights at 100.0 per night. Its total is computed rather than supplied as an input field.

The two print statements display:

```text
300.0
{'user_id': 123, 'room_id': 456, 'nights': 3, 'rate_per_night': 100.0, 'total_amount': 300.0}
```

`model_dump()` returns a Python dictionary, including the computed `total_amount`; it does not write a file. The `Product` class is defined but is not instantiated or printed in this script.

An ordinary property recalculates its result when accessed; the current code does not cache these values. No additional package beyond Pydantic is required.

## Advanced validators: reuse, normalization, and before/after modes

Continue with [01_basics/advance_validators.py](01_basics/advance_validators.py), after `computed_property.py`.

| Model | What the validator does |
| --- | --- |
| `Person` | Uses one field validator for both names and rejects values for which `str.istitle()` is false. |
| `User` | Lowercases and trims the email string. This normalizes text; it does not check email-address format. |
| `Product` | Uses `mode="before"` to remove dollar signs from string input and convert it to a number before normal validation of `price: float`. Numeric input is passed through. |
| `DateRange` | Uses an after-model instance method to require `end_date` to be strictly later than `start_date`. |

The field validators explicitly use `@classmethod` and return their accepted or transformed values. The after-model validator uses `self` and returns the validated model instance.

### Local compatibility fixes and runnable demo

The original `cls, values` after-model validator produced a Pydantic 2.12+ deprecation warning. It now uses `self`. The original `price: str` conflicted with the before validator's float result; the field is now `price: float`. Name-validation spelling was also corrected.

Running the file creates four valid examples under the main guard and prints:

```text
Person: first_name='Kerim' last_name='Imamovic'
Normalized email: kerim@example.com
Parsed price: 4.44
Valid date range: 2026-12-01 00:00:00 to 2026-12-02 00:00:00
```

Invalid name casing, unparseable prices, and equal or reversed date ranges raise `ValidationError`. The demo uses valid inputs; it does not catch intentionally invalid cases like the earlier `field_validation.py` demo. No new packages or output files are needed.

### Original advanced-validator code

The repository owner obtained this version from the course's GitHub files. It is retained here as it appeared before the local fixes:

```python
from pydantic import BaseModel, field_validator, model_validator
from datetime import datetime


class Person(BaseModel):
    first_name: str
    last_name: str

    @field_validator("first_name", "last_name")
    def names_must_be_capitalize(cls, v):
        if not v.istitle():
            raise ValueError("Names must be capitalized")
        return v


class User(BaseModel):
    email: str

    @field_validator("email")
    def normalize_email(cls, v):
        return v.lower().strip()


class Product(BaseModel):
    price: str  # $4.44

    @field_validator("price", mode="before")
    def parse_price(cls, v):
        if isinstance(v, str):
            return float(v.replace("$", ""))
        return v


class DateRange(BaseModel):
    start_date: datetime
    end_date: datetime

    @model_validator(mode="after")
    def validate_date_range(cls, values):
        if values.start_date >= values.end_date:
            raise ValueError("end_date must be after start_date")
        return values
```

## Nested models: a user with an address

Continue with [01_basics/nested_model.py](01_basics/nested_model.py), after `advance_validators.py`.

`Address` contains the required string fields `street`, `city`, and `postal_code`. `User` contains `id: int`, `name: str`, and `address: Address`, so the address is a nested model rather than an unstructured dictionary.

The script demonstrates two ways to supply the address:

1. Create an `Address` instance for Jaipur and pass it to `User(address=address, ...)`.
2. Put an address dictionary inside `user_data` and call `User(**user_data)`. Pydantic constructs and validates the nested `Address` from that dictionary.

The second assignment to `user` replaces the earlier value of that variable. Therefore, the final `print(user)` displays the user whose address is in Paris:

```text
id=1 name='Hitesh' address=Address(street='321 something', city='Paris', postal_code='20002')
```

Nested values can then be accessed as attributes:

```python
user.address.city  # "Paris"
```

Required fields inside the address dictionary are validated too; missing required address data causes a `ValidationError` during user construction. The existing `Address` instance is also an accepted input for the nested field.

The imported `List` and `Optional` are currently unused. This example creates no files and needs no new package beyond Pydantic.

## Self-referencing models: comments and replies

Continue with [01_basics/self_reference.py](01_basics/self_reference.py), after `nested_model.py`.

`Comment` has a required integer `id`, required string `content`, and `replies: Optional[List["Comment"]] = None`. The replies may contain more instances of the same model, making this a recursive structure. Omitting replies uses the default `None`.

The quoted `"Comment"` is a forward reference: it names the class while that class is still being defined. `Comment.model_rebuild()` explicitly asks Pydantic to rebuild its schema and resolve type references. Pydantic can often resolve a simple self-reference automatically, so an explicit rebuild is not always necessary; the tutorial call is retained.

The supplied data forms this tree:

```text
Comment 1: First comment
├── Comment 2: reply 1
└── Comment 3: reply 2
    └── Comment 4: nested reply
```

Pydantic validates each nested comment against the same model. Comments 2 and 4 use `None` for their replies, while comments 1 and 3 contain lists of further comments.

The final `print(comment.model_dump_json(indent=2))` displays the whole tree as JSON text, using two-space indentation. Python `None` becomes JSON `null`. This differs from `model_dump()`, which returns a Python dictionary.

Originally the file created the comment without displaying it. The added print makes the result visible in the terminal; it does not save a JSON file. The example needs no new package beyond Pydantic.

## Advanced nesting: optional models, unions, and organizations

Continue with [01_basics/advance_nested_model.py](01_basics/advance_nested_model.py), after `self_reference.py`.

This file defines three groups of related models:

| Group | Structure and purpose |
| --- | --- |
| Employee and company | An employee can have a company, and that company can have an address. Both optional fields default to `None`. |
| Article sections | `List[Union[TextContent, ImageContent]]` accepts a list containing text sections, image sections, or both. Each item is validated against an accepted model. |
| Organization locations | An organization contains a headquarters address and a list of branch addresses. Each address includes a city, state, and country model. |

### Runnable organization example

The main-guarded demo creates a country, state, city, and address, then uses them to build `Example Company`. Its structure is:

```text
Organization: Example Company
├── head_quarter
│   ├── street: Example Street 1
│   ├── city: Sarajevo
│   │   └── state: Sarajevo Canton
│   │       └── country: Bosnia and Herzegovina (BA)
│   └── postal_code: 71000
└── branches: []
```

`print(organization.model_dump_json(indent=2))` displays this data as formatted JSON in the terminal. For example, `organization.head_quarter.city.name` is `"Sarajevo"`. The other model groups are defined but do not have runnable examples in this file. No JSON file is saved, and no new packages are needed.

### Details preserved from the tutorial

- The file defines `Address` twice. The first has `city: str` and is used by `Company`. The later definition has `city: City` and is used by `Organization`. It replaces the name `Address` in the module, but does not change the already resolved field type stored in `Company`. Distinct class names would make this easier to follow; the current definitions are retained.
- `TextContent.type` defaults to `"text"`, and `ImageContent.type` defaults to `"Image"`. These are ordinary string defaults, not restrictions to those exact values or a configured discriminator.
- `branches: List[Address] = []` gives the demo an empty branch list. Pydantic copies this mutable default for each model instance. `Field(default_factory=list)` is an explicit alternative, but the current tutorial field is retained.
- These models validate the described structure and types. The sample's JSON display is just a way to inspect data, not a database or API server.

## Serialization examples

After the basics, continue with [02_serialization/serial.py](02_serialization/serial.py). It prints a user model, a Python dictionary, and JSON text, using a field serializer to customize the JSON date while retaining a datetime in the dictionary. No file is generated. The [serialization README](02_serialization/README.md) explains the behavior and preserves the original `json_encoders` version.

## Model design tips

These notes summarize the three best-practice slides from the Udemy lesson supplied by the repository owner, with clarifications for Pydantic v2. Use them as a checklist when returning to the examples or designing new models.

### Organize models from simple to complex

- **Define leaf models first.** Start with models that do not depend on other models, such as `Country`.
- **Build upward.** Compose related objects in dependency order, for example `Country → State → City → Address → Organization`.
- **Use clear, distinct names.** Make relationships obvious. Different structures deserve different names, such as `CompanyAddress` and `OrganizationAddress`, rather than redefining `Address` in the same module.
- **Group related models.** Keep models for the same feature together. Split them into logical modules when the project grows, while keeping the learning examples easy to follow.

### Represent relationships and business rules

- **Model the actual domain.** Use nested objects when their details belong together, such as an organization and its headquarters address.
- **Use optional relationships deliberately.** `company: Optional[Company] = None` accepts either a company or `None` and allows omission. In Pydantic v2, `Optional[Company]` without a default still requires the field to be supplied.
- **Use unions for real alternatives.** An article can contain `TextContent` or `ImageContent`. If an explicit type label should determine which model is selected, consider discriminated unions rather than relying on ordinary string defaults.
- **Validate business rules.** Use field validators for individual values and an after-model instance validator for relationships such as `end_date > start_date`. Return the accepted value or model instance.

### Keep performance and data size reasonable

- **Keep nesting purposeful and measure first.** More nested objects and larger inputs can add validation and serialization work. Profile representative data before introducing optimizations.
- **Bound large collections.** Consider pagination or fetching a subset when an API could return thousands of related objects. Pagination belongs in the API/application design; declaring a Pydantic list does not provide it.
- **Distinguish recursion from cycles.** A recursive `Comment` model with a finite reply tree is valid. Actual circular input references can cause validation or serialization errors. Use identifiers instead of embedding complete objects repeatedly when that better represents the relationship.
- **Load expensive details when needed.** Plan lazy fetching or optional calculations in the application/data-access layer. Pydantic model declarations do not automatically provide database lazy loading.

For details, see the official [cyclic-reference guidance](https://docs.pydantic.dev/latest/concepts/forward_annotations/#cyclic-references) and [performance tips](https://docs.pydantic.dev/latest/concepts/performance/). These are gradual design considerations, not a requirement to optimize every small tutorial example.

## Useful links and package source

- [Pydantic documentation](https://docs.pydantic.dev/latest/): official overview and guides.
- [Performance tips](https://docs.pydantic.dev/latest/concepts/performance/): official guidance to consult after measuring a real performance concern.
- [Unions](https://docs.pydantic.dev/latest/concepts/unions/): accepting alternative model types, as used for article sections.
- [Mutable defaults](https://docs.pydantic.dev/latest/concepts/fields/#mutable-default-values): Pydantic's copying behavior and the `default_factory` alternative.
- [Forward annotations and recursive models](https://docs.pydantic.dev/latest/concepts/forward_annotations/): self-references such as the comment replies in `self_reference.py`.
- [Computed fields](https://docs.pydantic.dev/latest/concepts/fields/#the-computed_field-decorator): including calculated properties in serialized model data.
- [Serialization](https://docs.pydantic.dev/latest/concepts/serialization/): converting models to dictionaries with `model_dump()`.
- [Field validators](https://docs.pydantic.dev/latest/concepts/validators/#field-validators): validating a single field and returning its accepted value.
- [Model validators](https://docs.pydantic.dev/latest/concepts/validators/#model-validators): validating a model instance after field validation.
- [Pydantic installation](https://docs.pydantic.dev/latest/install/): installing the package in a Python environment.
- [Models](https://docs.pydantic.dev/latest/concepts/models/): `BaseModel`, fields, model creation, and validation.
- [Nested models](https://docs.pydantic.dev/latest/concepts/models/#nested-models): using a model as a field type and constructing nested objects from dictionaries.
- [Field constraints and metadata](https://docs.pydantic.dev/latest/concepts/fields/): length limits, numeric bounds, and schema metadata used by the employee model.
- [Field defaults](https://docs.pydantic.dev/latest/concepts/fields/#default-values): defaults such as `in_stock=True` and `image_url=None`, and how they differ from optional type annotations.
- [Unpacking argument lists](https://docs.python.org/3/tutorial/controlflow.html#unpacking-argument-lists): passing dictionary entries as keyword arguments with `**`.
- [Missing-field validation errors](https://docs.pydantic.dev/latest/errors/validation_errors/#missing): errors raised for required data absent from an input.
- [Pydantic — GitHub](https://github.com/pydantic/pydantic): official source repository.

## Final activity: Role Play 4 and course completion

The final course activity is **Role Play 4: Design Validation for a Python Application**, a discussion with Nina, the Senior Python Engineer.

The discussion covered:

- Validation requirements at application boundaries for customer and order data.
- Field types, constraints, required values, defaults, and optional relationships.
- Field validators for individual values and model validators for cross-field business rules.
- Nested customer, address, order, and item models.
- A maintainable strategy with consistent error reports, deliberate serialization, and tests.

**Course complete. This is the end of the course: there is no next lecture or section after this activity.**

For future readers and AI tools, treat the recorded course curriculum as finished. Further repository work is review, maintenance, or personal practice requested by the owner; do not assume another course lesson or create a new section automatically.
