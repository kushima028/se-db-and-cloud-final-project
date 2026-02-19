import boto3
import pandas as pd

def extract_data(bucket_name, key_list):
    try:
        s3_client = boto3.client("s3")      # create s3 client
    except Exception as e:
        print(f'Failed tp create S3 client: {e}')
        raise e

    dataframes = []     # init empty list for dataframes


    # loop through keys and extract data from s3 bucket as dataframes
    for key in key_list:
        print(f'Loading {key}')
        s3_object = s3_client.get_object(
            Bucket=bucket_name,
            Key=key
        )

        df = pd.read_csv(s3_object['Body'])
        dataframes.append(df)

    df_combined = pd.concat(dataframes, sort=False)     # combine dataframes in list into one

    return df_combined

