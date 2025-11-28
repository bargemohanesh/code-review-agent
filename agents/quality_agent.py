from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

class QualityAgent:
    def __init__(self):
        self.llm = OllamaLLM(
            base_url="http://localhost:11434",
            model="qwen2.5:7b-instruct",
            temperature=0.1
        )
        
    def analyze_quality(self, code_diff, files_changed):
        """Analyze code quality and best practices"""
        
        prompt = PromptTemplate(
            template="""You are a senior code reviewer. Analyze this code for quality issues.

Files changed: {files}

Code diff:
{diff}

Check for:
1. Code duplication
2. Poor naming conventions
3. Missing error handling
4. Performance issues
5. Code complexity
6. Missing tests

Provide findings in this format:
QUALITY ISSUES:
- [PRIORITY] Issue description

If code quality is good, respond with: "Code quality is acceptable."

Keep response under 200 words.""",
            input_variables=["diff", "files"]
        )
        
        response = self.llm.invoke(
            prompt.format(
                diff=code_diff[:4000],
                files=", ".join(files_changed)
            )
        )
        return response