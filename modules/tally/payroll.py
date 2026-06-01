import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class PayrollManager:

    def __init__(self):

        self.employees = []

    def add_employee(
        self,
        employee_id: str,
        name: str,
        salary: float
    ):

        employee = {
            "employee_id": employee_id,
            "name": name,
            "salary": salary,
            "created_at": datetime.utcnow().isoformat()
        }

        self.employees.append(employee)

        logger.info(f"Employee added: {name}")

        return employee

    def calculate_salary(
        self,
        employee_id: str,
        bonus: float = 0,
        deduction: float = 0
    ):

        employee = next(
            (
                emp for emp in self.employees
                if emp["employee_id"] == employee_id
            ),
            None
        )

        if not employee:

            return {
                "success": False,
                "error": "Employee not found"
            }

        final_salary = (
            employee["salary"]
            + bonus
            - deduction
        )

        return {
            "employee": employee["name"],
            "final_salary": final_salary
        }

    def get_all_employees(self):

        return self.employees