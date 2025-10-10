"""Main application logic for ZDDNS."""

import logging
import time
from typing import Dict, Optional, Union

from zddns.cloudflare import CloudflareDNS, CloudflareError
from zddns.config import ConfigError, load_config
from zddns.ip_discovery import IPDiscoveryError, get_external_ip

logger = logging.getLogger(__name__)


class ZDDNSApp:
    """Main application class for ZDDNS."""

    def __init__(self, config_path: Optional[str] = None):
        """
        Initialize the ZDDNS application.

        Args:
            config_path: Path to the configuration file. If None, uses the default path.

        Raises:
            ConfigError: If the configuration file is invalid or missing.
        """
        self.config = load_config(config_path)
        self.cf_config = self.config["cloudflare"]
        self.ip_providers = self.config["ip_providers"]
        self.check_interval = self.config["check_interval"]

        self.cf_client = CloudflareDNS(
            api_token=self.cf_config["api_token"],
            zone_id=self.cf_config["zone_id"],
        )

        self.current_ip: Optional[str] = None

    def update_dns_once(self) -> bool:
        """
        Perform a single DNS update.

        Returns:
            True if the update was successful or not needed, False otherwise.
        """
        try:
            # Get the external IP
            ip_address = get_external_ip(self.ip_providers)

            # If the IP hasn't changed, no need to update
            if self.current_ip == ip_address:
                logger.info(f"IP address unchanged: {ip_address}")
                return True

            # Update the DNS record
            self.cf_client.update_record_by_name(
                record_name=self.cf_config["record_name"],
                ip_address=ip_address,
                ttl=self.cf_config.get("ttl", 1),
                proxied=self.cf_config.get("proxied", False),
            )

            # Update the current IP
            self.current_ip = ip_address
            return True

        except (IPDiscoveryError, CloudflareError) as e:
            logger.error(f"Failed to update DNS: {e}")
            return False

    def run(self, once: bool = False) -> None:
        """
        Run the ZDDNS application.

        Args:
            once: If True, run once and exit. If False, run continuously.
        """
        if once:
            logger.info("Running ZDDNS once")
            self.update_dns_once()
            return

        logger.info(
            f"Starting ZDDNS with check interval of {self.check_interval} seconds"
        )

        while True:
            try:
                self.update_dns_once()
            except Exception as e:
                logger.exception(f"Unexpected error: {e}")

            logger.debug(f"Sleeping for {self.check_interval} seconds")
            time.sleep(self.check_interval)

    def get_current_ip(self) -> str:
        """
        Get the current external IP address.

        Returns:
            The current external IP address.

        Raises:
            IPDiscoveryError: If the IP address could not be discovered.
        """
        return get_external_ip(self.ip_providers)
