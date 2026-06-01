class AccessPolicies:
    async def load_policies(self):
        return {
            "policies_loaded": True
        }

access_policies = AccessPolicies()