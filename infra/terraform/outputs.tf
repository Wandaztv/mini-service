output "instance_id" {
  value = aws_instance.docker_host.id
}

output "public_ip" {
  value = aws_instance.docker_host.public_ip
}
