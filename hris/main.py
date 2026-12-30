from fastapi import FastAPI

app = FastAPI(
    title="Acme HRIS",
    description="A simulated HR system for Acme Corporation.",
    version="1.0.0"
)

# Initial employee records.
# In this simulation, the HRIS is the authoritative source
# for employee information.

employees = [
    {
        "employee_id": "AC1001",
        "first_name": "John",
        "last_name": "Smith",
        "department": "Engineering",
        "job_title": "Software Engineer",
        "manager": "Jennifer Davis",
        "employment_status": "Active"
    },
    {
        "employee_id": "AC1002",
        "first_name": "Sarah",
        "last_name": "Johnson",
        "department": "Engineering",
        "job_title": "Software Engineer",
        "manager": "Jennifer Davis",
        "employment_status": "Active"
    },
    {
        "employee_id": "AC1003",
        "first_name": "Michael",
        "last_name": "Brown",
        "department": "HR",
        "job_title": "HR Specialist",
        "manager": "Jennifer Davis",
        "employment_status": "Active"
    },
    {
        "employee_id": "AC1004",
        "first_name": "David",
        "last_name": "Wilson",
        "department": "IT",
        "job_title": "IT Administrator",
        "manager": "Jennifer Davis",
        "employment_status": "Active"
    }
]


@app.get("/")
def home():
    return {
        "system": "Acme HRIS",
        "description": "Employee information and lifecycle management",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/employees")
def get_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: str):
    for employee in employees:
        if employee["employee_id"] == employee_id:
            return employee

    return {"error": "Employee not found"}