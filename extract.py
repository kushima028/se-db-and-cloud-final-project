import boto3
import botocore
import pandas as pd

def extract_data(bucket_name, key_list):
    '''
    Extracts multiple CSV files from an S3 bucket and combines them into a single pandas DataFrame.

    Parameters:
        bucket_name (str): Name of the S3 bucket containing the data.
        key_list (list): List of object keys (file paths) within the bucket.

    Returns:
        pandas.DataFrame: A combined DataFrame containing data from all specified CSV files.

    Raises:
        Exception: If S3 client creation or DataFrame concatenation fails.
    '''
    # create s3 client
    try:
        s3_client = boto3.client("s3")      
    except Exception as e:
        print(f'Failed tp create S3 client: {e}')
        raise e

    dataframes = []     # init empty list for dataframes


    # loop through keys and extract data from s3 bucket as dataframes
    for key in key_list:
        try:
            print(f'Loading {key}')
            s3_object = s3_client.get_object(
                Bucket=bucket_name,
                Key=key
            )

            df = pd.read_csv(s3_object['Body'])
            dataframes.append(df)
            
        except botocore.exceptions.ClientError as error:
            print(f'Caught an error: {error}')

        except pd.errors.ParserError:
            print(f'Error: CSV parsing failed for {key}')

        except Exception as e:
            print(f'Unexpected error loading {key}: {e}')

    

    try:
        df_combined = pd.concat(dataframes, sort=False)     # combine dataframes in list into one
    except Exception as e:
        print(f'Failed tp combine dataframes: {e}')
        raise e

    return df_combined

