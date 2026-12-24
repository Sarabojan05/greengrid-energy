output "vpc_id" {
  value = aws_vpc.greengrid.id
}

output "public_subnet_id" {
  value = aws_subnet.public.id
}

output "ec2_instance_id" {
  value = aws_instance.greengrid.id
}

output "ec2_public_ip" {
  value = aws_instance.greengrid.public_ip
}

output "s3_bucket_name" {
  value = aws_s3_bucket.greengrid.bucket
}
