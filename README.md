# LangChain AI Chat Examples

This project demonstrates various implementations of AI chatbots using LangChain and OpenAI's GPT models. It showcases different approaches to building conversational AI applications, from simple stateless chats to advanced conversational memory systems.

## 🚀 Features

- **Simple Chat**: Basic AI interaction without memory
- **Prompt Templates**: Structured prompts for better AI responses
- **Conversational Memory**: AI that remembers conversation context
- **Session Management**: Multiple conversation sessions with isolated memory
- **Environment Configuration**: Secure API key management

## 📁 Project Structure

```
/Users/magizhan/Python/Three/
├── src/python/
│   ├── chatwithoutmemory.py          # Basic chat without memory
│   ├── chatwithmemory.py             # Simple chat with conversation memory
│   ├── chatwithpromptemplate.py      # Chat using prompt templates
│   ├── chatwithpromptemplatewithmemory.py  # Advanced chat with memory & templates
│   ├── requirements.txt              # Python dependencies
│   └── myenv/                        # Virtual environment
└── README.md                         # This file
```

## 🛠️ Installation

### Prerequisites
- Python 3.8 or higher
- OpenAI API key

### Setup

1. **Activate the virtual environment:**
   ```bash
   source myenv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up environment variables:**
   Create a `.env` file in the `src/python` directory:
   ```env
   OPENAI_API_KEY=your_openai_api_key_here
   ```

## 📚 Usage Examples

### 1. Basic Chat (No Memory)
```bash
python chatwithoutmemory.py
```
**Features:**
- Simple question-answer format
- No conversation context retention
- Each query is independent

### 2. Chat with Memory
```bash
python chatwithmemory.py
```
**Features:**
- Maintains conversation history
- AI remembers previous interactions
- Context-aware responses

### 3. Chat with Prompt Template
```bash
python chatwithpromptemplate.py
```
**Features:**
- Uses structured prompt templates
- System message for AI personality
- Consistent response formatting

### 4. Advanced Chat (Memory + Templates)
```bash
python chatwithpromptemplatewithmemory.py
```
**Features:**
- Combines prompt templates with memory
- Session-based conversations
- Multiple isolated chat sessions
- Professional assistant personality

## 🔧 Configuration

### Model Settings
The project uses GPT-4.1-nano by default. You can modify the model in each script:
```python
OPENAI_MODEL = "gpt-4.1-nano"  # Change to your preferred model
```

### Prompt Customization
Modify the system prompt in template-based scripts:
```python
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful personal assistant."),  # Customize this
    ("placeholder", "{chat_history}"),
    ("human", "{user_input}")
])
```

## 📝 Code Examples

### Basic Usage
```python
from chatwithoutmemory import simple_chat_without_memory

response = simple_chat_without_memory("Hello, how are you?")
print(response)
```

### Advanced Usage with Memory
```python
from chatwithpromptemplatewithmemory import chain_with_memory

response = chain_with_memory.invoke(
    {"user_input": "I want to learn Python"}, 
    config={"configurable": {"session_id": "user123"}}
)
print(response.content)
```

## 🔄 How Memory Works

The memory system uses LangChain's `RunnableWithMessageHistory` to:

1. **Store conversations** in session-specific chat histories
2. **Retrieve context** for each session automatically
3. **Maintain isolation** between different users/sessions

### Session Management
```python
# Same session - AI remembers context
response1 = chain_with_memory.invoke(
    {"user_input": "I love Python"}, 
    config={"configurable": {"session_id": "user1"}}
)

response2 = chain_with_memory.invoke(
    {"user_input": "What did I just say?"}, 
    config={"configurable": {"session_id": "user1"}}  # Same session
)

# Different session - fresh conversation
response3 = chain_with_memory.invoke(
    {"user_input": "What did I just say?"}, 
    config={"configurable": {"session_id": "user2"}}  # Different session
)
```

## 📦 Dependencies

```txt
langchain==0.3.27
langchain-openai==0.3.32
langchain-community==0.3.29
langchain-core==0.3.75
python-dotenv==1.1.0
```

## 🔐 Security

- API keys are stored in environment variables
- Never commit `.env` files to version control
- Use virtual environments for dependency isolation

## 🚨 Troubleshooting

### Common Issues

1. **ModuleNotFoundError**: Make sure virtual environment is activated
   ```bash
   source myenv/bin/activate
   pip install -r requirements.txt
   ```

2. **API Key Error**: Verify your `.env` file contains valid OpenAI API key
   ```env
   OPENAI_API_KEY=sk-your-actual-api-key-here
   ```

3. **Import Errors**: Ensure you're using the correct import paths
   ```python
   from langchain_core.messages import HumanMessage, AIMessage  # Correct
   from langchain_core.message import HumanMessage, AIMessage   # Incorrect
   ```

4. **Session ID Configuration**: Use the correct format for memory-enabled chats
   ```python
   # Correct
   config={"configurable": {"session_id": "your_session_id"}}
   
   # Incorrect
   {"user_input": "message", "session_id": "your_session_id"}
   ```

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is for educational purposes. Please refer to OpenAI's terms of service for API usage guidelines.

## 🔗 Resources

- [LangChain Documentation](https://docs.langchain.com/)
- [OpenAI API Documentation](https://platform.openai.com/docs/)
- [Python Virtual Environments](https://docs.python.org/3/tutorial/venv.html)



**Happy Coding! 🎉**
