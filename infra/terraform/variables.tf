variable "aws_region" { default = "us-east-1" }
variable "instance_type" { default = "t3.micro" }
variable "key_name" { description = "Name of existing AWS key pair" }
variable "ami_id" { description = "Ubuntu AMI id for region - set per-region" }
