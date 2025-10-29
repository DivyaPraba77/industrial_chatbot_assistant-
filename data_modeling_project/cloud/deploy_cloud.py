# Cloud Deployment Script

import boto3

def upload_to_s3(file_path, bucket_name, object_name=None):
    # Upload a file to an S3 bucket
    s3_client = boto3.client('s3')
    if object_name is None:
        object_name = file_path.split('/')[-1]
    
    try:
        response = s3_client.upload_file(file_path, bucket_name, object_name)
        print(f"File {file_path} uploaded to {bucket_name}/{object_name}")
    except Exception as e:
        print(f"Failed to upload {file_path} to {bucket_name}/{object_name}: {e}")

if __name__ == "__main__":
    # Example usage
    upload_to_s3('../models/trained_model.h5', 'your-s3-bucket-name')