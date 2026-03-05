import boto3

client = boto3.client(
    's3',
    aws_access_key_id='AKIA4MQM7AUFSDYONBPO',
    aws_secret_access_key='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',
    region_name='ap-south-1'
)

sourcebucket = 'azure-aws-source-bucket'
destinationbucket = 'azure-aws-destination-bucket'

def copy_to_destination_bucket(filename):
    client.copy_object(
        Bucket=destinationbucket,
        CopySource={'Bucket': sourcebucket, 'Key': filename},
        Key=filename
    )
    print(f"Copied {filename} to destination bucket")


def delete_from_source_bucket(filename):
    client.delete_object(
        Bucket=sourcebucket,
        Key=filename
    )
    print(f"Deleted {filename} from source bucket")


def process_files():
    response = client.list_objects_v2(Bucket=sourcebucket)

    if 'Contents' in response:
        for obj in response['Contents']:
            filename = obj['Key']
            copy_to_destination_bucket(filename)
            delete_from_source_bucket(filename)
    else:
        print("No files found in source bucket")


if __name__ == "__main__":
    print("Starting data processing...")
    process_files()
    print("Process completed.")