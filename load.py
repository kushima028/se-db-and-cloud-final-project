import boto3

def load_data_to_s3(df, bucket_name, key_destination):
    df.to_csv('fish_transformed.csv')   # convert df to .csv

    s3_client = boto3.client("s3")      # create s3 client

    s3_client.put_object(
        Body='fish_transformed.csv',
        Bucket=bucket_name,
        Key=key_destination
    )

    print(f'File uploaded')