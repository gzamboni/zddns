"""Tests for the IP discovery functionality."""

import unittest
from unittest.mock import MagicMock, patch

from zddns.ip_discovery import IPDiscoveryError, get_external_ip, is_valid_ip


class TestIPDiscovery(unittest.TestCase):
    """Test cases for IP discovery functionality."""

    def test_is_valid_ip(self) -> None:
        """Test IP validation."""
        # Valid IPv4 addresses
        self.assertTrue(is_valid_ip("192.168.1.1"))
        self.assertTrue(is_valid_ip("8.8.8.8"))
        self.assertTrue(is_valid_ip("255.255.255.255"))
        
        # Invalid IPv4 addresses
        self.assertFalse(is_valid_ip("256.256.256.256"))
        self.assertFalse(is_valid_ip("192.168.1"))
        self.assertFalse(is_valid_ip("192.168.1.1.1"))
        self.assertFalse(is_valid_ip("not-an-ip"))
        
        # Basic IPv6 validation (very simple check in our implementation)
        self.assertTrue(is_valid_ip("2001:db8::1"))

    @patch("zddns.ip_discovery.requests.get")
    def test_get_external_ip_success(self, mock_get: MagicMock) -> None:
        """Test successful IP discovery."""
        # Mock response
        mock_response = MagicMock()
        mock_response.text = "192.168.1.1\n"
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response
        
        # Test with a single provider
        ip = get_external_ip(["https://api.ipify.org"])
        self.assertEqual(ip, "192.168.1.1")
        
        # Verify the request was made
        mock_get.assert_called_once()

    @patch("zddns.ip_discovery.requests.get")
    def test_get_external_ip_failure(self, mock_get: MagicMock) -> None:
        """Test IP discovery failure."""
        # Mock response to raise an exception
        mock_get.side_effect = Exception("Connection error")
        
        # Test with a single provider
        with self.assertRaises(IPDiscoveryError):
            get_external_ip(["https://api.ipify.org"])

    @patch("zddns.ip_discovery.requests.get")
    def test_get_external_ip_invalid_response(self, mock_get: MagicMock) -> None:
        """Test IP discovery with invalid response."""
        # Mock response with invalid IP
        mock_response = MagicMock()
        mock_response.text = "not-an-ip"
        mock_response.raise_for_status = MagicMock()
        mock_get.return_value = mock_response
        
        # Test with a single provider
        with self.assertRaises(IPDiscoveryError):
            get_external_ip(["https://api.ipify.org"])

    def test_get_external_ip_no_providers(self) -> None:
        """Test IP discovery with no providers."""
        with self.assertRaises(IPDiscoveryError):
            get_external_ip([])


if __name__ == "__main__":
    unittest.main()