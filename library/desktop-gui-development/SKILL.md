---
name: desktop-gui-development
description: desktop gui electron tauri pyqt pyside tkinter qt wpf dotnet installer packaging windows macos linux
---
# Desktop Gui Development

## Workflow
1. Define target OS platforms and window workflows.
2. separate UI thread from background I/O/compute.
3. build responsive layouts and keyboard shortcuts.
4. handle native file dialogs and config persistence.
5. package and test standalone installer.

## When to Use
- Building desktop applications for Windows, macOS, or Linux (Electron, Tauri, PyQt, Tkinter, .NET)
- Packaging Python/JS apps into standalone executables and installers

## Core Practices & Standards
- Keep long-running work off the UI event loop using workers/async threads so the window never freezes.
- Store user settings in OS-standard app-data directories rather than the executable folder.
- Test DPI scaling (125%/150% on Windows), dark/light contrast, and clean uninstall behavior.

## Deliverables & Verification Checklist
- [ ] UI remains responsive during heavy background tasks
- [ ] Tested on clean machine/environment without dev dependencies
- [ ] Shortcuts, error dialogs, and high-DPI rendering verified

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `desktop gui tauri electron skill`
- `python pyqt tkinter packaging skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
