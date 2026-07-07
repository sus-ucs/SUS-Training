import io
import logging
import os
from urllib.parse import urlsplit
from typing import Optional

from odoo import api, models
from odoo.exceptions import UserError

from ..s3uri import S3Uri

_logger = logging.getLogger(__name__)

try:
    import boto3
    from botocore.exceptions import ClientError, EndpointConnectionError
except ImportError:
    boto3 = None
    ClientError = None
    EndpointConnectionError = None
    _logger.warning("boto3 is not installed. S3 storage will not work.")


class IrAttachment(models.Model):
    _inherit = "ir.attachment"

    # ---------------------------------------------------------
    # STORAGE REGISTRATION
    # ---------------------------------------------------------
    def _get_stores(self):
        return ["s3"] + super()._get_stores()

    # ---------------------------------------------------------
    # S3 CONNECTION
    # ---------------------------------------------------------
    @api.model
    def _get_s3_bucket(self, name: Optional[str] = None):
        if not boto3:
            raise UserError("boto3 library is required for S3 integration.")

        host = os.getenv("AWS_HOST")
        host = host.strip() if host else ""

        if host and not urlsplit(host).scheme:
            host = f"http://{host}"

        region_name = os.getenv("AWS_REGION") or None
        access_key = os.getenv("AWS_ACCESS_KEY_ID")
        secret_key = os.getenv("AWS_SECRET_ACCESS_KEY")
        bucket_env = os.getenv("AWS_BUCKETNAME")

        if not access_key or not secret_key:
            raise UserError("Missing AWS credentials")

        if not bucket_env and not name:
            raise UserError("AWS_BUCKETNAME is not configured")

        bucket_name = (name or bucket_env).format(db=self.env.cr.dbname)

        s3_params = {
            "aws_access_key_id": access_key,
            "aws_secret_access_key": secret_key,
        }

        if host:
            s3_params["endpoint_url"] = host
        if region_name:
            s3_params["region_name"] = region_name

        s3 = boto3.resource("s3", **s3_params)
        bucket = s3.Bucket(bucket_name)

        try:
            s3.meta.client.head_bucket(Bucket=bucket_name)

        except ClientError as e:
            code = e.response.get("Error", {}).get("Code")
            if code == "404":
                return self._create_s3_bucket(s3, bucket_name, region_name)
            raise UserError(f"S3 connection failed: {e}") from None

        except EndpointConnectionError as error:
            raise UserError(str(error)) from None

        return bucket

    # ---------------------------------------------------------
    # CREATE BUCKET
    # ---------------------------------------------------------
    def _create_s3_bucket(self, s3, bucket_name: str, region_name: Optional[str]):
        try:
            params = {"Bucket": bucket_name}
            if region_name:
                params["CreateBucketConfiguration"] = {
                    "LocationConstraint": region_name
                }
            return s3.create_bucket(**params)

        except ClientError as e:
            raise UserError(f"Bucket creation failed: {e}") from None

    # ---------------------------------------------------------
    # READ FILE (IMPORTANT FIX → MUST RETURN BYTES)
    # ---------------------------------------------------------
    @api.model
    def _store_file_read(self, fname: str):
        if fname.startswith("s3://"):
            s3uri = S3Uri(fname)

            try:
                bucket = self._get_s3_bucket(name=s3uri.bucket())
            except Exception:
                _logger.exception("S3 read failed")
                return b""

            try:
                buffer = io.BytesIO()
                bucket.download_fileobj(s3uri.item(), buffer)
                buffer.seek(0)
                return buffer.read()

            except ClientError:
                _logger.info("Missing file on S3: %s", fname)
                return b""

        return super()._store_file_read(fname)

    # ---------------------------------------------------------
    # WRITE FILE
    # ---------------------------------------------------------
    @api.model
    def _store_file_write(self, key: str, bin_data: bytes) -> str:
        location = self.env.context.get("storage_location") or self._storage()

        if location == "s3":
            bucket = self._get_s3_bucket()
            filename = f"s3://{bucket.name}/{key}"

            try:
                buffer = io.BytesIO(bin_data)
                bucket.Object(key).upload_fileobj(buffer)

                return filename

            except ClientError as error:
                _logger.exception("S3 upload failed")
                raise UserError(f"Upload failed: {error}") from None

        return super()._store_file_write(key, bin_data)

    # ---------------------------------------------------------
    # DELETE FILE
    # ---------------------------------------------------------
    @api.model
    def _store_file_delete(self, fname: str):
        if fname.startswith("s3://"):
            try:
                s3uri = S3Uri(fname)

                if s3uri.bucket() != os.getenv("AWS_BUCKETNAME"):
                    return

                bucket = self._get_s3_bucket()
                bucket.Object(s3uri.item()).delete()

                _logger.info("Deleted from S3: %s", fname)

            except ClientError:
                _logger.exception("S3 delete failed")

            return

        return super()._store_file_delete(fname)