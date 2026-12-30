
Setup

Microsoft Entra ID Environment

Used an existing Microsoft Entra ID tenant to avoid incurring additional Azure costs.

Created four test users representing the following departments: IT, Engineering, HR, and Finance.

Created four security groups to represent departmental access:

ACME-Engineering

ACME-IT-Admins

ACME-HR

ACME-Finance

Added each test user to their corresponding security group.

Access Management Approach

Group membership will serve as the foundation for role-based access control (RBAC) in the Acme Expense Management application. The application will use group assignments to determine each user's appropriate access and permissions.