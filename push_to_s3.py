import boto3, sys

def upload_to_s3(file_path, bucket, key):
    s3 = boto3.client('s3')
    s3.upload_file(file_path, bucket, key)
    print(f"✅ Uploaded {file_path} to s3://{bucket}/{key}")

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print("Usage: python push_to_s3.py <file_path> <bucket> <key>")
    else:
        upload_to_s3(sys.argv[1], sys.argv[2], sys.argv[3])
