from pydantic import BaseModel, Field
from fastapi import FastAPI
from typing import Any




app = FastAPI(
    title="ACME Expense", 
    description="A simulated expense management business application",
    version="1.0.0"
)
# Simulated application accounts and their current roles.
application_users = {
    "AC1001": {
        "employee_id": "AC1001",
        "name": "John Smith",
        "role": "Employee",
        "status": "Active"
    },
    "AC1002": {
        "employee_id": "AC1002",
        "name": "Sarah Johnson",
        "role": "Finance Approver",
        "status": "Active"
    },
    "AC1003": {
        "employee_id": "AC1003",
        "name": "Michael Brown",
        "role": "HR Employee",
        "status": "Active"
    },
    "AC1004": {
        "employee_id": "AC1004",
        "name": "David Wilson",
        "role": "IT Administrator",
        "status": "Active"
    }
}


class AccessUpdate(BaseModel):
    employee_id: str
    role: str

class ScimName(BaseModel):
    givenName: str 
    familyName: str

class ScimUser(BaseModel):
    schemas: list[str]
    externalId: str
    userName: str
    name: ScimName
    roles: list[str] | None = None
    active: bool

class ScimOperations(BaseModel):
    op: str
    path: str
    value: Any

class ScimRolePatch(BaseModel):
    schemas: list[str]
    operations: list[ScimOperations] = Field(alias="Operations")



@app.get("/api/accounts")
def get_application_accounts():
    return list(application_users.values())


@app.get("/api/accounts/{employee_id}")
def get_application_account(employee_id: str):
    account = application_users.get(employee_id)

    if account is None:
        return {"error": "Account not found"}

    return account


@app.put("/api/accounts/{employee_id}/role")
def update_application_role(
    employee_id: str,
    update: AccessUpdate
):
    account = application_users.get(employee_id)

    if account is None:
        return {"error": "Account not found"}

    if update.employee_id != employee_id:
        return {"error": "Employee ID mismatch"}

    account["role"] = update.role

    return {
        "message": "Application role updated",
        "account": account
    }

@app.patch("/scim/v2/Users/{employee_id}")
def scim_patch(employee_id: str, patch_role: ScimRolePatch):
    account = application_users.get(employee_id)

    if account is None:
        return{"error": "Account not found"}

    op = patch_role.operations[0].op
    path = patch_role.operations[0].path
    value = patch_role.operations[0].value[0]

    if op == "Replace" and path == "roles":
        account["role"] = value

    return {
        "message": "application role updated", 
        "account": account, 
        "Employee role updated to": value
    }



        




