"""MJPEG multipart output shared by the HA camera view and the stream source."""
import asyncio

from aiohttp import web


async def mjpeg_response(manager, request, autostart=False):
    if not manager.active and not autostart:
        raise web.HTTPServiceUnavailable(text="Turn on the live camera first")
    # Count as a viewer before starting, so the idle timer never ends a
    # session that this request is about to watch.
    key = manager.viewer_open()
    response = web.StreamResponse(headers={"Content-Type":"multipart/x-mixed-replace; boundary=frame", "Cache-Control":"no-store"})
    try:
        if not manager.active:
            try:
                await manager.async_start()
            except Exception:
                raise web.HTTPServiceUnavailable(text="Camera could not be started") from None
        await response.prepare(request)
        previous = -1
        while manager.active:
            async with manager.condition:
                await asyncio.wait_for(manager.condition.wait_for(lambda:manager.frames != previous or not manager.active), 20)
            if not manager.active:
                break
            image, previous = manager.image, manager.frames
            if image:
                part = f"--frame\r\nContent-Type: image/jpeg\r\nContent-Length: {len(image)}\r\n\r\n".encode() + image + b"\r\n"
                await asyncio.wait_for(response.write(part), 5)
    except (ConnectionError, TimeoutError):
        pass
    finally:
        manager.viewer_close(key)
    return response
