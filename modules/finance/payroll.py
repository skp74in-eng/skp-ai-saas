import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PayrollSystem:

    def __init__(self):

        self.employees = []

    def add_employee(
        self,
        employee_id: str,
        name: str,
        salary: float,
        department: str
    ):

        employee = {
            "employee_id": employee_id,
            "name": name,
            "salary": salary,
            "department": department,
            "created_at": datetime.utcnow().isoformat()
        }

        self.employees.append(employee)

        logger.info(f"Employee added: {name}")

        return employee

    def process_salary(
        self,
        employee_id: str,
        bonus: float = 0,
        deduction: float = 0
    ):

        for employee in self.employees:

            if employee["employee_id"] == employee_id:

                final_salary = (
                    employee["salary"]
                    + bonus
                    - deduction
                )

                return {
                    "employee": employee["name"],
                    "salary": employee["salary"],
                    "bonus": bonus,
                    "deduction": deduction,
                    "final_salary": final_salary
                }

        return {
            "success": False,
            "error": "Employee not found"
        }

    def get_employees(self):

        return self.employees