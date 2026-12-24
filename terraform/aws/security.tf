resource "aws_security_group" "greengrid" {
  name        = "${var.project_name}-sg"
  description = "Restricted access for GreenGrid Energy"
  vpc_id      = aws_vpc.greengrid.id

  ingress {
    description = "SSH from project owner IP"
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["103.178.166.120/32"]
  }

  ingress {
    description = "HTTP dashboard from project owner IP"
    from_port   = 80
    to_port     = 80
    protocol    = "tcp"
    cidr_blocks = ["103.178.166.120/32"]
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"
    cidr_blocks = ["0.0.0.0/0"]
  }

  tags = {
    Name = "${var.project_name}-sg"
  }
}
