terraform {
  required_version = ">= 1.4.0"
}

resource "terraform_data" "iac_vm" {
  input = "terraform-ansible-vm"

  provisioner "local-exec" {
    command = "multipass launch 24.04 --name terraform-ansible-vm --cpus 1 --memory 1G --disk 8G"
  }

  provisioner "local-exec" {
    when    = destroy
    command = "multipass delete terraform-ansible-vm || true"
  }
}

output "vm_name" {
  value = terraform_data.iac_vm.input
}
