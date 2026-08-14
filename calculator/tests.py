from django.test import TestCase, Client
from .subnet_logic import calculate_subnet, get_ip_class
from .forms import SubnetForm


class SubnetLogicTests(TestCase):
    def test_basic_slash_24(self):
        result = calculate_subnet("192.168.1.10", 24)
        self.assertEqual(result["network_address"], "192.168.1.0")
        self.assertEqual(result["broadcast_address"], "192.168.1.255")
        self.assertEqual(result["subnet_mask"], "255.255.255.0")
        self.assertEqual(result["usable_hosts"], 254)

    def test_slash_30(self):
        result = calculate_subnet("10.0.0.5", 30)
        self.assertEqual(result["network_address"], "10.0.0.4")
        self.assertEqual(result["broadcast_address"], "10.0.0.7")
        self.assertEqual(result["usable_hosts"], 2)

    def test_slash_31(self):
        result = calculate_subnet("172.16.0.0", 31)
        self.assertEqual(result["usable_hosts"], 2)

    def test_ip_class_a(self):
        self.assertEqual(get_ip_class("10.1.1.1"), "A")

    def test_ip_class_b(self):
        self.assertEqual(get_ip_class("172.16.1.1"), "B")

    def test_ip_class_c(self):
        self.assertEqual(get_ip_class("192.168.1.1"), "C")


class SubnetFormTests(TestCase):
    def test_cidr_conversion(self):
        prefix = SubnetForm.mask_input_to_prefix("/24")
        self.assertEqual(prefix, 24)

    def test_mask_conversion(self):
        prefix = SubnetForm.mask_input_to_prefix("255.255.255.0")
        self.assertEqual(prefix, 24)

    def test_invalid_mask(self):
        prefix = SubnetForm.mask_input_to_prefix("255.255.100.0")
        self.assertIsNone(prefix)

    def test_invalid_cidr(self):
        prefix = SubnetForm.mask_input_to_prefix("/40")
        self.assertIsNone(prefix)


class SubnetViewTests(TestCase):
    def setUp(self):
        self.client = Client()

    def test_get_request(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)

    def test_post_valid_data(self):
        response = self.client.post("/", {"ip_address": "192.168.1.0", "mask_input": "/24"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "192.168.1.255")

    def test_post_invalid_ip(self):
        response = self.client.post("/", {"ip_address": "999.1.1.1", "mask_input": "/24"})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "not a valid IPv4 address")
