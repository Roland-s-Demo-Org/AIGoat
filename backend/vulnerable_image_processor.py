import boto3
from PIL import Image
from io import BytesIO
import re

def process_image(image_data):
    """
    Process image data by extracting and validating metadata.
    Image metadata is treated as inert data only and never executed.
    """
    print("Processing image...")
    img = Image.open(BytesIO(image_data))
    
    # Extract metadata as inert data only - never execute it
    metadata = img.info.get('comment', '')
    if isinstance(metadata, bytes):
        metadata = metadata.decode('utf-8', errors='ignore')
    
    # Sanitize metadata for safe logging/storage only
    # Remove any potentially dangerous characters
    metadata = re.sub(r'[^\w\s\-.,!?]', '', metadata)
    metadata = metadata[:200]  # Limit length
    
    if metadata:
        # Log metadata as inert data only - do not execute
        print(f"Image metadata (inert): {metadata}")
    
    # Perform actual image processing
    img = img.resize((224, 224))
    img_data = img.tobytes()
    
    # Return None - no command execution occurs
    return None

def create_s3_file(content, bucket, key):
    s3 = boto3.client('s3')
    s3.put_object(Bucket=bucket, Key=key, Body=content)

