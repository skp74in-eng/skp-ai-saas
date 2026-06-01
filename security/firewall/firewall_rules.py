class FirewallRules:
    async def load_rules(self):
        return {
            "rules_loaded": True
        }

firewall_rules = FirewallRules()