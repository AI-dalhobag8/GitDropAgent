# ValidateCheck.py
import re
from pydantic import BaseModel, EmailStr, Field, ValidationError, field_validator

# ---- 사용자 입력 스키마 클래스 정의 --------------
class UserInputSchema(BaseModel):
    username: str = Field(..., min_length=2, max_length=20)
    email: EmailStr
    age: int = Field(..., ge=0, le=120)
    phone: str

    @field_validator("phone")
    @classmethod
    def check_phone_format(cls, v: str) -> str:
        if not re.match(r"^010-\d{4}-\d{4}$", v):
            raise ValueError("전화번호는 010-0000-0000 형식이어야 합니다.")
        return v


def validate_user_data(payload: dict) -> tuple[bool, dict | list]:
    """입력 딕셔너리를 검증하고 (성공여부, 정제된데이터 또는 에러목록)을 반환합니다."""
    try:
        validated = UserInputSchema(**payload)
        return True, validated.model_dump()
    except ValidationError as e:
        errors = [{"field": err["loc"][0], "msg": err["msg"]} for err in e.errors()]
        return False, errors


# 실행 예시
if __name__ == "__main__":
    sample_data = {
        "username": "홍길동",
        "email": "test@example.com",
        "age": 25,
        "phone": "010-1234-5678",
    }
    is_valid, result = validate_user_data(sample_data)
    print(f"검증 통과: {is_valid}, 결과: {result}")
