import pandas as pd
def preprocess_data(path):
    df = pd.read_csv(path)
    df = df.dropna(subset=['판매금액','판매수량'])
    df['판매일자'] = pd.to_datetime(df['판매일자'], errors='coerce').astype(str)
    # simple feature: 요일 and 객단가
    df['요일'] = pd.to_datetime(df['판매일자']).dt.dayofweek
    df['객단가'] = df['판매금액'] / df['판매수량']
    X = df[['판매수량','객단가','요일']].fillna(0)
    y = df['판매금액'].fillna(0)
    return {'X': X, 'y': y}
