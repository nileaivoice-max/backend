from pydantic import BaseModel, ConfigDict, constr


class TranslationRequest(BaseModel):
    source_language_id: int
    target_language_id: int
    text: constr(strip_whitespace=True, min_length=1, max_length=2000)


class LanguageSummary(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    code: str
    name: str
    native_name: str | None = None


class TranslationResponse(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    translation: str | None = None
    source_language: LanguageSummary
    target_language: LanguageSummary
    message: str | None = None
