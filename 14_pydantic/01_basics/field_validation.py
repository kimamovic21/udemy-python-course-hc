from pydantic import BaseModel, ValidationError, field_validator, model_validator


class User(BaseModel):
    username: str

    @field_validator("username")
    @classmethod
    def username_length(cls, v):
        if len(v) < 4:
            raise ValueError("Username must be at least 4 characters")
        return v


class SignupData(BaseModel):
    password: str
    confirm_password: str

    @model_validator(mode="after")
    def password_match(self):
        if self.password != self.confirm_password:
            raise ValueError("Passwords do not match")
        return self


if __name__ == "__main__":
    user = User(username="Kerim")
    print("Valid user:", user)

    signup = SignupData(password="example123", confirm_password="example123")
    print("Matching passwords: validation passed")

    try:
        User(username="abc")
    except ValidationError as error:
        print("Username validation failed:", error.errors()[0]["msg"])

    try:
        SignupData(password="example123", confirm_password="different123")
    except ValidationError as error:
        print("Password validation failed:", error.errors()[0]["msg"])
