from src.agent.agent import Agent
from src.agent.model import LLMModel
from src.agent.message import Memory, Message

testModel = LLMModel(model_name="deepseek-flash", baseurl="https://api.deepseek.com", KEY_NAME="MiniAgent")

reponse = testModel.generate_response(prompt="Hello, how are you?", stream=False)

testAgent = Agent(name="TestAgent", description="A test agent", env=None, tools=None, local_model=testModel)

testMemory = Memory(max_size=10, window_size=5)

if __name__ == "__main__":
    print(f"{'='*10}testing model{'='*10}")
    print(f"Agent Name: {testAgent.name}")
    print(f"Agent Description: {testAgent.description}")
    print(f"Model Name: {testModel.model_name}")
    print(f"Model Base URL: {testModel.url}")
    print(f"Response from Model: {reponse}")

    print(f"{'='*10}testing agent{'='*10}")
    print(f"agent loop test with input: 'Hello, how are you?'")
    testAgent.agent_loop(user_input="Hello, how are you?", Memory=testMemory)