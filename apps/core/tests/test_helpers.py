from django.test import RequestFactory, SimpleTestCase, override_settings

from apps.core.net import client_ip


class ClientIpTests(SimpleTestCase):
    def setUp(self):
        self.factory = RequestFactory()

    def test_ignores_proxy_headers_by_default(self):
        request = self.factory.get("/", HTTP_X_FORWARDED_FOR="1.2.3.4", REMOTE_ADDR="10.0.0.1")
        self.assertEqual(client_ip(request), "10.0.0.1")

    @override_settings(TRUST_PROXY_IP_HEADERS=True)
    def test_uses_platform_headers_when_trusted(self):
        request = self.factory.get("/", HTTP_X_REAL_IP="5.6.7.8", HTTP_X_FORWARDED_FOR="1.2.3.4")
        self.assertEqual(client_ip(request), "5.6.7.8")
        request = self.factory.get("/", HTTP_X_FORWARDED_FOR=" 1.2.3.4 , 9.9.9.9")
        self.assertEqual(client_ip(request), "1.2.3.4")
        request = self.factory.get("/", REMOTE_ADDR="")
        self.assertIsNone(client_ip(request))
