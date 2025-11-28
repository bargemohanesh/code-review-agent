from langchain_ollama import OllamaLLM
from langchain_core.prompts import PromptTemplate
from datetime import datetime

class ReportGeneratorAgent:
    def __init__(self):
        self.llm = OllamaLLM(
            base_url="http://localhost:11434",
            model="qwen2.5:7b-instruct",
            temperature=0.2
        )
        
    def generate_report(self, summary, security_findings, quality_findings, files_changed):
        """Generate final code review report"""
        
        prompt = PromptTemplate(
            template="""Create a concise code review report:

CHANGES SUMMARY:
{summary}

FILES MODIFIED: {files}

SECURITY ANALYSIS:
{security}

QUALITY ANALYSIS:
{quality}

Generate a final report with:
1. Overall assessment (Approved/Needs Changes/Rejected)
2. Key concerns (max 3)
3. Recommendations (max 3)

Keep total response under 250 words.""",
            input_variables=["summary", "files", "security", "quality"]
        )
        
        report = self.llm.invoke(
            prompt.format(
                summary=summary,
                files=", ".join(files_changed),
                security=security_findings,
                quality=quality_findings
            )
        )
        
        # Add metadata
        full_report = f"""
{'='*60}
CODE REVIEW REPORT
Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
{'='*60}

{report}

{'='*60}
"""
        return full_report