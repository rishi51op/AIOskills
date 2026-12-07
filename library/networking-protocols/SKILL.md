---
name: networking-protocols
description: networking tcp udp http https dns websocket tls proxy nginx caddy cors firewall ports troubleshooting
---
# Networking Protocols

## Workflow
1. Map client, proxy, DNS, firewall, and upstream hops.
2. inspect headers, status codes, TLS handshakes, and sockets.
3. isolate failure layer (DNS, TCP, TLS, HTTP, CORS).
4. apply minimal clean config fix.
5. verify connectivity end-to-end.

## When to Use
- Debugging HTTP/HTTPS, CORS, WebSocket, reverse proxy (Nginx/Caddy), DNS, or local port issues
- Designing resilient network clients, retries, and proxy configurations

## Core Practices & Standards
- Debug bottom-up by layer: DNS resolution -> TCP port reachability -> TLS cert/SNI -> HTTP headers/CORS -> app payload.
- Set explicit connect and read timeouts on every network call to prevent hung processes.
- Configure WebSocket upgrade headers, proxy timeouts, and strict CORS origins explicitly.

## Deliverables & Verification Checklist
- [ ] Connectivity verified with curl/probe across actual hostnames and TLS
- [ ] Timeouts, retries, and error statuses handled cleanly
- [ ] No overly permissive firewall or wildcard credentialed CORS rules

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `networking http nginx debugging skill`
- `websocket tls proxy skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
