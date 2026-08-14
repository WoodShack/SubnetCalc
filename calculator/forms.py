import ipaddress
from django import forms


class SubnetForm(forms.Form):
    ip_address = forms.CharField(
        label="IPv4 Address",
        max_length=15,
        widget=forms.TextInput(attrs={"placeholder": "192.168.1.0"}),
    )
    mask_input = forms.CharField(
        label="CIDR or Subnet Mask",
        max_length=18,
        widget=forms.TextInput(attrs={"placeholder": "/24 or 255.255.255.0"}),
    )

    def clean_ip_address(self):
        value = self.cleaned_data["ip_address"].strip()
        try:
            ipaddress.IPv4Address(value)
        except ValueError:
            raise forms.ValidationError("That is not a valid IPv4 address.")
        return value

    def clean_mask_input(self):
        value = self.cleaned_data["mask_input"].strip()
        prefix = self.mask_input_to_prefix(value)
        if prefix is None:
            raise forms.ValidationError(
                "Enter a valid CIDR value like /24 or a subnet mask like 255.255.255.0."
            )
        return value

    @staticmethod
    def mask_input_to_prefix(value):
        value = value.strip()
        if value.startswith("/"):
            value = value[1:]
        if value.isdigit():
            prefix = int(value)
            if 0 <= prefix <= 32:
                return prefix
            return None
        try:
            mask = ipaddress.IPv4Address(value)
        except ValueError:
            return None
        mask_int = int(mask)
        binary_str = format(mask_int, "032b")
        if "01" in binary_str:
            return None
        return binary_str.count("1")
