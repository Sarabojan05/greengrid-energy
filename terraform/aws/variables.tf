variable "project_name" {
  description = "GreenGrid Energy project name"
  type        = string
  default     = "sarabojan-greengrid"
}

variable "owner_name" {
  description = "Project owner"
  type        = string
  default     = "Sarabojan"
}

variable "aws_region" {
  description = "AWS deployment region"
  type        = string
  default     = "ap-south-1"
}

variable "instance_type" {
  description = "EC2 instance type"
  type        = string
  default     = "t3.micro"
}

variable "ssh_key_name" {
  description = "Existing AWS SSH key pair"
  type        = string
  default     = "greengrid-energy-aws-participant21"
}
