from pydantic import BaseModel, Field



class InputGuardrailResponse(BaseModel):

    is_valid : bool = Field(description="Whether the user query is permitted")

    reason : str = Field(description="Brief reason for the decision")



class OutputGuardrailResponse(BaseModel):

    is_valid: bool = Field(description="Whether the generated answer is acceptable")

    reason: str = Field(description="Brief reason for the decision")