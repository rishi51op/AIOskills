---
name: game-development
description: game development unity unreal multiplayer dev godot html5 canvas phaser socketio physics state sync
---
# Game Development

## Workflow
1. Define mechanics.
2. prototype.
3. test game state and networking.
4. measure performance.

## When to Use
- Building browser, 2D, 3D, or real-time multiplayer games (card games, arcade, Unity/Godot)
- Designing game loops, authoritative server state, physics, and audio feedback

## Core Practices & Standards
- Keep core game state deterministic and authoritative on the server for multiplayer games to prevent desync/cheating.
- Separate rendering/UI from game logic and tick/update loops.
- Profile frame times, network payload sizes, reconnect handling, and latency edge cases early.

## Deliverables & Verification Checklist
- [ ] Core game loop, win/loss rules, and edge turns tested thoroughly
- [ ] Disconnect/reconnect and invalid move handling verified in multiplayer
- [ ] Frame rate and asset loading meet target device budgets

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `game development godot unity skill`
- `multiplayer socketio game state skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
