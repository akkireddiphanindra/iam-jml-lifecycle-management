# IAM JML Lifecycle Management
Demo project showing employee **Joiner, Mover and Leaver** lifecycle management with role-based provisioning and timely deprovisioning — the core of IAM/IGA operations in Saviynt / SailPoint.

## Features
- Joiner: create identity, assign birthright + role-based access
- Mover: role change removes old entitlements, adds new ones
- Leaver: disable account, revoke all access, audit trail
- SoD check before granting conflicting entitlements
- Sample data only, no real employee data

## Run
```bash
python3 jml.py
```
## Skills shown
IAM/IGA, Saviynt concepts, RBAC, provisioning, access governance, Python
