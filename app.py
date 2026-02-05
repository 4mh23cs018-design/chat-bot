import os
from azure.ai.inference import ChatCompletionsClient
from azure.ai.inference.models import SystemMessage, UserMessage, AssistantMessage
from azure.core.credentials import AzureKeyCredential

endpoint = "https://models.github.ai/inference"
model = "gpt-4o-mini"
token = os.environ["GITHUB_TOKEN"]

client = ChatCompletionsClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(token),
)

# Initialize conversation with system message
conversation_history = [
    SystemMessage("You need to reply in kannada.")
]

print("=" * 50)
print("Interactive Chatbot (Kannada)")
print("Type 'exit' or 'quit' to end the conversation")
print("=" * 50)
print()

while True:
    # Get user input
    user_input = input("You: ").strip()
    
    # Check for exit commands
    if user_input.lower() in ['exit', 'quit', 'bye', 'q']:
        print("\nGoodbye! ನಮಸ್ಕಾರ!")
        break
    
    # Skip empty input
    if not user_input:
        continue
    
    # Add user message to history
    conversation_history.append(UserMessage(user_input))
    
    try:
        # Get response from the model
        response = client.complete(
            messages=conversation_history,
            temperature=1.0,
            top_p=1.0,
            max_tokens=1000,
            model=model
        )
        
        # Extract assistant's reply
        assistant_reply = response.choices[0].message.content
        
        # Add assistant's reply to history for context
        conversation_history.append(AssistantMessage(assistant_reply))
        
        # Display the response
        print(f"\nBot: {assistant_reply}\n")
        
    except Exception as e:
        print(f"\nError: {e}\n")
        # Remove the failed user message from history
        conversation_history.pop()
