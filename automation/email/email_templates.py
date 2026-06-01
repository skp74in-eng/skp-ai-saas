class EmailTemplates:
    def welcome_template(self, name: str):
        return f"Welcome {name}"

    def support_template(self, ticket_id: str):
        return f"Support Ticket #{ticket_id}"


email_templates = EmailTemplates()