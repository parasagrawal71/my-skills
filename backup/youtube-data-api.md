# YouTube Data API for Automated mode

An idea for the `video-notes` skill, not in use. In Automated mode, YouTube
often blocks cloud sessions. This official API can give the title, author,
length and description without `yt-dlp`.

It does not give the video or a transcript, so those can still be blocked.

1. Command, tested in a cloud session on 2026-12-26 with `part=snippet`:
   `curl -sS "https://www.googleapis.com/youtube/v3/videos?part=snippet,contentDetails&id=<id>" > details.json`
   The author is `channelTitle`. Chapters are the timestamps in the
   description, if it has any.
2. The key: in Google Cloud, enable YouTube Data API v3 and create an API key
   for public data, restricted to that API only.
3. Store the key as a network secret in the Claude cloud environment, never in
   this repo:
   - Secret type: Bearer
   - Allowed websites: `www.googleapis.com`
   - Path prefixes: `/youtube/v3/`
   - Header name: `X-goog-api-key`
   - Prefix: empty
4. The environment adds the key by itself, so the skill never needs to see it.
5. The skill text that used it is in commit `ed6575c`.
6. It works for YouTube only, not Instagram.
