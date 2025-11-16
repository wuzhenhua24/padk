"""
My ADK Agent - A simple demo agent using Google's Agent Development Kit

This is a basic agent that demonstrates the core concepts of ADK including:
- Agent initialization
- Tool integration
- Message handling
"""

from google import genai
from google.genai import types

# Initialize the client
client = genai.Client()

# Define a simple tool for the agent
def get_weather(location: str) -> str:
    """Get the current weather for a location.

    Args:
        location: The city or location to get weather for

    Returns:
        A description of the current weather
    """
    # This is a mock implementation - in a real scenario, you'd call a weather API
    return f"The weather in {location} is sunny and 72°F (22°C)"


def calculate(expression: str) -> str:
    """Safely evaluate a mathematical expression.

    Args:
        expression: A mathematical expression to evaluate (e.g., "2 + 2")

    Returns:
        The result of the calculation
    """
    try:
        # Only allow basic arithmetic operations for safety
        allowed_chars = set("0123456789+-*/.()")
        if not all(c in allowed_chars or c.isspace() for c in expression):
            return "Error: Only basic arithmetic operations are allowed"

        result = eval(expression, {"__builtins__": {}}, {})
        return f"The result is: {result}"
    except Exception as e:
        return f"Error calculating: {str(e)}"


# Define tools configuration
tools = [
    {
        "function_declarations": [
            {
                "name": "get_weather",
                "description": "Get the current weather for a specified location",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "location": {
                            "type": "string",
                            "description": "The city or location to get weather for"
                        }
                    },
                    "required": ["location"]
                }
            },
            {
                "name": "calculate",
                "description": "Evaluate a mathematical expression safely",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "expression": {
                            "type": "string",
                            "description": "A mathematical expression to evaluate (e.g., '2 + 2')"
                        }
                    },
                    "required": ["expression"]
                }
            }
        ]
    }
]


def run_agent(user_input: str, model_name: str = "gemini-2.0-flash-exp") -> str:
    """
    Run the agent with a user input.

    Args:
        user_input: The user's message or query
        model_name: The Gemini model to use

    Returns:
        The agent's response
    """
    # Create a chat session with tools
    chat = client.chats.create(
        model=model_name,
        config=types.GenerateContentConfig(
            tools=tools,
            temperature=0.7,
        )
    )

    # Send the user's message
    response = chat.send_message(user_input)

    # Handle tool calls if any
    while response.candidates[0].content.parts:
        part = response.candidates[0].content.parts[0]

        # Check if the model wants to use a tool
        if hasattr(part, 'function_call') and part.function_call:
            function_call = part.function_call
            function_name = function_call.name
            function_args = dict(function_call.args)

            print(f"\nAgent is calling function: {function_name}")
            print(f"Arguments: {function_args}")

            # Execute the appropriate function
            if function_name == "get_weather":
                result = get_weather(**function_args)
            elif function_name == "calculate":
                result = calculate(**function_args)
            else:
                result = f"Unknown function: {function_name}"

            print(f"Function result: {result}\n")

            # Send the function result back to the model
            response = chat.send_message(
                types.Part.from_function_response(
                    name=function_name,
                    response={"result": result}
                )
            )
        else:
            # No more tool calls, return the text response
            if hasattr(part, 'text'):
                return part.text
            break

    return "No response generated"


def main():
    """Main function to run the agent interactively."""
    print("=" * 60)
    print("Welcome to My ADK Agent Demo!")
    print("=" * 60)
    print("\nThis agent can:")
    print("  - Get weather information for any location")
    print("  - Calculate mathematical expressions")
    print("  - Answer general questions")
    print("\nType 'quit' or 'exit' to end the conversation.\n")

    while True:
        try:
            user_input = input("You: ").strip()

            if user_input.lower() in ['quit', 'exit']:
                print("\nGoodbye! Thanks for using My ADK Agent!")
                break

            if not user_input:
                continue

            print("\nAgent: ", end="")
            response = run_agent(user_input)
            print(response)
            print()

        except KeyboardInterrupt:
            print("\n\nGoodbye! Thanks for using My ADK Agent!")
            break
        except Exception as e:
            print(f"\nError: {str(e)}")
            print("Please try again.\n")


if __name__ == "__main__":
    main()
