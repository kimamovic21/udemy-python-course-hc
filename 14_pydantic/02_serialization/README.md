# Serialization with Pydantic

Continue here after the examples in `01_basics`. Start with [serial.py](serial.py), the first file in this serialization folder.

[Pydantic overview](../README.md) · [Main project overview](../../README.md#folder-overview)

## Running the example

Use the existing Pydantic environment and run this command from the repository root:

```powershell
python "14_pydantic/02_serialization/serial.py"
```

Opening the file and pressing **Ctrl + S** also runs it through the configured Python Run on Save extension. No additional packages or network access are needed. The script displays data in the terminal; it does not save a dictionary or JSON file.

## What the code demonstrates

`Address` describes the nested address. `User` contains that address, basic user fields, a `createdAt: datetime`, and tags.

The supplied user overrides the default `is_active=True` with `False`, provides two tags, and uses a creation time of March 15, 2024 at 14:30. The string zip code `"009988"` retains its leading zeros.

| Expression | Result |
| --- | --- |
| `print(user)` | The model's Python representation, including the nested address and datetime. |
| `user.model_dump()` | A Python dictionary. The address becomes a nested dictionary, while `createdAt` remains a Python `datetime`. |
| `user.model_dump_json()` | JSON text. The date uses the configured display format, and boolean values follow JSON syntax. |

The `"=" * 30` lines separate these displays. The JSON output is:

```json
{"id":1,"name":"Hitesh","email":"h@hitesh.ai","is_active":false,"createdAt":"15-03-2024 14:30:00","address":{"street":"Something","city":"Jaipur","zip_code":"009988"},"tags":["premium","subscriber"]}
```

## Custom JSON date formatting

The working code replaces the deprecated `ConfigDict(json_encoders=...)` configuration with this method inside `User`:

```python
@field_serializer("createdAt", when_used="json")
def serialize_created_at(self, value: datetime) -> str:
    return value.strftime("%d-%m-%Y %H:%M:%S")
```

The method targets `createdAt`. `when_used="json"` applies the formatting in JSON serialization, so the ordinary Python-mode `model_dump()` keeps the datetime object. This preserves the demonstrated behavior of the original example.

The format uses day, month, four-digit year, hour, minute, and second. Serializing a value changes its output representation; this method does not replace the datetime stored on the model with a string.

The tutorial's other model definitions, input data, defaults, and print statements are retained.

## Original tutorial code

The following is the original `serial.py` before the local serializer update. It is kept as a reference and uses the now-deprecated `json_encoders` option:

```python
from pydantic import BaseModel, ConfigDict
from typing import List
from datetime import datetime


class Address(BaseModel):
    street: str
    city: str
    zip_code: str


class User(BaseModel):
    id: int
    name: str
    email: str
    is_active: bool = True
    createdAt: datetime
    address: Address
    tags: List[str] = []

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.strftime("%d-%m-%Y %H:%M:%S")}
    )


user = User(
    id=1,
    name="Hitesh",
    email="h@hitesh.ai",
    createdAt=datetime(
        2024,
        3,
        15,
        14,
        30,
    ),
    address=Address(street="Something", city="Jaipur", zip_code="009988"),
    is_active=False,
    tags=["premium", "subscriber"],
)

python_dict = user.model_dump()
print(user)
print("=" * 30)
print(python_dict)

json_str = user.model_dump_json()
print("=" * 30)
print(json_str)
```

## Useful links and package source

- [Pydantic serialization](https://docs.pydantic.dev/latest/concepts/serialization/): dictionaries, JSON output, and custom serializers.
- [Field serializers](https://docs.pydantic.dev/latest/concepts/serialization/#field-serializers): custom output for selected fields.
- [ConfigDict.json_encoders](https://docs.pydantic.dev/latest/api/config/#pydantic.config.ConfigDict.json_encoders): the deprecated configuration preserved in the original reference.
- [Pydantic — GitHub](https://github.com/pydantic/pydantic): official source repository.
