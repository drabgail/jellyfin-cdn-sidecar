# jellyfin-cdn-sidecar

A lightweight authentication sidecar for Jellyfin, designed to gate media stream access via a reverse proxy (e.g. Nginx Proxy Manager) without routing media traffic through Cloudflare or similar proxies.

## How it works

When a client requests media, the reverse proxy calls this sidecar's `/validate` endpoint before serving the content. The sidecar extracts the Jellyfin token from the request and verifies it against the Jellyfin API. If valid, the media request proceeds. If not, it is rejected.
