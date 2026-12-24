resource "aws_s3_bucket" "greengrid" {
  bucket_prefix = "${var.project_name}-storage-"

  tags = {
    Name = "${var.project_name}-storage"
  }
}

resource "aws_s3_bucket_versioning" "greengrid" {
  bucket = aws_s3_bucket.greengrid.id

  versioning_configuration {
    status = "Enabled"
  }
}

resource "aws_s3_bucket_server_side_encryption_configuration" "greengrid" {
  bucket = aws_s3_bucket.greengrid.id

  rule {
    apply_server_side_encryption_by_default {
      sse_algorithm = "AES256"
    }
  }
}

resource "aws_s3_bucket_public_access_block" "greengrid" {
  bucket = aws_s3_bucket.greengrid.id

  block_public_acls       = true
  block_public_policy     = true
  ignore_public_acls      = true
  restrict_public_buckets = true
}
