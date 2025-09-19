from fastapi import FastAPI
import joblib
import pandas as pd

app = FastAPI()

# 학습된 모델 로드
model = joblib.load("lgbm_model.pkl")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/predict")
def predict(data: dict):
    # 입력을 DataFrame으로
    df = pd.DataFrame([data])

    # 학습에 쓰인 모든 컬럼 채워주기 (없으면 기본값 넣기)
    for col in model.feature_name_:
        if col not in df.columns:
            df[col] = 0

    # 컬럼 순서 맞추기
    df = df[model.feature_name_]

    y_pred = model.predict(df)[0]
    return {"prediction": float(y_pred)}

