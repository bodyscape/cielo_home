import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import aiohttp
from homeassistant.exceptions import ConfigEntryNotReady

from custom_components.cielo_home import async_setup_entry
from custom_components.cielo_home.cielohome import CieloHome


class SetupNetworkErrorTest(unittest.IsolatedAsyncioTestCase):
    async def test_network_error_retries_setup(self):
        entry = SimpleNamespace(
            data=dict.fromkeys(
                ["access_token", "refresh_token", "session_id", "user_id", "x_api_key"],
                "x",
            )
        )
        session = MagicMock()
        session.return_value.__aenter__.side_effect = aiohttp.ClientConnectionError(
            "Timeout while contacting DNS servers"
        )
        with patch("custom_components.cielo_home.cielohome.ClientSession", session):
            self.assertFalse(await CieloHome(None, entry).async_refresh_token())
            with self.assertRaises(ConfigEntryNotReady):
                await async_setup_entry(MagicMock(data={}), entry)


if __name__ == "__main__":
    unittest.main()
