from PIL import Image
import pytesseract

import boto3
import json
import base64
import os

from dotenv import load_dotenv


# LOAD ENV VARIABLES
load_dotenv()


# TESSERACT PATH
pytesseract.pytesseract.tesseract_cmd = (
    "C:\\Program Files\\Tesseract-OCR\\tesseract.exe"
)


# BEDROCK CLIENT
bedrock_runtime = boto3.client(
    service_name="bedrock-runtime",

    region_name=os.getenv("AWS_REGION"),

    aws_access_key_id=os.getenv("AWS_ACCESS_KEY_ID"),

    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY")
)


# ---------------------------------
# IMAGE PROCESSING FUNCTION
# ---------------------------------
def extract_text_from_image(image_path):

    try:

        image = Image.open(image_path)

        text = pytesseract.image_to_string(image)

        text = text.strip()

        # IF TEXT EXISTS → OCR PIPELINE
        if text and any(c.isalnum() for c in text):

            print(f"OCR text extracted from: {image_path}")

            return {
                "type": "text",
                "content": text
            }

        # OTHERWISE → BEDROCK VISION
        else:

            print(f"No OCR text found. Using Bedrock Vision for: {image_path}")

            image_description = analyze_image_with_bedrock(
                image_path
            )

            return {
                "type": "image",
                "content": image_description
            }

    except Exception as e:

        print(f"Error processing image {image_path}: {e}")

        return None


# ---------------------------------
# BEDROCK IMAGE ANALYSIS
# ---------------------------------
def analyze_image_with_bedrock(image_path):

    try:

        # READ IMAGE
        with open(image_path, "rb") as image_file:
            image_bytes = image_file.read()

        # CONVERT TO BASE64
        base64_image = base64.b64encode(
            image_bytes
        ).decode("utf-8")

        # DETECT IMAGE TYPE
        ext = image_path.split(".")[-1].lower()

        if ext == "png":
            media_type = "image/png"

        elif ext in ["jpg", "jpeg"]:
            media_type = "image/jpeg"

        else:
            media_type = "image/png"

        # REQUEST BODY
        body = {
            "anthropic_version": "bedrock-2023-05-31",

            "max_tokens": 500,

            "messages": [
                {
                    "role": "user",

                    "content": [

                        {
                            "type": "image",

                            "source": {
                                "type": "base64",

                                "media_type": media_type,

                                "data": base64_image
                            }
                        },

                        {
                            "type": "text",

                            "text": (
                                "Describe this image in detail. "
                                "If pests, insects, damages, "
                                "objects, vehicles, or scenes "
                                "are visible explain them clearly."
                            )
                        }
                    ]
                }
            ]
        }

        # CALL BEDROCK MODEL
        response = bedrock_runtime.invoke_model(

            modelId=os.getenv("BEDROCK_MODEL_ID"),

            body=json.dumps(body)
        )

        # PARSE RESPONSE
        response_body = json.loads(
            response["body"].read()
        )

        result = response_body["content"][0]["text"]

        print(f"Bedrock analysis completed: {image_path}")

        return result

    except Exception as e:

        print(f"Bedrock image analysis failed: {e}")

        return None