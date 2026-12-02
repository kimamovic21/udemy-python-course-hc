from datetime import datetime

from pydantic import BaseModel, field_validator, model_validator


class Person(BaseModel):
    first_name: str
    last_name: str

    @field_validator("first_name", "last_name")
    @classmethod
    def names_must_be_capitalized(cls, v):
        if not v.istitle():
            raise ValueError("Names must be capitalized")
        return v


class User(BaseModel):
    email: str

    @field_validator("email")
    @classmethod
    def normalize_email(cls, v):
        return v.lower().strip()


class Product(BaseModel):
    price: float  # Accept input such as "$4.44" through the before validator.

    @field_validator("price", mode="before")
    @classmethod
    def parse_price(cls, v):
        if isinstance(v, str):
            return float(v.replace("$", ""))
        return v


class DateRange(BaseModel):
    start_date: datetime
    end_date: datetime

    @model_validator(mode="after")
    def validate_date_range(self):
        if self.start_date >= self.end_date:
            raise ValueError("end_date must be after start_date")
        return self


if __name__ == "__main__":
    person = Person(first_name="Kerim", last_name="Imamovic")
    print("Person:", person)

    user = User(email=" KERIM@EXAMPLE.COM ")
    print("Normalized email:", user.email)

    product = Product(price="$4.44")
    print("Parsed price:", product.price)

    date_range = DateRange(
        start_date=datetime(2026, 12, 1),
        end_date=datetime(2026, 12, 2),
    )
    print("Valid date range:", date_range.start_date, "to", date_range.end_date)
