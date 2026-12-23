# ValidateCheck.py
import pandas as pd

# ------------- 데이터프레임 체크 -------------------
class DataFrameValidator:
    def __init__(self, required_columns: list[str]):
        self.required_columns = required_columns

    def validate(self, df: pd.DataFrame) -> dict:
        report = {"is_valid": True, "errors": []}

        # 1. 빈 데이터프레임 체크
        if df.empty:
            report["is_valid"] = False
            report["errors"].append("데이터프레임이 비어 있습니다.")
            return report

        # 2. 필수 컬럼 존재 여부 체크
        missing_cols = [col for col in self.required_columns if col not in df.columns]
        if missing_cols:
            report["is_valid"] = False
            report["errors"].append(f"누락된 필수 컬럼: {missing_cols}")

        # 3. 필수 컬럼 내 결측치(Null) 체크
        existing_req_cols = [col for col in self.required_columns if col in df.columns]
        null_counts = df[existing_req_cols].isnull().sum()
        null_cols = null_counts[null_counts > 0].to_dict()
        if null_cols:
            report["is_valid"] = False
            report["errors"].append(f"결측치 발생 컬럼 및 개수: {null_cols}")

        return report


# 실행 예시
if __name__ == "__main__":
    df = pd.DataFrame({
        "id": [1, 2, 3],
        "name": ["A", None, "C"],
        "score": [90, 85, 88],
    })

    validator = DataFrameValidator(required_columns=["id", "name", "score"])
    print(validator.validate(df))