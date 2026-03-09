# ai_core/pipeline.py

from ai_core.parsers.repo_parser import RepoParser
from ai_core.parsers.ast_parser import ASTParser
from ai_core.parsers.dependency_parser import DependencyParser

from ai_core.rag.retriever import Retriever

from ai_core.agents.review_agent import ReviewAgent
from ai_core.agents.architecture_agent import ArchitectureAgent
from ai_core.agents.documentation_agent import DocumentationAgent
from ai_core.agents.refactor_agent import RefactorAgent
from ai_core.agents.devops_agent import DevOpsAgent


class AIPipeline:

    def __init__(self, project_path: str):
        self.project_path = project_path

        # Parsers
        self.repo_parser = RepoParser(project_path)
        self.ast_parser = ASTParser()
        self.dependency_parser = DependencyParser()

        # RAG
        self.retriever = Retriever()

        # Agents
        self.review_agent = ReviewAgent()
        self.architecture_agent = ArchitectureAgent()
        self.documentation_agent = DocumentationAgent()
        self.refactor_agent = RefactorAgent()
        self.devops_agent = DevOpsAgent()

        # Internal state
        self.repo_files = {}
        self.dependencies = []
        self.structure_map = {}

    # -------------------------------------------------
    # STEP 1: Parse Repository
    # -------------------------------------------------
    def parse_project(self):
        self.repo_files = self.repo_parser.parse_repository()

        for path, content in self.repo_files.items():
            if path.endswith(".py"):
                self.structure_map[path] = self.ast_parser.parse_python_file(content)

        return {
            "files_parsed": len(self.repo_files),
            "python_files_analyzed": len(self.structure_map),
        }

    # -------------------------------------------------
    # STEP 2: Extract Dependencies
    # -------------------------------------------------
    def extract_dependencies(self):
        import os

        requirements_path = os.path.join(self.project_path, "requirements.txt")
        package_json_path = os.path.join(self.project_path, "package.json")

        self.dependencies.extend(
            self.dependency_parser.parse_requirements(requirements_path)
        )

        self.dependencies.extend(
            self.dependency_parser.parse_package_json(package_json_path)
        )

        return self.dependencies

    # -------------------------------------------------
    # STEP 3: Build RAG Index
    # -------------------------------------------------
    def build_rag_index(self):
        full_project_text = "\n\n".join(self.repo_files.values())
        self.retriever.index_document(full_project_text)
        return {"status": "RAG index built"}

    # -------------------------------------------------
    # STEP 4: Review Project
    # -------------------------------------------------
    def review_project(self):
        full_project_text = "\n\n".join(self.repo_files.values())
        return self.review_agent.review_code(full_project_text)

    # -------------------------------------------------
    # STEP 5: Generate Architecture
    # -------------------------------------------------
    def generate_architecture(self):
        summary = f"""
        Files: {len(self.repo_files)}
        Dependencies: {self.dependencies}
        Structure: {self.structure_map}
        """
        return self.architecture_agent.generate_architecture(summary)

    # -------------------------------------------------
    # STEP 6: Generate Documentation
    # -------------------------------------------------
    def generate_documentation(self):
        project_summary = f"""
        Dependencies: {self.dependencies}
        Structure: {self.structure_map}
        """
        return self.documentation_agent.generate_documentation(project_summary)

    # -------------------------------------------------
    # STEP 7: Refactor Specific File
    # -------------------------------------------------
    def refactor_file(self, file_path: str):
        if file_path not in self.repo_files:
            return {"error": "File not found"}

        code = self.repo_files[file_path]
        return self.refactor_agent.refactor_code(code)

    # -------------------------------------------------
    # STEP 8: DevOps Plan
    # -------------------------------------------------
    def generate_devops_plan(self):
        summary = f"""
        Dependencies: {self.dependencies}
        Structure: {self.structure_map}
        """
        return self.devops_agent.generate_devops_plan(summary)