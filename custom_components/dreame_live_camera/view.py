"""Token-protected stream source for HomeKit, go2rtc and ffmpeg.

ffmpeg-based consumers cannot send HA credentials, so the URL carries a random
per-entry token instead. Unlike previews, opening this stream starts the camera;
it stops through the usual viewer and session-limit rules.
"""
import hmac
import secrets

from aiohttp import web
from homeassistant.components.http import HomeAssistantView
from homeassistant.core import callback
from homeassistant.helpers.http import KEY_HASS

from .const import CONF_STREAM_TOKEN, DOMAIN
from .stream import mjpeg_response


def new_token():
    return secrets.token_urlsafe(24)


def stream_path(entry_id, token):
    return f"/api/{DOMAIN}/{entry_id}/{token}/stream.mjpeg"


@callback
def async_register_view(hass):
    key = f"{DOMAIN}_view"
    if not hass.data.get(key):
        hass.http.register_view(StreamView())
        hass.data[key] = True


class StreamView(HomeAssistantView):
    url = f"/api/{DOMAIN}/{{entry_id}}/{{token}}/stream.mjpeg"
    name = f"api:{DOMAIN}:stream"
    requires_auth = False

    async def get(self, request, entry_id, token):
        hass = request.app[KEY_HASS]
        entry = hass.config_entries.async_get_entry(entry_id)
        expected = entry.data.get(CONF_STREAM_TOKEN, "") if entry and entry.domain == DOMAIN else ""
        if not expected or not hmac.compare_digest(token.encode(), expected.encode()):
            raise web.HTTPNotFound
        manager = getattr(entry, "runtime_data", None)
        if manager is None:
            raise web.HTTPServiceUnavailable
        return await mjpeg_response(manager, request, autostart=True)
