---
name: robotics
description: robotics electronics embedded hardware arduino esp32 raspberry pi firmware sensors pwm electrical safety circuits
---
# Robotics

## Workflow
1. Identify hardware constraints.
2. simulate first.
3. follow electrical and mechanical safety.
4. validate behavior.

## When to Use
- Designing embedded firmware, sensor/actuator circuits, robotics control loops, or electrical layouts
- Simulating wiring, power budgets, and safety interlocks before hardware assembly

## Core Practices & Standards
- Verify voltage levels, current ratings, fusing, grounding, and thermal limits before powering hardware.
- Follow strict electrical safety standards (lockout/isolation, mains separation, proper insulation).
- Simulate control loops and test hardware incrementally with current-limited supplies and emergency stops.

## Deliverables & Verification Checklist
- [ ] Power budget, pinouts, and voltage compatibility verified
- [ ] Electrical and mechanical safety precautions explicitly included
- [ ] Fail-safe/emergency stop behavior tested

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `embedded robotics firmware skill`
- `electronics arduino esp32 skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
