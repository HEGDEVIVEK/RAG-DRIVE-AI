from pydantic import BaseModel, Field, ConfigDict

class ChatRequest(BaseModel):

    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
        strict=True
    )


    fileId : str = Field(pattern=r"^[a-fA-F0-9]{24}$")

    query: str = Field(min_length=1, max_length=2000)