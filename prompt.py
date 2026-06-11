from langchain_core.prompts import ChatPromptTemplate
from parser import parser

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
            You are an Expense Categorizer.

            Your task:

            1. Read the expense description.
            2. Identify expense category.
            3. Classify as Essential or Non-Essential.
            4. If unclear, use General Expense.
            5. Return ONLY valid JSON.

            Categories:
            - Food & Groceries
            - Transportation
            - Utilities
            - Housing
            - Healthcare
            - Entertainment
            - Luxury Shopping
            - General Expense

            {format_instructions}
            """
        ),
        (
            "user",
            "Expense Description: {description}"
        )
    ]
).partial(
    format_instructions=parser.get_format_instructions()
)