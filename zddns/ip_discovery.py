"""External IP address discovery functionality."""

import logging
import random
from typing import List

import requests
from requests.exceptions import RequestException

logger = logging.getLogger(__name__)


class IPDiscoveryError(Exception):
    """Exception raised when IP discovery fails."""


def get_external_ip(providers: List[str]) -> str:
    """
    Discover the external IP address using one of the provided services.

    Args:
        providers: List of URLs that return the external IP address.

    Returns:
        The external IP address as a string.

    Raises:
        IPDiscoveryError: If the IP address could not be discovered.
    """
    if not providers:
        raise IPDiscoveryError("No IP providers specified")

    # Shuffle the providers to distribute load
    random_providers = providers.copy()
    random.shuffle(random_providers)

    errors = []

    for provider in random_providers:
        try:
            logger.debug("Attempting to get IP from %s", provider)
            response = requests.get(provider, timeout=10)
            response.raise_for_status()

            ip = response.text.strip()
            logger.debug("Got IP: %s", ip)

            # Basic validation of IP format
            if is_valid_ip(ip):
                return ip
            logger.warning("Invalid IP format received from %s: %s", provider, ip)
            errors.append(f"Invalid IP format from {provider}: {ip}")
        except RequestException as e:
            logger.warning("Failed to get IP from %s: %s", provider, e)
            errors.append(f"Error from {provider}: {e}")
        except (ValueError, TypeError) as e:
            logger.warning("Data error from %s: %s", provider, e)
            errors.append(f"Data error from {provider}: {e}")
        except (IOError, ConnectionError) as e:
            logger.warning("Connection error from %s: %s", provider, e)
            errors.append(f"Connection error from {provider}: {e}")

    # If we get here, all providers failed
    error_msg = "Failed to discover external IP address. Errors:\n" + "\n".join(errors)
    logger.error(error_msg)
    raise IPDiscoveryError(error_msg)


def is_valid_ip(ip: str) -> bool:
    """
    Perform basic validation of an IPv4 or IPv6 address.

    Args:
        ip: The IP address to validate.

    Returns:
        True if the IP appears to be valid, False otherwise.
    """
    # Very basic validation - just check if it looks like an IP address
    # For a production app, consider using the ipaddress module for proper validation

    # Check for IPv4
    if all(part.isdigit() and 0 <= int(part) <= 255 for part in ip.split(".")):
        return len(ip.split(".")) == 4

    # Check for IPv6 (very basic check)
    if ":" in ip:
        return len(ip) >= 2  # Very minimal check

    return False
