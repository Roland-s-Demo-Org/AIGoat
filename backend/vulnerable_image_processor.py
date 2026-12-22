import logging
import boto3
from PIL import Image
from io import BytesIO

logger = logging.getLogger(__name__)

ALLOWED_IMAGE_FORMATS = ('JPEG', 'PNG')
MAX_IMAGE_PIXELS = 50_000_000


def process_image(image_data):
    """Validate and normalise an uploaded image.

    Image metadata (including the ``comment`` field) is untrusted data. It is
    never interpreted, executed or returned to the caller. Returns ``None`` on
    success and raises ``ValueError`` when the data is not a valid JPEG/PNG.
    """
    try:
        img = Image.open(BytesIO(image_data), formats=ALLOWED_IMAGE_FORMATS)
        if img.width * img.height > MAX_IMAGE_PIXELS:
            raise ValueError('Image dimensions are too large')
        img = img.resize((224, 224))
        img.tobytes()
    except ValueError:
        raise
    except Exception:
        logger.warning('Rejected malformed image upload')
        raise ValueError('Invalid image data')
    return None

def create_s3_file(content, bucket, key):
    s3 = boto3.client('s3')
    s3.put_object(Bucket=bucket, Key=key, Body=content)

