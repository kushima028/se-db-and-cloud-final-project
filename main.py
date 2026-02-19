import extract
import transform
import load

bucket_name = "data-eng-resources"
key_mon = "python/fish-market-mon.csv"
key_tue = "python/fish-market-tues.csv"
key_fish = "python/fish-market.csv"
key_list = [key_mon, key_tue, key_fish]
key_destination = "se-data-folder/fish/marcell/fish_transformed.csv"

df_combined = extract.extract_data(bucket_name, key_list)
df_transformed = transform.transform_data(df_combined)

# load.load_data_to_s3(df_transformed, bucket_name, key_destination)
print(f'ETL pipeline completed successfully')