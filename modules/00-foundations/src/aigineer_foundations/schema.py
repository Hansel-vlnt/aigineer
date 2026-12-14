from pydantic import BaseModel, ConfigDict, Field

class PromptRequest(BaseModel):
    model_config = ConfigDict(extra="forbid", str_strip_whitespace=True)
    prompt: str = Field(min_length=1, max_length=50_000)
    # Bisa diisi "gemini-3.8-flash" (Gemini API) atau "qwen2.5:7b" (Ollama lokal)
    model: str = Field(default="gemini-3.8-flash", min_length=1)
    max_tokens: int = Field(default=512, ge=1, le=32_768)
    temperature: float = Field(default=0.2, ge=0.0, le=2.0)

class TokenUsage(BaseModel):
    model_config = ConfigDict(extra="forbid")

    prompt_tokens: int = Field(ge=0)
    completion_tokens: int = Field(ge=0)

    @property
    def total_tokens(self) -> int:
        return self.prompt_tokens + self.completion_tokens

    def estimate_cost_usd(
        self,
        input_cost_per_1m: float,
        output_cost_per_1m: float,
    ) -> float:
        """Hitung perkiraan biaya berdasarkan tarif per 1 juta token."""
        if input_cost_per_1m < 0 or output_cost_per_1m < 0:
            raise ValueError("Tarif token tidak boleh negatif")
        in_cost = (self.prompt_tokens / 1_000_000) * input_cost_per_1m
        out_cost = (self.completion_tokens / 1_000_000) * output_cost_per_1m
        return round(in_cost + out_cost, 6)