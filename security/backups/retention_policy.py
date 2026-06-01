class RetentionPolicy:
    async def apply_policy(self):
        return {
            "policy_applied": True
        }

retention_policy = RetentionPolicy()