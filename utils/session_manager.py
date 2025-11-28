import json
from datetime import datetime
from pathlib import Path

class SessionManager:
    def __init__(self):
        self.session_file = Path("review_sessions.json")
        self.sessions = self._load_sessions()
    
    def _load_sessions(self):
        if self.session_file.exists():
            with open(self.session_file, 'r') as f:
                return json.load(f)
        return []
    
    def save_session(self, repo_path, report, findings):
        """Store review session for memory"""
        session = {
            "timestamp": datetime.now().isoformat(),
            "repo_path": repo_path,
            "report": report,
            "security_issues": findings.get("security", ""),
            "quality_issues": findings.get("quality", ""),
            "files_changed": findings.get("files", [])
        }
        
        self.sessions.append(session)
        
        # Keep only last 50 sessions
        if len(self.sessions) > 50:
            self.sessions = self.sessions[-50:]
        
        with open(self.session_file, 'w') as f:
            json.dump(self.sessions, f, indent=2)
    
    def get_recent_sessions(self, limit=5):
        """Retrieve recent review history"""
        return self.sessions[-limit:]