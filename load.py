import boto3
import botocore

def load_data_to_s3(df, bucket_name, key_destination):
    '''
    Loads a pandas DataFrame to an S3 bucket as a CSV file.

    The DataFrame is converted into CSV format and uploaded directly to S3
    using the put_object method.

    Parameters:
        df (pandas.DataFrame): The transformed DataFrame to upload.
        bucket_name (str): Name of the destination S3 bucket.
        key_destination (str): Full S3 object key (path + filename).

    Returns:
        None

    Raises:
        botocore.exceptions.ClientError: If upload fails due to AWS error.
        Exception: For any unexpected failure.
    '''
    df.to_csv('fish_transformed.csv')   # convert df to .csv (local file, there for testing purposes)
    csv_data = df.to_csv()    # create csv string to feed to .put_object()

    # create s3 client
    try:
        s3_client = boto3.client("s3")      
    except Exception as e:
        print(f'Failed tp create S3 client: {e}')
        raise e

    try:
        s3_client.put_object(
            Body=csv_data,
            Bucket=bucket_name,
            Key=key_destination
        )

        print(f'File uploaded')

    except botocore.exceptions.ClientError as error:
        print(f'Caught an error during uploading: {error}')

    except Exception as e:
            print(f'Unexpected during upload: {e}')
