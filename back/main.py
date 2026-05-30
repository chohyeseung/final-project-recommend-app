from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Dict, Any
import recommender

app = FastAPI(
    title="MBTI 직업 추천 API",
    description="MBTI 유형과 4가지 성향 점수를 기반으로 최적의 직업을 추천합니다.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class UserInput(BaseModel):
    mbti: str = Field(..., example="ENFP", description="MBTI 유형 (16가지 중 하나)")
    leadership: int = Field(..., ge=1, le=5, description="리더십 수준 (1~5)")
    creativity: int = Field(..., ge=1, le=5, description="창의성 수준 (1~5)")
    presentation: int = Field(..., ge=1, le=5, description="발표 자신감 (1~5)")
    social: int = Field(..., ge=1, le=5, description="사교성 수준 (1~5)")


class SimilarJob(BaseModel):
    name: str
    emoji: str
    score: float


class RecommendationResult(BaseModel):
    top_job: str
    emoji: str
    score: float
    mbti_score: float
    skill_score: float
    description: str
    reason: str
    competencies: List[str]
    similar_jobs: List[SimilarJob]
    all_scores: Dict[str, float]


@app.get("/", summary="API 상태 확인")
def root():
    return {"status": "running", "service": "MBTI Career Recommendation API v1.0"}


@app.get("/health", summary="헬스 체크")
def health():
    return {"status": "healthy"}


@app.post("/recommend", response_model=RecommendationResult, summary="직업 추천")
def recommend(user_input: UserInput):
    """
    MBTI 유형과 성향 점수를 입력받아 가장 적합한 직업과 분석 결과를 반환합니다.

    - **mbti**: INTJ, ENFP 등 16가지 MBTI 유형 중 하나
    - **leadership**: 리더십 수준 (1=매우 낮음 ~ 5=매우 높음)
    - **creativity**: 창의성 수준 (1~5)
    - **presentation**: 발표 자신감 (1~5)
    - **social**: 사교성 수준 (1~5)
    """
    result = recommender.get_recommendation(
        mbti=user_input.mbti,
        leadership=user_input.leadership,
        creativity=user_input.creativity,
        presentation=user_input.presentation,
        social=user_input.social,
    )
    return result
