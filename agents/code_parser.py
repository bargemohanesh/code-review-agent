from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
import git
import os

class CodeParserAgent:
    def __init__(self):
        self.llm = OllamaLLM(
            base_url="http://localhost:11434",
            model="qwen2.5:7b-instruct",
            temperature=0.1
        )
        
    def parse_git_diff(self, repo_path):
        """Extract code changes from git repository"""
        try:
            repo = git.Repo(repo_path)
            
            # Get diff of uncommitted changes
            diff = repo.git.diff('HEAD')
            
            if not diff:
                return {"status": "no_changes", "diff": ""}
            
            return {
                "status": "success",
                "diff": diff,
                "files_changed": self._extract_files(diff)
            }
        except Exception as e:
            return {"status": "error", "message": str(e)}
    
    def _extract_files(self, diff):
        """Extract list of changed files from diff"""
        files = []
        for line in diff.split('\n'):
            if line.startswith('diff --git'):
                file_path = line.split()[-1].replace('b/', '')
                files.append(file_path)
        return files
    
    def analyze_changes(self, diff_text):
        """Use LLM to summarize code changes"""
        prompt = PromptTemplate(
            template="""Analyze this git diff and provide a brief summary:

{diff}

Provide:
1. What was changed
2. Files modified
3. Type of changes (feature/bugfix/refactor)

Keep it under 100 words.""",
            input_variables=["diff"]
        )
        
        response = self.llm.invoke(prompt.format(diff=diff_text[:3000]))
        return response