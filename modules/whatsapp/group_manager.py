import logging

logger = logging.getLogger(__name__)


class WhatsAppGroupManager:

    def __init__(self):

        self.groups = {}

    async def create_group(
        self,
        group_name: str
    ):

        self.groups[group_name] = []

        logger.info(f"Group created: {group_name}")

        return {
            "success": True,
            "group": group_name
        }

    async def add_member(
        self,
        group_name: str,
        member: str
    ):

        if group_name not in self.groups:
            return {
                "success": False,
                "error": "Group not found"
            }

        self.groups[group_name].append(member)

        return {
            "success": True
        }

    async def remove_member(
        self,
        group_name: str,
        member: str
    ):

        if member in self.groups.get(group_name, []):
            self.groups[group_name].remove(member)

        return {
            "success": True
        }

    async def get_members(
        self,
        group_name: str
    ):

        return self.groups.get(group_name, [])