import logging
import sys
from datetime import datetime
from pathlib import Path

class AgentLogger:
    def __init__(self, log_file="agent_reviews.log"):
        self.log_file = Path(log_file)
        self._setup_logger()
    
    def _setup_logger(self):
        """Configure logging with file and console handlers"""
        self.logger = logging.getLogger("CodeReviewAgent")
        self.logger.setLevel(logging.INFO)
        
        # File handler
        file_handler = logging.FileHandler(self.log_file)
        file_handler.setLevel(logging.INFO)
        
        # Console handler
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(logging.WARNING)
        
        # Formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        file_handler.setFormatter(formatter)
        console_handler.setFormatter(formatter)
        
        self.logger.addHandler(file_handler)
        self.logger.addHandler(console_handler)
    
    def log_agent_start(self, agent_name, repo_path):
        self.logger.info(f"Agent '{agent_name}' started for repo: {repo_path}")
    
    def log_agent_complete(self, agent_name, duration):
        self.logger.info(f"Agent '{agent_name}' completed in {duration:.2f}s")
    
    def log_finding(self, agent_name, severity, message):
        self.logger.warning(f"[{agent_name}] {severity}: {message}")
    
    def log_error(self, agent_name, error):
        self.logger.error(f"Agent '{agent_name}' error: {error}")
    
    def log_session_saved(self, repo_path):
        self.logger.info(f"Session saved for: {repo_path}")