import unittest
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

import aiohttp
from homeassistant.exceptions import ConfigEntryNotReady

from custom_components.cielo_home import async_setup_entry
from custom_components.cielo_home.cielohome import CieloHome
from custom_components.cielo_home.config_flow import OptionsFlowHandler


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


class OptionsFlowReloadTest(unittest.IsolatedAsyncioTestCase):
    async def test_changed_options_reload_the_entry(self):
        entry = SimpleNamespace(entry_id="1", data={})
        flow = OptionsFlowHandler()
        flow.hass = MagicMock()
        with patch.object(OptionsFlowHandler, "config_entry", entry):
            await flow.async_step_init(
                {"force_connection_source": True, "connection_source": True}
            )
        flow.hass.config_entries.async_schedule_reload.assert_called_once_with("1")


if __name__ == "__main__":
    unittest.main()
