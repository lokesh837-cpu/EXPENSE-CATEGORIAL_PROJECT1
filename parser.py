from pydantic import BaseModel, Field
from langchain_core.output_parsers import JsonOutputParser

class ExpenseResponse(BaseModel):
    expense_category: str = Field(
        description="Category of expense"
    )

    expense_type: str = Field(
        description="Essential or Non-Essential"
    )

    confidence_note: str = Field(
        description="Reason for classification"
    )

parser = JsonOutputParser(
    pydantic_object=ExpenseResponse
)