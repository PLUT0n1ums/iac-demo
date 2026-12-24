# Terraform and Ansible Infrastructure as Code

## Project Overview

This project demonstrates Infrastructure as Code using Terraform,
Multipass, and Ansible.

## Architecture

1. Terraform uses the built-in terraform_data resource and local-exec
   provisioner to create an Ubuntu 24.04 virtual machine using Multipass.
2. An SSH key provides secure access to the virtual machine.
3. Ansible connects to the VM over SSH.
4. Ansible installs Nginx, deploys a custom HTML page, and ensures
   that the Nginx service is enabled and running.

## Requirements

- macOS
- Terraform
- Multipass
- Ansible
- SSH key pair

## Deployment

Initialize Terraform:

    terraform init

Validate the configuration:

    terraform validate

Review the infrastructure plan:

    terraform plan

Create the VM:

    terraform apply

Configure the Ansible inventory using inventory.ini.example as a template.

Test connectivity:

    ansible all -i inventory.ini -m ping

Run the Ansible playbook:

    ansible-playbook -i inventory.ini playbook.yml

## Verification

Check the VM:

    multipass list

Check the Nginx website:

    curl http://YOUR_VM_IP

## Cleanup

To remove the VM through Terraform:

    terraform destroy

## Result

The project successfully creates an Ubuntu virtual machine and
configures an Nginx web server hosting a custom HTML page.
