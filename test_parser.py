from agents.code_parser import CodeParserAgent

# Initialize agent
agent = CodeParserAgent()

# Test with a simple prompt
result = agent.llm.invoke("Say Agent working!")
print(result)