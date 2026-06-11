from prompt import prompt
from model import llm
from parser import parser

from langfuse.langchain import CallbackHandler

# Langfuse callback
langfuse_handler = CallbackHandler()

chain = prompt | llm | parser

print("Expense Categorizer")
print("-" * 30)

while True:

    description = input(
        "\nEnter Expense Description: "
    )

    if description.lower() == "exit":
        print("Program Closed")
        break

    try:

        result = chain.invoke(
            {"description": description},
            config={
                "callbacks": [langfuse_handler]
            }
        )

        print("\nResult:")
        print(result)

    except Exception as e:
        print(f"Error: {e}")