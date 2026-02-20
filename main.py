import extract
import transform
import load

bucket_name = "data-eng-resources"

key_list = [
    "python/fish-market-mon.csv",
    "python/fish-market-tues.csv",
    "python/fish-market.csv"
]

key_destination = "se-data-folder/fish/marcell/fish_transformed_corrected.csv"

try:
    df_combined = extract.extract_data(bucket_name, key_list)
    df_transformed = transform.transform_data(df_combined)
    load.load_data_to_s3(df_transformed, bucket_name, key_destination)

    print(f'\nETL pipeline completed successfully')

except Exception as e:
    print(f'ETL pipeline failed: {e}')
    raise e