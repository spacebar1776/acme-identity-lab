import requests
from fastapi import FastAPI

app = FastAPI(
    title="Acme IGA",
    description="A simulated Identity Governance and Administration system.",
    version="1.0.0"
)

# The HRIS is our authoritative employee data source.
HRIS_URL = "http://127.0.0.1:8001"
# URL for the Expense Business App
EXPENSE_URL = "http://127.0.0.1:8000"

ACCESS_POLICIES = {
    "Engineering": "Employee",
    "Finance": "Finance Approver",
    "HR": "HR Employee",
    "IT": "IT Administrator"
}
# Simulated current access in Acme Expense.
# These represent the roles employees had before Sarah's transfer.

CURRENT_ACCESS = {
    "AC1001": "Employee",
    "AC1002": "Finance Approver",
    "AC1003": "HR Employee",
    "AC1004": "IT Administrator"
}

@app.get("/")
def home():
    return {
        "system": "Acme IGA",
        "description": "Identity governance and access management",
        "status": "running"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/identities")
def get_identities():
    response = requests.get(f"{HRIS_URL}/employees")
    response.raise_for_status()

    return response.json()


@app.get("/identities/{employee_id}")
def get_identity(employee_id: str):
    response = requests.get(
        f"{HRIS_URL}/employees/{employee_id}"
    )
    response.raise_for_status()

    return response.json()

@app.get("/evaluate/{employee_id}")
def evaluate_access(employee_id: str):
    response = requests.get(
        f"{HRIS_URL}/employees/{employee_id}"
    )
    response.raise_for_status()

    employee = response.json()

    department = employee["department"]

    application_role = ACCESS_POLICIES.get(department)

    if application_role is None:
        return {
            "employee_id": employee_id,
            "department": department,
            "access_status": "Needs review",
            "reason": "No access policy found for this department."
        }

    return {
        "employee_id": employee_id,
        "employee_name": (
            employee["first_name"] + " " + employee["last_name"]
        ),
        "department": department,
        "application": "Acme Expense",
        "assigned_role": application_role,
        "access_status": "Policy matched"
    }

@app.get("/changes/{employee_id}")
def detect_access_changes(employee_id: str):
    response = requests.get(
        f"{HRIS_URL}/employees/{employee_id}"
    )
    response.raise_for_status()

    employee = response.json()

    current_role = CURRENT_ACCESS.get(employee_id)

    desired_role = ACCESS_POLICIES.get(
        employee["department"]
    )

    if current_role is None:
        return {
            "employee_id": employee_id,
            "status": "Needs review",
            "reason": "No existing application access found."
        }

    if desired_role is None:
        return {
            "employee_id": employee_id,
            "status": "Needs review",
            "reason": "No access policy exists for this department."
        }

    changes = []

    if current_role != desired_role:
        changes.append({
            "action": "Remove",
            "role": current_role
        })

        changes.append({
            "action": "Add",
            "role": desired_role
        })

    return {
        "employee_id": employee_id,
        "employee_name": (
            employee["first_name"] + " " + employee["last_name"]
        ),
        "current_access": current_role,
        "required_access": desired_role,
        "changes_required": changes,
        "status": (
            "Access change required"
            if changes
            else "No changes required"
        )
    }

@app.post("/provision/{employee_id}")
def provision_access(employee_id: str):
    response = requests.get(
        f"{HRIS_URL}/employees/{employee_id}"
    )
    response.raise_for_status()
    
    employee = response.json()

    if employee["employment_status"] == "Active":
        department_name = employee["department"]
        if department_name in ACCESS_POLICIES:
            iga_role = ACCESS_POLICIES.get(department_name)

            response2 = requests.get(
                f"{EXPENSE_URL}/api/accounts/{employee_id}"
            )

            response2.raise_for_status()

            expense_employee = response2.json()
            expense_role = expense_employee["role"]

            if expense_role == iga_role:
                return { 
                    "employee": employee_id,
                    "department": department_name,
                    "department role": iga_role, 
                    "expense role": expense_role,
                    "action": "no change necessary"
                }

            else:
                payload = {
                    "employee_id": employee_id,
                    "role": iga_role
                }
                response3 = requests.put(
                    f"{EXPENSE_URL}/api/accounts/{employee_id}/role", json=payload
                )
                response3.raise_for_status()
                update_results = response3.json()

                #check role in expense app again
                response = requests.get(
                        f"{EXPENSE_URL}/api/accounts/{employee_id}"
                    )
                response.raise_for_status()
                expense_users = response.json()
                if expense_users["role"] == iga_role:
                    CURRENT_ACCESS[employee_id] = iga_role

                    return CURRENT_ACCESS, update_results
                else:
                    return { 
                        "results": "update failed please see admin",
                        "Iga role": iga_role, 
                        "expense role": expense_users["role"]
                    }

        else:
            return {
                "warning": "Unable to provision. Department has no access policy. Needs review.",
                "employee": employee_id, 
                "department": department_name
            }
    else: 
        return {
            "employee": employee_id,
            "employment status": employee["employment_status"],
            "warning": "Unable to provision, employee status is inactive."

        }
    