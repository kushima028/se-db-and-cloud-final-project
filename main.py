import boto3
import pandas as pd
import json
import pprint as pp

s3_client = boto3.client("s3")

bucket_name = "data-eng-resources"
key_mon = "python/fish-market-mon.csv"
key_tue = "python/fish-market-tues.csv"
key_fish = "python/fish-market.csv"

# Read object from s3
s3_object = s3_client.get_object(
    Bucket=bucket_name,
    Key="python/fish-market-mon.csv"
)

pp.pprint(s3_object, sort_dicts=False)