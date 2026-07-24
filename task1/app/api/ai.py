from fastapi import APIRouter, HTTPException, status

from app.core.config import settings
from app.schemas.ai import SummarizeRequest, SummarizeResponse
from app.services.aws.bedrock_service import (
    BedrockService,
    BedrockServiceError,
    FakeBedrockService,
)


router = APIRouter(prefix="/ai", tags=["AI"])


def get_ai_service() -> BedrockService | FakeBedrockService:
    if settings.aws_demo_mode:
        return FakeBedrockService()

    required_settings = [
        settings.bedrock_model_id,
        settings.aws_region_name,
        settings.aws_access_key_id,
        settings.aws_secret_access_key,
    ]

    if not all(required_settings):
        return FakeBedrockService()

    return BedrockService()


@router.post("/summarize", response_model=SummarizeResponse)
def summarize_ticket(payload: SummarizeRequest) -> dict[str, str]:
    service = get_ai_service()

    try:
        return service.summarize_ticket(payload.ticket_description)
    except BedrockServiceError as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="The AI service is temporarily unavailable",
        ) from exc