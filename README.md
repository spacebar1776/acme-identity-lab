# Acme Identity Governance Integration Lab

## Project Overview

This project is a hands-on identity governance and application provisioning lab built to explore how identity systems communicate with business applications and manage user access throughout the employee lifecycle.

The simulated environment uses Microsoft Entra ID as the identity provider and a Python-based expense management application called **Acme Expense** as the target application.

The project was developed in two phases:

1. **Custom REST API Integration:** Built a custom API workflow to retrieve employee information, evaluate employment status, and update application roles.
2. **SCIM 2.0 Integration:** Extended the Acme application with a SCIM PATCH endpoint to support standardized identity provisioning and role updates.

The goal was to understand the technical workflow behind identity provisioning, application integrations, attribute mapping, and access changes.

## Technology Stack

- Python
- FastAPI
- Pydantic
- REST APIs
- SCIM 2.0
- Microsoft Entra ID
- Git / GitHub
- VS Code

## Architecture Overview

The project simulates an identity governance workflow involving three primary systems:

| System | Responsibility |
|---|---|
| HRIS | Source of employee information and employment status |
| Microsoft Entra ID | Identity directory containing users, departments, and security groups |
| Acme Expense | Target business application that maintains user accounts and application roles |

The intended provisioning flow is:

1. Employee information originates in the HRIS.
2. Identity information and group membership are maintained in Entra ID.
3. An identity governance workflow determines what application access the employee should receive.
4. Provisioning instructions are sent to Acme Expense through an API.
5. Acme Expense updates the employee's application account and role.

**Note:** The environment simulates this architecture. The project does not currently implement a live Microsoft Graph connector or a production HRIS-to-Entra integration.

---

# Phase 1: Custom REST API Integration

## Objective

Build a custom API integration to understand how an identity governance platform can communicate with an application that does not have a prebuilt connector.

The objective was to simulate how an identity governance system retrieves employee information, evaluates access requirements, and communicates role changes to a target application.

## Entra ID Configuration

Used an existing Microsoft Entra ID tenant to avoid additional licensing costs.

Created four test identities representing different business departments:

| Employee | Department | Entra Security Group |
|---|---|---|
| John Smith | Engineering | ACME-Engineering |
| Sarah Johnson | Finance | ACME-Finance |
| Michael Brown | HR | ACME-HR |
| David Wilson | IT | ACME-IT-Admins |

Established group membership to represent how department and group assignments can be used to determine application access.

## Custom API Development

Built a simulated Acme Expense application using Python and FastAPI.

Implemented endpoints to:

- Retrieve all application accounts.
- Retrieve an individual application account by employee ID.
- Retrieve employee information from an HRIS API through a custom provisioning workflow.
- Evaluate employment status before proceeding with provisioning logic.
- Update an employee's application role through a custom REST API request.

### Custom API Endpoints

| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/api/accounts` | Retrieve all application accounts |
| GET | `/api/accounts/{employee_id}` | Retrieve an individual account |
| PUT | `/api/accounts/{employee_id}/role` | Update an employee's application role |
| POST | `/provision/{employee_id}` | Retrieve HRIS employee information and evaluate employment status |

### Key Concepts Learned

- How REST API methods such as GET, POST, and PUT support provisioning workflows.
- How API endpoints receive parameters and request bodies.
- How to retrieve and evaluate employee attributes.
- How to map identity information to application roles.
- How to update application account records.
- How employment status affects provisioning decisions.
- How to validate API behavior through requests and responses.

---

# Phase 2: SCIM 2.0 Integration

## Objective

Extend the Acme Expense application to support the System for Cross-domain Identity Management (SCIM) standard.

Unlike a custom API integration, SCIM provides a standardized protocol and resource model for exchanging identity information between identity providers and applications.

The goal was to understand how an application can expose SCIM endpoints to receive standardized provisioning instructions from an identity management system.

## SCIM Data Models

Used Pydantic models to define and validate incoming SCIM request data.

Developed models representing:

- SCIM user attributes.
- User names.
- SCIM PATCH operations.
- SCIM PATCH request bodies.

The PATCH request model accepts an `Operations` array containing instructions that identify:

- `op`: The requested operation.
- `path`: The attribute being modified.
- `value`: The new attribute value.

## SCIM PATCH Endpoint

Implemented a basic SCIM PATCH endpoint:

`PATCH /scim/v2/Users/{employee_id}`

The endpoint currently supports a simplified **Replace operation for the roles attribute**.

### Example Request

```json
{
  "schemas": [
    "urn:ietf:params:scim:api:messages:2.0:PatchOp"
  ],
  "Operations": [
    {
      "op": "Replace",
      "path": "roles",
      "value": ["HR Employee"]
    }
  ]
}
```

### Provisioning Workflow

When the endpoint receives a PATCH request:

1. FastAPI receives the incoming request.
2. Pydantic validates the request against the SCIM PATCH model.
3. The endpoint identifies the employee using the employee ID in the URL.
4. The endpoint retrieves the corresponding application account.
5. The SCIM operation, attribute path, and requested value are extracted.
6. The endpoint checks whether the request is a Replace operation targeting roles.
7. The incoming role value is mapped to the Acme application's internal role field.
8. The application account is updated and the response returns the updated account.

### Testing

Tested the PATCH endpoint using FastAPI's interactive Swagger documentation (`/docs`).

Verified that a successful PATCH request changed an existing employee's application role and that a subsequent GET request returned the updated account.

### Important Implementation Detail

SCIM represents the incoming `roles` value as a list, while the current Acme application stores a single role as a string.

The implementation therefore translates the incoming SCIM role value into the application's existing internal data structure.

This is a simplified implementation intended to demonstrate the SCIM request-processing workflow, not a fully SCIM-compliant production connector.

---

# Current Project Capabilities

| Capability | Status |
|---|---|
| Entra ID test users and security groups | Implemented |
| FastAPI application | Implemented |
| Retrieve application accounts | Implemented |
| Retrieve individual application accounts | Implemented |
| Custom HRIS provisioning workflow | Implemented |
| Custom application role update endpoint | Implemented |
| Pydantic request validation | Implemented |
| SCIM PATCH endpoint | Implemented |
| SCIM Replace operation for roles | Implemented |
| PATCH endpoint tested through Swagger | Implemented |
| Full SCIM operation support (Add, Remove, etc.) | Future enhancement |
| SCIM GET, POST, and DELETE endpoints | Future enhancement |
| Persistent application database | Future enhancement |
| Live Entra ID / Microsoft Graph integration | Future enhancement |
| Production authentication and authorization | Future enhancement |

## Key Takeaways

Through this project, I gained hands-on experience with:

- Identity lifecycle and application provisioning concepts.
- The relationship between HRIS platforms, identity providers, identity governance systems, and downstream applications.
- Custom REST API integrations and standardized SCIM integrations.
- Python API development using FastAPI.
- Request validation and data modeling with Pydantic.
- Attribute mapping and application role updates.
- Troubleshooting API requests and validating application behavior.

The project reinforced an important identity integration concept: an identity governance platform determines what access a user should have, while the target application must expose an integration mechanism that can receive and apply those access changes.

## Repository Structure

```text
acme-identity-lab/
│
├── app/
│   └── main.py
│
├── data/
│
├── docs/
│   └── day1-implementation-notes.md
│
├── scripts/
│
├── screenshots/
│
└── README.md
```

## Future Improvements

Planned enhancements include:

- Expand SCIM support to include Add and Remove operations.
- Implement additional SCIM user endpoints.
- Improve error handling and HTTP response codes.
- Add persistent storage for application accounts.
- Explore live identity provider integrations.
- Expand testing to include additional provisioning and lifecycle scenarios.

---

**Project Purpose:** Build practical understanding of identity governance integrations by developing, testing, and extending a simulated business application using custom REST APIs and SCIM 2.0.