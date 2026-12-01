from pydantic import BaseModel, Field
from typing import List, Dict, Optional


class Employee(BaseModel):
    id: int
    name: str = Field(
        ...,
        min_length=3,
        max_length=50,
        description="Employee Name",
        json_schema_extra={"example": "Hitesh Choudhary"},
    )
    department: Optional[str] = "No Department Allocated"
    primary_skills: List[str] = Field(
        ...,
        min_length=4,
        max_length=7,
        description="Skills Of Employee",
        json_schema_extra={"example": ["Python", "Statistics", "ML", "SQL"]},
    )
    skill_set_proficiency: Dict[str, int] = Field(
        min_length=4,
        max_length=7,
        description="Skill Proficiency Of Employee",
    )
    salary: float = Field(
        ...,
        ge=10000,
        le=100000000,
        description="Employee Salary",
        json_schema_extra={"example": 10000000},
    )


if __name__ == "__main__":
    employee = Employee(
        id=1,
        name="Kerim",
        primary_skills=["Python", "Statistics", "ML", "SQL"],
        skill_set_proficiency={"Python": 5, "Statistics": 4, "ML": 3, "SQL": 4},
        salary=50_000,
    )

    print("Employee:", employee)
    print("Department (default):", employee.department)
    print("Skills:", employee.primary_skills)
