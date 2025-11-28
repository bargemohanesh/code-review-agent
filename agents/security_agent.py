from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate

class SecurityAgent:
    def __init__(self):
        self.llm = OllamaLLM(
            base_url="http://localhost:11434",
            model="qwen2.5:7b-instruct",
            temperature=0.1
        )
        
    def analyze_security(self, code_diff, files_changed):
        """Analyze code for security vulnerabilities"""
        
        prompt = PromptTemplate(
            template="""You are a security expert. Analyze this code diff for security issues.

Files changed: {files}

Code diff:
{diff}

Check for:
1. SQL injection risks
2. XSS vulnerabilities
3. Hardcoded secrets/passwords
4. Insecure dependencies
5. Authentication/authorization issues

Provide findings in this format:
SECURITY ISSUES:
- [SEVERITY] Issue description

If no issues found, respond with: "No security issues detected."

Keep response under 200 words.""",
            input_variables=["diff", "files"]
        )
        
        response = self.llm.invoke(
            prompt.format(
                diff=code_diff[:4000],  # Limit context
                files=", ".join(files_changed)
            )
        )
        return response