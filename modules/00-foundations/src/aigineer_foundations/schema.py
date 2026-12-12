from pydantic import BaseModel, ConfigDict, Field

class PromptRequest(BaseModel):
    model: str = Field(..., description="The model to use for generating the prompt.")
    input_text: str = Field(..., description="The input text to generate the prompt from.")
    max_tokens: int = Field(100, description="The maximum number of tokens to generate.")
    temperature: float = Field(0.7, description="Sampling temperature for randomness in generation.")

class TokenUsage(BaseModel):
    prompt_tokens: int = Field(..., description="Number of tokens in the prompt.")
    completion_tokens: int = Field(..., description="Number of tokens in the completion.")
    total_tokens: int = Field(..., description="Total number of tokens used.")