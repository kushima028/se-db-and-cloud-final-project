import pandas as pd

def transform_data(df):
    df_transformed = df.groupby('Species')[['Weight', 'Length1', 'Length2', 'Length3', 'Height', 'Width']].agg(
        avg_weight=('Weight','mean'),
        avg_lenght1=('Length1','mean'),
        avg_lenght2=('Length2','mean'),
        avg_lenght3=('Length3','mean'),
        avg_height=('Height','mean'),
        avg_width=('Width','mean')
    ).reset_index()

    print(f'Transformed df: \n {df_transformed}')

    return df_transformed