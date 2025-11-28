from agents.code_parser import CodeParserAgent
from agents.security_agent import SecurityAgent
from agents.quality_agent import QualityAgent
from agents.report_generator import ReportGeneratorAgent
from utils.session_manager import SessionManager
from utils.logger import AgentLogger
import sys
import time

class CodeReviewOrchestrator:
    def __init__(self):
        print("Initializing agents...")
        self.parser = CodeParserAgent()
        self.security = SecurityAgent()
        self.quality = QualityAgent()
        self.reporter = ReportGeneratorAgent()
        self.session_manager = SessionManager()
        self.logger = AgentLogger()
        print("✓ All agents ready\n")
        
    def review_code(self, repo_path):
        """Main orchestration with logging"""
        
        self.logger.log_agent_start("Orchestrator", repo_path)
        start_time = time.time()
        
        print("Step 1: Parsing code changes...")
        step_start = time.time()
        parse_result = self.parser.parse_git_diff(repo_path)
        self.logger.log_agent_complete("CodeParser", time.time() - step_start)
        
        if parse_result["status"] == "no_changes":
            return "No changes to review."
        elif parse_result["status"] == "error":
            self.logger.log_error("CodeParser", parse_result['message'])
            return f"Error: {parse_result['message']}"
        
        diff = parse_result["diff"]
        files = parse_result["files_changed"]
        print(f"✓ Found changes in {len(files)} file(s)\n")
        
        print("Step 2: Analyzing changes...")
        step_start = time.time()
        summary = self.parser.analyze_changes(diff)
        self.logger.log_agent_complete("ChangeAnalyzer", time.time() - step_start)
        print(f"✓ Summary generated\n")
        
        print("Step 3: Security analysis...")
        step_start = time.time()
        security_findings = self.security.analyze_security(diff, files)
        self.logger.log_agent_complete("SecurityAgent", time.time() - step_start)
        print(f"✓ Security check complete\n")
        
        print("Step 4: Quality analysis...")
        step_start = time.time()
        quality_findings = self.quality.analyze_quality(diff, files)
        self.logger.log_agent_complete("QualityAgent", time.time() - step_start)
        print(f"✓ Quality check complete\n")
        
        print("Step 5: Generating report...")
        step_start = time.time()
        report = self.reporter.generate_report(
            summary, security_findings, quality_findings, files
        )
        self.logger.log_agent_complete("ReportGenerator", time.time() - step_start)
        print(f"✓ Report ready\n")
        
        # Save session
        findings = {
            "security": security_findings,
            "quality": quality_findings,
            "files": files
        }
        self.session_manager.save_session(repo_path, report, findings)
        self.logger.log_session_saved(repo_path)
        print("✓ Session saved to memory\n")
        
        total_time = time.time() - start_time
        self.logger.log_agent_complete("Orchestrator", total_time)
        
        return report
    
    def show_history(self):
        """Display recent review history"""
        sessions = self.session_manager.get_recent_sessions(5)
        if not sessions:
            return "No review history found."
        
        history = "\n=== RECENT REVIEW HISTORY ===\n"
        for i, session in enumerate(sessions, 1):
            history += f"\n{i}. {session['timestamp']}"
            history += f"\n   Repo: {session['repo_path']}"
            history += f"\n   Files: {', '.join(session['files_changed'])}\n"
        
        return history

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_git_repo>")
        print("       python main.py --history")
        sys.exit(1)
    
    orchestrator = CodeReviewOrchestrator()
    
    if sys.argv[1] == "--history":
        print(orchestrator.show_history())
    else:
        repo_path = sys.argv[1]
        report = orchestrator.review_code(repo_path)
        print(report)