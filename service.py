from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path
from resources import ResourceManager

from botocore.exceptions import ClientError


async def get_gnews(db: Session, resources: ResourceManager):

    import requests

    headers = {}
    params = None
    json_data = None
    apiResponse = requests.get(
        "https://gnews.io/api/v4/top-headlines?token=750140cdc763cfaf6f9d306f27b0a6cc",
        headers=headers,
        params=params,
        json=json_data,
    )
    apis = apiResponse.json()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"apis": apis},
    }
    return res


async def get_reddit_news(db: Session, resources: ResourceManager):

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {},
    }
    return res


async def post_document_upload_image(
    db: Session, resources: ResourceManager, document: UploadFile
):

    # S3 Upload Operation - User Provisioned (Direct SDK)
    try:
        # Get credentials from ResourceManager
        resource_info = resources.get_resource_by_alias(
            "resource_storage_e4588168b79c427199b02591c1032fe9"
        )
        credentials = resource_info["credentials"]

        # Initialize S3 client with user-provided credentials
        s3_client = boto3.client(
            "s3",
            aws_access_key_id=credentials.get("aws_access_key_id"),
            aws_secret_access_key=credentials.get("aws_secret_access_key"),
            region_name=credentials.get("region", "us-east-1"),
        )

        # Upload file to S3 bucket - stream without loading into memory
        await document.seek(0)  # Reset file pointer
        object_key = document.filename

        # Get bucket name from credentials
        bucket_name = credentials.get("bucket_name", "None")

        # Use underlying file object for streaming (boto3 handles chunked reads)
        s3_client.put_object(
            Bucket=bucket_name,
            Key=object_key,
            Body=document.file,
            ContentType="application/octet-stream",
            StorageClass="STANDARD",
            Metadata={},
        )
        presigned_url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket_name, "Key": object_key},
            ExpiresIn=3600,
        )
        presigned_url = s3_client.generate_presigned_url(
            "get_object",
            Params={"Bucket": bucket_name, "Key": object_key},
            ExpiresIn=3600,
        )

        document_url = {
            "file_key": object_key,
            "file_url": presigned_url,
            "size": getattr(document.file, "size", None)
            or document.file.spool_max_size,
            "etag": put_response.get("ETag", "").strip('"'),
            "content_type": content_type,
            "expires_in": expires_in,
        }
    except ClientError as e:
        document_url = {"success": False, "error": str(e)}

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"document_url": document_url},
    }
    return res
