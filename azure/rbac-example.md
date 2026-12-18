# Azure RBAC example (learning reference)

Azure RBAC controls who can perform which actions on which Azure resources. Prefer least privilege and assign roles at the narrowest practical scope.

Example: grant a user or service principal the built-in **Reader** role on a resource group:
```bash
az role assignment create \
  --assignee <user-or-service-principal-object-id> \
  --role Reader \
  --scope /subscriptions/<subscription-id>/resourceGroups/<resource-group>
```

For an AKS operator who must manage workloads, evaluate the AKS-specific built-in roles and Kubernetes authorization model rather than granting broad Owner or Contributor access. Confirm the required permissions with your cloud administrator. Do not commit real tenant IDs, subscription IDs, credentials, or secrets.
