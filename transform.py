import pandas as pd

def transform_data(df):
    '''
    Transforms raw fish market data by grouping by species and computing average measurements.

    Parameters:
        df (pandas.DataFrame): Raw fish dataset.

    Returns:
        pandas.DataFrame: Aggregated DataFrame with average values for each species.
    '''
    df_transformed = df.groupby('Species')[['Weight', 'Length1', 'Length2', 'Length3', 'Height', 'Width']].agg(
        avg_weight=('Weight','mean'),
        avg_lenght1=('Length1','mean'),
        avg_lenght2=('Length2','mean'),
        avg_lenght3=('Length3','mean'),
        avg_height=('Height','mean'),
        avg_width=('Width','mean')
    ).reset_index()

    print(f'\nTransformed df: \n {df_transformed}')

    return df_transformed