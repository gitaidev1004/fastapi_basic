import pandas as pd
def calculate_sales_stats(path):
    try:
        df = pd.read_csv(path)
    except FileNotFoundError:
        return {'error': 'data file not found'}
    total_sales = float(df['판매금액'].sum())
    daily = df.groupby('판매일자')['판매금액'].sum().reset_index().to_dict(orient='records')
    category = df.groupby('카테고리')['판매금액'].sum().reset_index().to_dict(orient='records')
    return {
        'total_sales': total_sales,
        'daily_sales': daily,
        'category_sales': category
    }
