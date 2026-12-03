# 0.3.1.2 (fork)

- The camera entity always reports "on". Home Assistant refused live views of a
  camera that was off ("Camera ... is off"), so opening the entity could never
  reach the stream source. The `streaming` state and `status` show whether the
  camera actually runs; `camera.turn_on`/`turn_off` and the buttons still work.
- Previews show a placeholder while the camera is off or starting
  (`tools/render_placeholders.py`) instead of no image.
- Opening the live view in Home Assistant now starts the camera.

# 0.3.1.1 (fork)

- Add a stream source for HomeKit, go2rtc and other ffmpeg-based consumers:
  `http://127.0.0.1:<port>/api/dreame_live_camera/<entry_id>/<token>/stream.mjpeg`.
  It needs no HA login; a random per-entry token protects it.
- Opening the stream source starts the camera (unlike previews and snapshots).
  It stops through the existing rules: two seconds after the last viewer, or at
  the session limit.
- Existing entries get their token on the first start after the update.

# 0.3.1.3 (fork)

- Back to the original apart from one addition: opening the live view in Home
  Assistant starts the camera. Until the first frame arrives, the live view
  shows a "starting" placeholder.
- Removed the token-protected stream source of 0.3.1.1 (it was only for
  HomeKit). Because of it Home Assistant tried WebRTC/HLS, which cannot play the
  MJPEG stream, so the live view stayed black.
- The entity always reports "on" (otherwise the live view is not offered); the
  `streaming` state and `status` show whether the camera runs. Previews show a
  "camera off" or "starting" placeholder (`tools/render_placeholders.py`).
- A `stream_token` left in existing entries by 0.3.1.1/0.3.1.2 is ignored.

# 0.3.1

- Complete LAN startup with the native SDK's separate start-play request after
  the typed connection start. A repeated typed start is not equivalent.
- Fix connections that authenticate and acknowledge startup but deliver no video.
- Keep automatic relay fallback, session limits, existing settings and entity IDs.
- Restart Home Assistant after installing this update.

# 0.3.0

- Prefer direct LAN video and automatically try the cloud relay if LAN signaling,
  media or decoding fails, including a connection that produces no first frame.
- Close the failed receiver and decoder before switching transports. Retain the
  original session limit, viewer cleanup and protection of a phone-owned session.
- Report `cloud_relay`, relay byte counts and a safe fallback reason in camera
  attributes. Signed URLs, PINs and video are never logged or saved.
- Restart Home Assistant after installing this update. Existing settings and
  entity IDs are preserved.

# 0.2.1

- Fix shutdown cleanup running on the wrong thread by registering an async Home Assistant stop listener.
- Await the existing camera cleanup without starting a camera session or changing entity IDs.
- Restart Home Assistant after installing this update. Existing settings are preserved.
