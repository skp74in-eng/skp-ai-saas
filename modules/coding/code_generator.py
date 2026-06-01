import uuid
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class CodeGenerator:

    def __init__(self):

        self.generated_projects = []

    def generate_python_api(
        self,
        project_name: str
    ):

        code = f"""
from fastapi import FastAPI

app = FastAPI(
    title="{project_name}"
)

@app.get("/")
async def home():
    return {{"message": "Welcome to {project_name}"}}
"""

        project = {
            "id": str(uuid.uuid4()),
            "project_name": project_name,
            "language": "python",
            "framework": "fastapi",
            "generated_at": datetime.utcnow().isoformat(),
            "code": code
        }

        self.generated_projects.append(project)

        logger.info(f"API generated: {project_name}")

        return project

    def generate_react_component(
        self,
        component_name: str
    ):

        code = f"""
import React from "react";

const {component_name} = () => {{
    return (
        <div>
            <h1>{component_name}</h1>
        </div>
    );
}};

export default {component_name};
"""

        return {
            "component": component_name,
            "code": code
        }

    def list_generated_projects(self):

        return self.generated_projects