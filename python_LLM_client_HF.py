import os
from huggingface_hub import InferenceClient

# Initialize the InferenceClient with your API token
# The client will automatically find the token saved with `huggingface-cli login`
# You can also pass it explicitly with `token="hf_your_token"`
client = InferenceClient()

# Choose a chat-capable model. Replace with your desired model.
# You can find models on the Hugging Face Hub that support chat completion.
# Example: "meta-llama/Meta-Llama-3-8B-Instruct" or "HuggingFaceH4/zephyr-7b-beta"
MODEL_ID = "meta-llama/Meta-Llama-3-8B-Instruct"

def chat_with_llm(user_input):
    """
    Sends a user message to the LLM and returns the response.
    """
    try:
        # The `messages` list follows a standard chat format.
        # "user" is for your input, "assistant" for the model's reply.
        messages = [
            {"role": "user", "content": user_input}
        ]
        
        # Use the `chat_completions.create` method for a conversational interface
        completion = client.chat.completions.create(
            model=MODEL_ID,
            messages=messages,
        )
        
        # Extract the model's reply from the completion object
        return completion.choices[0].message.content
        
    except Exception as e:
        return f"An error occurred: {e}"

# Start the chat loop
print("Welcome to the LLM Chat! Type 'quit' or 'exit' to end the conversation.")
while True:
    user_message = input("You: ")
    if user_message.lower() in ['quit', 'exit']:
        print("Goodbye!")
        break
    
    # Get the model's response
    llm_response = chat_with_llm(user_message)
    print(f"Assistant: {llm_response}")