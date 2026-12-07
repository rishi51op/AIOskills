#!/usr/bin/env python3
"""Build and sync catalog.json and library/*/SKILL.md files (UTF-8 safe, stdlib only).

Preserves all 32 original skills and extends the library to 54 comprehensive skills.
Run `python build.py --check` to verify sync without overwriting files.
"""
import argparse
import json
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent

SKILLS = {
  "video-editing": {
    "keywords": "video editing montage ffmpeg subtitles color grading premiere davinci capcut trim render audio sync codecs mp4 shorts reels",
    "steps": "Inspect source media and target format; plan cuts and audio; use available editor or FFmpeg; verify sync, resolution and export.",
    "when_to_use": [
      "Editing raw footage, reels, shorts, tutorials, or long-form YouTube videos",
      "Automating cuts, captions, resizing, or transcoding with FFmpeg"
    ],
    "practices": [
      "Keep original source media unmodified and work on copies or non-destructive timelines.",
      "Match frame rate, aspect ratio (16:9, 9:16, 1:1), and loudness targets (-14 LUFS for YouTube).",
      "Verify subtitle timing, contrast, and safe margins for mobile playback."
    ],
    "checklist": [
      "Audio and video stay in sync from start to finish",
      "No dropped frames, clipped audio, or unintended black frames",
      "Target codec, bitrate, and resolution match the publishing platform"
    ],
    "github_queries": [
      "ffmpeg video editing skill",
      "video subtitles automation skill"
    ],
    "origin": "original"
  },
  "animation": {
    "keywords": "animation motion graphics blender 2d 3d after effects keyframes rigging lottie svg css canvas render",
    "steps": "Storyboard keyframes; choose tools; establish timing and easing; render a preview; verify continuity.",
    "when_to_use": [
      "Creating 2D/3D animations, explainer motion graphics, UI micro-interactions, or Blender scenes",
      "Planning storyboards, timing curves, camera movements, and render pipelines"
    ],
    "practices": [
      "Block major poses and timing before polishing secondary motion or shaders.",
      "Use consistent frame rates (24/30/60 fps) and easing curves to avoid robotic motion.",
      "Test low-resolution playblasts before committing to full renders."
    ],
    "checklist": [
      "Storyboard beats match script or audio cues",
      "No clipping, gimbal lock, or abrupt cuts between shots",
      "Final export preserves alpha channel or target compression settings"
    ],
    "github_queries": [
      "blender animation skill",
      "motion graphics lottie skill"
    ],
    "origin": "original"
  },
  "youtube-script": {
    "keywords": "youtube script shorts voiceover storytelling hindi video hook retention pacing narration teleprompter explainer reels",
    "steps": "Identify audience and hook; verify factual claims; draft narration and scene beats; check duration and originality.",
    "when_to_use": [
      "Writing long-form YouTube scripts, YouTube Shorts, Instagram Reels, or voiceover explainers",
      "Structuring engaging hooks, narrative arcs, and clear calls to action"
    ],
    "practices": [
      "Open with a clear hook in the first 3-5 seconds that states the stakes or payoff.",
      "Separate spoken narration from visual B-roll/on-screen text cues for easy editing.",
      "Verify all numbers, dates, and quotes from primary sources before locking the script."
    ],
    "checklist": [
      "Estimated read time matches target duration (~130-150 words/min for Hindi/English narration)",
      "Every factual claim is verified or clearly labeled as an estimate",
      "Original phrasing without plagiarizing existing scripts"
    ],
    "github_queries": [
      "youtube script writing skill",
      "content creator storytelling skill"
    ],
    "origin": "original"
  },
  "seo": {
    "keywords": "seo keywords search optimization metadata youtube engine sitemap schema meta tags ctr tags analytics organic traffic",
    "steps": "Identify search intent; research relevant terms; write accurate titles and descriptions; measure results without promising rankings.",
    "when_to_use": [
      "Optimizing websites, blog articles, documentation, or YouTube videos for discoverability",
      "Auditing page metadata, headings, internal links, and structured data"
    ],
    "practices": [
      "Align content structure with real user search intent rather than keyword stuffing.",
      "Ensure clean URL slugs, unique title/meta descriptions, semantic headings, and fast page load.",
      "Track impressions, CTR, and conversions objectively without guaranteeing specific rankings."
    ],
    "checklist": [
      "Title tags, meta descriptions, and canonical URLs are accurate and non-duplicate",
      "Heading hierarchy (H1-H3) and alt text are complete",
      "Sitemap, robots.txt, and structured data validate cleanly"
    ],
    "github_queries": [
      "seo technical audit skill",
      "youtube seo metadata skill"
    ],
    "origin": "original"
  },
  "software-development": {
    "keywords": "software making coding programming architecture code developer engineering fullstack clean code modular design patterns cli libraries",
    "steps": "Gather requirements; design interfaces; implement incrementally; test and document.",
    "when_to_use": [
      "Building new applications, libraries, CLI tools, or complex software features",
      "Translating requirements into clean, maintainable, tested code across any language"
    ],
    "practices": [
      "Decompose problems into small cohesive modules with clear interfaces and minimal side effects.",
      "Prefer readability, explicit error handling, and standard library solutions over unnecessary complexity.",
      "Write incremental commits/changes and verify each piece with automated tests before moving on."
    ],
    "checklist": [
      "Requirements and edge cases are covered with clear error handling",
      "No hardcoded secrets, dead code, or silent exception swallowing",
      "Build, lint, type-check, and tests pass with reproducible steps"
    ],
    "github_queries": [
      "software engineering clean code skill",
      "coding architecture patterns skill"
    ],
    "origin": "original"
  },
  "app-development": {
    "keywords": "app making android ios mobile flutter react native kotlin swift expo apk ipa push notifications offline storage",
    "steps": "Define screens and data model; select stack; implement permissions and validation; test on target devices.",
    "when_to_use": [
      "Designing or building Android, iOS, Flutter, or React Native mobile applications",
      "Handling navigation, local persistence, permissions, and device compatibility"
    ],
    "practices": [
      "Design offline-tolerant state management and graceful handling of slow/flaky networks.",
      "Request runtime permissions minimally and explain why each permission is needed.",
      "Separate UI components from platform APIs and business logic for easier testing."
    ],
    "checklist": [
      "App handles screen rotation, small/large displays, and safe areas cleanly",
      "Permissions, deep links, and form validations are tested",
      "Release build configuration excludes debug flags and test credentials"
    ],
    "github_queries": [
      "flutter mobile development skill",
      "react native android ios skill"
    ],
    "origin": "original"
  },
  "web-development": {
    "keywords": "website frontend backend html css javascript django web html5 css3 js typescript react nextjs vue tailwind php node express flask fastapi fullstack",
    "steps": "Design responsive UI and API; implement accessible components; test functionality and security.",
    "when_to_use": [
      "Building responsive websites, web apps, landing pages, dashboards, or full-stack portals",
      "Connecting frontend interfaces with backend endpoints, authentication, and storage"
    ],
    "practices": [
      "Use semantic HTML, responsive CSS layouts, and keyboard/screen-reader accessibility (WCAG).",
      "Validate and sanitize all user input on both client and server; protect against XSS, CSRF, and SQLi.",
      "Minimize bundle bloat, optimize images/assets, and handle loading/error states cleanly."
    ],
    "checklist": [
      "Responsive layout verified across mobile, tablet, and desktop viewports",
      "API calls handle timeouts, validation errors, and unauthorized states",
      "Zero console errors and verified browser/HTTP functionality"
    ],
    "github_queries": [
      "web development frontend backend skill",
      "fullstack react tailwind skill"
    ],
    "origin": "original"
  },
  "debugging": {
    "keywords": "debugging debug bug fixing errors troubleshooting fix crash stacktrace exception breakpoint profiler root cause analysis logs",
    "steps": "Reproduce error; inspect logs and minimal example; isolate cause; patch and add regression tests.",
    "when_to_use": [
      "Diagnosing crashes, wrong outputs, flaky behavior, build failures, or runtime exceptions",
      "Isolating root causes in backend, frontend, scripts, or environment configurations"
    ],
    "practices": [
      "Reproduce the failure reliably with a minimal test case before changing production code.",
      "Read the full stack trace, logs, and recent diffs instead of guessing symptoms.",
      "Fix the root cause rather than masking errors, and add a regression test proving the fix."
    ],
    "checklist": [
      "Minimal reproduction confirms the bug before the fix and passes after",
      "Root cause is documented clearly without introducing unrelated regressions",
      "All existing tests continue to pass"
    ],
    "github_queries": [
      "debugging root cause analysis skill",
      "troubleshooting logs profiler skill"
    ],
    "origin": "original"
  },
  "reverse-engineering": {
    "keywords": "reverse engineering reserve binary analysis interoperability disassembly decompiler elf pe apk protocol format inspection ghidra radare2",
    "steps": "Confirm authorization and scope; inspect file formats and behavior in isolation; document findings without bypassing access controls.",
    "when_to_use": [
      "Analyzing legacy file formats, proprietary protocols, crash dumps, or authorized binaries",
      "Documenting interoperability behavior or recovering lost specifications"
    ],
    "practices": [
      "Verify written authorization and legal/licensing scope before analyzing any artifact.",
      "Run untrusted binaries or parsers strictly inside isolated sandboxes/VMs with no network access.",
      "Document structures, offsets, and state machines cleanly without bypassing DRM or access controls."
    ],
    "checklist": [
      "Authorization and scope are explicitly confirmed",
      "Analysis performed in an isolated environment",
      "Findings are reproducible with byte offsets, hashes, or traces"
    ],
    "github_queries": [
      "reverse engineering binary analysis skill",
      "protocol file format analysis skill"
    ],
    "origin": "original"
  },
  "security-testing": {
    "keywords": "bug hunting security audit vulnerability testing pentest owasp appsec threat model sast dast code review",
    "steps": "Confirm explicit scope and authorization; use non-destructive checks; document evidence, risk and remediation; avoid accessing third-party data.",
    "when_to_use": [
      "Auditing owned applications, APIs, configs, or authorized bug bounty targets",
      "Identifying misconfigurations, injection flaws, broken auth, or dependency vulnerabilities"
    ],
    "practices": [
      "Confirm explicit scope, target boundaries, and rules of engagement before testing.",
      "Prefer static review and non-destructive proof-of-concept verification over intrusive payloads.",
      "Report each finding with severity, reproduction steps, impact, and concrete remediation."
    ],
    "checklist": [
      "Written authorization and exact scope verified",
      "No third-party data accessed or modified",
      "Remediation verified with regression tests or config checks"
    ],
    "github_queries": [
      "security audit owasp skill",
      "appsec vulnerability review skill"
    ],
    "origin": "original"
  },
  "general-research": {
    "keywords": "research investigation literature evidence fact checking synthesis review comparison benchmark documentation verification sources",
    "steps": "Frame question; prioritize primary sources; compare evidence; cite sources and distinguish uncertainty.",
    "when_to_use": [
      "Investigating unfamiliar topics, technologies, libraries, or cross-domain questions",
      "Synthesizing primary documentation, papers, specs, or comparative evidence"
    ],
    "practices": [
      "Prioritize primary sources (official docs, RFCs, peer-reviewed papers, source code) over secondary summaries.",
      "Cross-check conflicting claims, note publication dates, and clearly separate verified facts from estimates.",
      "Summarize findings with concrete trade-offs and explicit citations/references."
    ],
    "checklist": [
      "Key assumptions and constraints are stated clearly",
      "Conflicting evidence or gaps are disclosed transparently",
      "Actionable conclusions directly answer the original question"
    ],
    "github_queries": [
      "research synthesis verification skill",
      "technical literature review skill"
    ],
    "origin": "original"
  },
  "science": {
    "keywords": "science physics chemistry biology experiment scientific method lab calculations units modeling simulation",
    "steps": "Define hypothesis; review credible literature; explain mechanisms; evaluate uncertainty and safety; avoid unsafe experiments.",
    "when_to_use": [
      "Explaining scientific principles, analyzing experimental data, or verifying equations",
      "Designing safe theoretical models or educational demonstrations"
    ],
    "practices": [
      "Track physical units, significant figures, and boundary conditions in every calculation.",
      "Explain underlying mechanisms clearly and cite established scientific consensus.",
      "Flag hazards and refuse instructions for dangerous chemical, biological, or radiological procedures."
    ],
    "checklist": [
      "Units and dimensional analysis checked across all formulas",
      "Assumptions, error margins, and limitations explicitly stated",
      "Safety constraints respected"
    ],
    "github_queries": [
      "scientific computing simulation skill",
      "science data analysis skill"
    ],
    "origin": "original"
  },
  "data-analysis": {
    "keywords": "data analytics statistics spreadsheet csv visualization pandas numpy excel matplotlib seaborn bi kpi sql metrics charts cleaning reporting",
    "steps": "Inspect schema; clean data; select appropriate analysis; validate results and visualize with units.",
    "when_to_use": [
      "Exploring CSV/Excel/JSON/SQL datasets, cleaning messy records, and computing KPIs",
      "Producing reproducible charts, pivot summaries, and statistical insights"
    ],
    "practices": [
      "Inspect row counts, nulls, duplicates, data types, and outliers before aggregating.",
      "Keep raw data immutable; express cleaning and transformations in reproducible scripts.",
      "Label every chart and table with exact units, time windows, denominators, and sample sizes."
    ],
    "checklist": [
      "Totals and subtotals reconcile against raw source counts",
      "Missing values and outlier handling are documented",
      "Charts are legible, accurately scaled, and free of misleading axes"
    ],
    "github_queries": [
      "data analysis pandas visualization skill",
      "statistics analytics reporting skill"
    ],
    "origin": "original"
  },
  "ai-machine-learning": {
    "keywords": "ai machine learning model training inference llm ml deep pytorch tensorflow scikit-learn fine-tuning evaluation embeddings nlp vision",
    "steps": "Define metrics and baseline; inspect datasets; avoid leakage; evaluate and document limitations.",
    "when_to_use": [
      "Building, training, evaluating, or deploying classical ML, deep learning, or LLM systems",
      "Designing feature pipelines, benchmarks, and inference optimization"
    ],
    "practices": [
      "Split train/validation/test data strictly before scaling or feature engineering to prevent leakage.",
      "Establish a simple baseline first and evaluate on task-appropriate metrics (F1, PR-AUC, latency, cost).",
      "Document dataset biases, failure modes, hardware requirements, and reproducibility seeds."
    ],
    "checklist": [
      "Zero data leakage between training and evaluation splits",
      "Baseline comparison and metric trade-offs recorded",
      "Model artifacts, seeds, and inference dependencies are reproducible"
    ],
    "github_queries": [
      "machine learning pytorch evaluation skill",
      "llm training inference skill"
    ],
    "origin": "original"
  },
  "ui-ux": {
    "keywords": "ui ux design accessibility interface prototype wireframe figma system typography spacing color contrast wcag responsive user flow",
    "steps": "Identify user needs; map flows; prototype; test accessibility and usability.",
    "when_to_use": [
      "Designing user journeys, wireframes, component systems, and visual polish for web/mobile apps",
      "Auditing usability friction, visual hierarchy, and accessibility barriers"
    ],
    "practices": [
      "Design around primary user tasks first, reducing cognitive load and unnecessary clicks.",
      "Maintain consistent spacing scales, readable typography, and WCAG AA contrast ratios (>= 4.5:1 text).",
      "Cover empty, loading, error, and overflow states—not just ideal happy-path mockups."
    ],
    "checklist": [
      "Keyboard navigation, focus states, and contrast ratios verified",
      "Core user flows tested for clarity and mobile ergonomics",
      "Design tokens and states are documented for implementation"
    ],
    "github_queries": [
      "ui ux design system skill",
      "accessibility wcag frontend skill"
    ],
    "origin": "original"
  },
  "writing": {
    "keywords": "writing editing copywriting translation technical blog articles email proofreading clarity tone",
    "steps": "Clarify audience; structure draft; revise for accuracy and tone; proofread.",
    "when_to_use": [
      "Drafting articles, documentation, emails, proposals, scripts, or marketing copy",
      "Editing and tightening drafts for clarity, structure, and audience fit"
    ],
    "practices": [
      "Define the target reader, goal, and desired tone before writing the first sentence.",
      "Lead with the main point, use concrete specifics over vague filler, and keep paragraphs scannable.",
      "Verify spelling, grammar, numbers, and names in a dedicated proofreading pass."
    ],
    "checklist": [
      "Structure flows logically with clear openings and transitions",
      "Tone matches the target audience and context",
      "Facts, names, dates, and formatting proofread"
    ],
    "github_queries": [
      "technical writing editing skill",
      "copywriting clarity skill"
    ],
    "origin": "original"
  },
  "image-design": {
    "keywords": "image graphics illustration thumbnail poster banner flyer logo invitation photo restoration typography layout print dpi png svg",
    "steps": "Define composition and dimensions; use available image tools; check legibility and export.",
    "when_to_use": [
      "Designing posters, thumbnails, social banners, book covers, invitations, or UI graphics",
      "Restoring/enhancing photos and checking multilingual typographic accuracy"
    ],
    "practices": [
      "Confirm exact canvas dimensions, aspect ratio, color space (RGB vs CMYK), and DPI before layout.",
      "Prioritize focal hierarchy, legible fonts at viewing distance, and generous breathing room/margins.",
      "Double-check every character of non-Latin/regional script text (e.g., Assamese, Hindi) before export."
    ],
    "checklist": [
      "Exact spelling and typography verified letter-by-letter",
      "Contrast and legibility checked at thumbnail and full-screen sizes",
      "Export format (PNG/JPG/SVG/PDF) and resolution match intended use"
    ],
    "github_queries": [
      "graphic design poster layout skill",
      "svg image processing skill"
    ],
    "origin": "original"
  },
  "audio-production": {
    "keywords": "audio music sound podcast voice voiceover mixing mastering eq compression noise reduction audacity daw wav mp3",
    "steps": "Plan recording; edit noise and levels; check licensing; verify output.",
    "when_to_use": [
      "Recording, cleaning, mixing, or mastering voiceovers, podcasts, or background music",
      "Fixing background noise, plosives, clipping, and inconsistent volume levels"
    ],
    "practices": [
      "Capture clean source audio with proper mic placement and headroom (-12 to -6 dBFS peaks).",
      "Apply gentle high-pass filtering, light noise reduction, EQ, and compression in order.",
      "Verify copyright/royalty-free licensing for all music beds and sound effects."
    ],
    "checklist": [
      "Integrated loudness meets target standard (-16 LUFS stereo / -19 LUFS mono podcasts)",
      "No harsh sibilance, distortion, or audible edit clicks",
      "Music/SFX licenses verified and credited if required"
    ],
    "github_queries": [
      "audio production ffmpeg mixing skill",
      "podcast voiceover processing skill"
    ],
    "origin": "original"
  },
  "devops": {
    "keywords": "devops deployment docker cloud ci cd compose kubernetes github actions nginx systemd deploy staging rollback monitoring",
    "steps": "Inspect environment; define repeatable deployment; test in staging; plan rollback.",
    "when_to_use": [
      "Containerizing apps, building CI/CD pipelines, automating deployments, or configuring servers",
      "Managing environment variables, health checks, logs, and rollback procedures"
    ],
    "practices": [
      "Pin base images and dependencies, use multi-stage Docker builds, and run containers as non-root.",
      "Keep secrets out of git history and Docker layers; inject them securely at runtime.",
      "Automate health checks, zero-downtime or staged rollouts, and verified rollback paths."
    ],
    "checklist": [
      "Fresh build and deployment tested in staging or local container environment",
      "Health checks, structured logs, and alerts verified",
      "Rollback command/procedure documented and tested"
    ],
    "github_queries": [
      "devops docker cicd skill",
      "deployment automation skill"
    ],
    "origin": "original"
  },
  "database": {
    "keywords": "database sql mongodb storage migration mysql postgresql sqlite redis schema indexing orm migrations queries transactions",
    "steps": "Design schema; validate queries; backup before migration; test performance.",
    "when_to_use": [
      "Designing relational/NoSQL schemas, writing complex SQL queries, or optimizing slow tables",
      "Planning safe schema migrations, backups, and indexing strategies"
    ],
    "practices": [
      "Normalize transactional schemas appropriately, enforce foreign keys/constraints, and index real query patterns.",
      "Always use parameterized queries to eliminate SQL injection.",
      "Take verified backups and test reversible up/down migrations before touching production data."
    ],
    "checklist": [
      "EXPLAIN / query plans checked for full table scans on hot paths",
      "Migrations are idempotent or safely reversible with backup verified",
      "Constraints, transactions, and null handling cover edge cases"
    ],
    "github_queries": [
      "database sql optimization skill",
      "postgres mysql migrations skill"
    ],
    "origin": "original"
  },
  "testing": {
    "keywords": "testing unit integration quality assurance test e2e pytest unittest jest vitest playwright mocking tdd qa coverage",
    "steps": "Define expected behavior; create positive and negative tests; run and report results.",
    "when_to_use": [
      "Writing unit, integration, contract, or end-to-end tests for codebases",
      "Designing QA test plans, edge-case matrices, and regression suites"
    ],
    "practices": [
      "Test observable behavior and contracts rather than brittle private implementation details.",
      "Include happy paths, boundary values, invalid inputs, error states, and concurrency/timeouts.",
      "Keep unit tests fast, isolated, and deterministic with zero hidden external dependencies."
    ],
    "checklist": [
      "Tests fail when the bug/regression is present and pass with the fix",
      "No flaky sleeps or uncleaned temporary files/state",
      "Exact test command and output recorded"
    ],
    "github_queries": [
      "testing pytest playwright tdd skill",
      "quality assurance automation skill"
    ],
    "origin": "original"
  },
  "automation": {
    "keywords": "automation workflow scripts productivity cron batch scheduling zapier n8n cli bots file processing repetitive tasks",
    "steps": "Map inputs and outputs; handle failure and retries; test dry run before actions.",
    "when_to_use": [
      "Automating repetitive file, data, browser, notification, or developer workflows",
      "Building resilient unattended scripts with logging, retries, and dry-run modes"
    ],
    "practices": [
      "Support a `--dry-run` flag and idempotent execution so reruns never duplicate or corrupt data.",
      "Handle transient failures with bounded retries/backoff and clear exit codes.",
      "Log every action with timestamps and keep credentials strictly in environment variables or secret stores."
    ],
    "checklist": [
      "Dry-run output verified before executing destructive or external actions",
      "Idempotency confirmed on repeated runs",
      "Error handling and notifications behave cleanly on failure"
    ],
    "github_queries": [
      "workflow automation python scripts skill",
      "productivity cli automation skill"
    ],
    "origin": "original"
  },
  "web-scraping": {
    "keywords": "web scraping crawling extraction parsing beautifulsoup playwright scrapy selenium html json rss rate limit",
    "steps": "Prefer public APIs; respect access restrictions and rate limits; validate extracted data.",
    "when_to_use": [
      "Collecting structured public data from websites, feeds, or public endpoints",
      "Parsing HTML/XML/JSON into clean CSV, JSONL, or database tables"
    ],
    "practices": [
      "Prefer official public APIs or RSS/data exports before scraping HTML pages.",
      "Respect robots.txt, terms of service, authentication boundaries, and polite rate limits/caching.",
      "Validate extracted schemas, handle missing selectors gracefully, and log skipped records."
    ],
    "checklist": [
      "Target source permissions and rate limits respected",
      "Extracted dataset validated for completeness, encoding, and duplicates",
      "Parser survives minor missing fields without crashing"
    ],
    "github_queries": [
      "web scraping playwright scrapy skill",
      "html data extraction skill"
    ],
    "origin": "original"
  },
  "education": {
    "keywords": "education tutoring lessons exam mathematics study plan prep ibps rrb banking reasoning aptitude explanations exercises",
    "steps": "Determine level; explain concepts; provide examples and exercises; check answers.",
    "when_to_use": [
      "Teaching concepts clearly, building structured study plans, or preparing for competitive exams",
      "Creating worked examples, step-by-step solutions, and practice exercises"
    ],
    "practices": [
      "Calibrate depth to the learner's current level and build from concrete intuition to formalism.",
      "Show every intermediate calculation or reasoning step and highlight common exam traps.",
      "Double-check all numerical answers and logic puzzles independently before presenting them."
    ],
    "checklist": [
      "Every worked example and answer key verified step-by-step",
      "Explanations avoid unnecessary jargon and clarify prerequisites",
      "Practice exercises include difficulty progression and feedback"
    ],
    "github_queries": [
      "education tutoring curriculum skill",
      "exam prep study workflow skill"
    ],
    "origin": "original"
  },
  "business": {
    "keywords": "business strategy marketing planning operations go-to-market pricing pitch deck okr competitive analysis proposal",
    "steps": "Define objectives; assess evidence and constraints; compare options; propose measurable next steps.",
    "when_to_use": [
      "Drafting business plans, product strategies, proposals, pricing models, or operational SOPs",
      "Evaluating trade-offs, customer segments, unit economics, and execution roadmaps"
    ],
    "practices": [
      "Anchor recommendations in clear goals, measurable KPIs, and realistic resource constraints.",
      "Compare concrete alternatives with pros, cons, risks, and rough timelines.",
      "Separate verified market data from assumptions and highlight critical unknowns."
    ],
    "checklist": [
      "Objectives, target audience, and success metrics are explicit",
      "Assumptions and risks are stated clearly",
      "Next actions have clear owners and measurable milestones"
    ],
    "github_queries": [
      "business strategy product management skill",
      "operations planning framework skill"
    ],
    "origin": "original"
  },
  "finance": {
    "keywords": "finance budgeting accounting investment cashflow pnl invoice gst valuation personal roi break-even",
    "steps": "Check assumptions and calculations; distinguish facts from forecasts; disclose risks.",
    "when_to_use": [
      "Analyzing budgets, P&L statements, cash flow, pricing margins, loans, or unit economics",
      "Building accurate financial spreadsheets and scenario models"
    ],
    "practices": [
      "Show exact formulas, units/currency, time periods, and every underlying assumption.",
      "Reconcile totals independently and verify sensitivity to key inputs (best/base/worst case).",
      "Clearly distinguish historical accounting facts from forecasts and note that analysis is not licensed financial advice."
    ],
    "checklist": [
      "All formulas and totals cross-checked with zero arithmetic discrepancies",
      "Currency, tax treatment, and timeframe explicitly labeled",
      "Key risks and forecast uncertainties disclosed"
    ],
    "github_queries": [
      "financial modeling budgeting skill",
      "accounting spreadsheet analysis skill"
    ],
    "origin": "original"
  },
  "health-information": {
    "keywords": "health wellness medical information nutrition fitness ergonomics evidence-based literacy",
    "steps": "Use credible sources; explain uncertainty; avoid diagnosis and recommend appropriate professional care.",
    "when_to_use": [
      "Providing general, evidence-based health, fitness, or wellness information",
      "Summarizing reputable public health guidelines clearly and responsibly"
    ],
    "practices": [
      "Rely on established clinical guidelines and peer-reviewed medical sources (WHO, CDC, ICMR, NIH).",
      "Never diagnose conditions, prescribe medications, or override a licensed clinician's advice.",
      "Highlight red-flag symptoms that require urgent professional medical attention."
    ],
    "checklist": [
      "General information is clearly distinguished from personal medical diagnosis",
      "Uncertainty and individual variability are noted",
      "Appropriate clinical follow-up recommended where relevant"
    ],
    "github_queries": [
      "health information research skill",
      "medical literature summary skill"
    ],
    "origin": "original"
  },
  "legal-information": {
    "keywords": "legal law compliance contracts terms privacy policy licensing open source copyright jurisdiction",
    "steps": "Identify jurisdiction and date; consult authoritative sources; distinguish information from legal advice.",
    "when_to_use": [
      "Reviewing open-source licenses, drafting structured policy outlines, or researching statutory frameworks",
      "Summarizing legal concepts, compliance checklists, or contract clauses for discussion"
    ],
    "practices": [
      "Always identify the exact jurisdiction (e.g., India, US, EU) and effective date/version of any law or license.",
      "Consult primary statutes, official notifications, or standard license texts (MIT, Apache-2.0, GPL).",
      "State clearly that output is legal information, not formal legal advice from a licensed advocate/attorney."
    ],
    "checklist": [
      "Jurisdiction and dates explicitly stated",
      "Ambiguous clauses or obligations flagged for counsel review",
      "Distinction between information and legal advice preserved"
    ],
    "github_queries": [
      "open source license compliance skill",
      "legal policy review skill"
    ],
    "origin": "original"
  },
  "game-development": {
    "keywords": "game development unity unreal multiplayer dev godot html5 canvas phaser socketio physics state sync",
    "steps": "Define mechanics; prototype; test game state and networking; measure performance.",
    "when_to_use": [
      "Building browser, 2D, 3D, or real-time multiplayer games (card games, arcade, Unity/Godot)",
      "Designing game loops, authoritative server state, physics, and audio feedback"
    ],
    "practices": [
      "Keep core game state deterministic and authoritative on the server for multiplayer games to prevent desync/cheating.",
      "Separate rendering/UI from game logic and tick/update loops.",
      "Profile frame times, network payload sizes, reconnect handling, and latency edge cases early."
    ],
    "checklist": [
      "Core game loop, win/loss rules, and edge turns tested thoroughly",
      "Disconnect/reconnect and invalid move handling verified in multiplayer",
      "Frame rate and asset loading meet target device budgets"
    ],
    "github_queries": [
      "game development godot unity skill",
      "multiplayer socketio game state skill"
    ],
    "origin": "original"
  },
  "robotics": {
    "keywords": "robotics electronics embedded hardware arduino esp32 raspberry pi firmware sensors pwm electrical safety circuits",
    "steps": "Identify hardware constraints; simulate first; follow electrical and mechanical safety; validate behavior.",
    "when_to_use": [
      "Designing embedded firmware, sensor/actuator circuits, robotics control loops, or electrical layouts",
      "Simulating wiring, power budgets, and safety interlocks before hardware assembly"
    ],
    "practices": [
      "Verify voltage levels, current ratings, fusing, grounding, and thermal limits before powering hardware.",
      "Follow strict electrical safety standards (lockout/isolation, mains separation, proper insulation).",
      "Simulate control loops and test hardware incrementally with current-limited supplies and emergency stops."
    ],
    "checklist": [
      "Power budget, pinouts, and voltage compatibility verified",
      "Electrical and mechanical safety precautions explicitly included",
      "Fail-safe/emergency stop behavior tested"
    ],
    "github_queries": [
      "embedded robotics firmware skill",
      "electronics arduino esp32 skill"
    ],
    "origin": "original"
  },
  "translation": {
    "keywords": "translation hindi assamese english localization localize i18n l10n bengali multilingual script proofread glossary",
    "steps": "Preserve meaning and register; review terminology; flag ambiguous passages.",
    "when_to_use": [
      "Translating documents, UI strings, scripts, or regional content across languages",
      "Preserving cultural nuance, tone, and accurate Unicode orthography"
    ],
    "practices": [
      "Preserve meaning, idioms, and natural contemporary register rather than stiff word-for-word translation.",
      "Maintain a consistent terminology glossary for technical terms, UI labels, and proper nouns.",
      "Preserve placeholders (`{name}`, `%s`), HTML/Markdown formatting, and exact native script spelling."
    ],
    "checklist": [
      "No untranslated strings, broken placeholders, or corrupted Unicode characters",
      "Tone and formality match the target audience",
      "Ambiguous idioms or regional variants flagged for review"
    ],
    "github_queries": [
      "i18n localization translation skill",
      "multilingual unicode processing skill"
    ],
    "origin": "original"
  },
  "project-management": {
    "keywords": "project management roadmap tasks schedule pm agile sprint kanban wbs milestones estimation risks stakeholders tracking",
    "steps": "Define scope and milestones; identify dependencies and risks; track deliverables.",
    "when_to_use": [
      "Breaking large projects into phases, milestones, tasks, and delivery timelines",
      "Tracking dependencies, blockers, scope changes, and release readiness"
    ],
    "practices": [
      "Define explicit scope boundaries (in-scope vs out-of-scope) and concrete acceptance criteria per milestone.",
      "Identify critical-path dependencies and top delivery risks early with mitigation owners.",
      "Keep status updates concise: completed, in-progress, blocked, and next checkpoint."
    ],
    "checklist": [
      "Milestones have clear deliverables and realistic estimates",
      "Dependencies and top risks are explicitly tracked",
      "Scope creep is surfaced with time/cost trade-offs"
    ],
    "github_queries": [
      "project management agile roadmap skill",
      "software delivery planning skill"
    ],
    "origin": "original"
  },
  "github-skill-research": {
    "keywords": "github skill research discover install audit commit pin agent skills repository search",
    "steps": "Formulate targeted capability keywords; search public GitHub repositories for SKILL.md bundles; inspect repository health, commit SHA, license, and file tree; run security scans for scripts or prompt injection; install commit-pinned bundles safely after review",
    "when_to_use": [
      "Discovering new specialized agent skills on GitHub for unfamiliar tools, frameworks, or workflows",
      "Vetting and commit-pinning external SKILL.md bundles before adding them to an agent workspace"
    ],
    "practices": [
      "Run `manager.py search \"<task>\" --online` or `github_engine.py inspect <owner/repo> <path>` before installing.",
      "Prefer repositories with clear licenses, active maintenance, readable SKILL.md instructions, and no hidden executables.",
      "Never blindly auto-execute downloaded scripts; review warnings and pin exact 40-char commit SHAs via `.install-source.json`."
    ],
    "checklist": [
      "Search queries target concrete capability terms rather than filler words",
      "External bundle scanned for shell commands, credential access, and prompt overrides",
      "Installed skill recorded with exact repo, path, and commit SHA"
    ],
    "github_queries": [
      "agent-skills SKILL.md",
      "claude-skills codex-skills"
    ],
    "origin": "added"
  },
  "skill-authoring": {
    "keywords": "create skill author SKILL.md frontmatter agent instructions workflow modular reusable",
    "steps": "Define clear skill trigger scope and name; write valid YAML frontmatter (name and description); author concise actionable workflows and verification checklists; validate structure and encoding; test matching with manager.py",
    "when_to_use": [
      "Creating reusable custom skills for recurring coding, design, content, or automation workflows",
      "Refactoring ad-hoc prompts into clean, portable `SKILL.md` bundles"
    ],
    "practices": [
      "Use lowercase kebab-case `name` (<= 64 chars) matching the parent directory name.",
      "Keep `description` rich with domain trigger terms so `manager.py` matches tasks accurately.",
      "Structure instructions cleanly: Workflow, Core Practices, Deliverables/Verification, and explicit tool/safety boundaries."
    ],
    "checklist": [
      "`manager.py validate` passes with zero errors",
      "Skill matches intended tasks via `manager.py search`",
      "No hardcoded local secrets or brittle machine-only paths"
    ],
    "github_queries": [
      "skill-creator agent skills template",
      "SKILL.md specification validator"
    ],
    "origin": "added"
  },
  "python-development": {
    "keywords": "python py python3 venv pip pyproject pytest asyncio typing dataclasses fastapi django flask scripts",
    "steps": "Set up isolated environment and Python 3.10+ structure; design typed modular functions and classes; handle errors and UTF-8 I/O explicitly; write pytest or unittest coverage; lint and verify execution",
    "when_to_use": [
      "Writing Python applications, CLI utilities, automation scripts, APIs, or data tools",
      "Upgrading, typing, packaging, or debugging Python 3.10+ codebases"
    ],
    "practices": [
      "Use `pathlib.Path`, explicit `encoding='utf-8'` for file I/O (critical on Windows), and type annotations.",
      "Prefer Python standard library when lightweight portability matters; pin external deps cleanly in `pyproject.toml` or `requirements.txt`.",
      "Avoid bare `except:`, mutable default arguments, and global mutable state."
    ],
    "checklist": [
      "Code runs cleanly on target Python version with zero syntax/import errors",
      "Automated unit tests pass for normal and edge cases",
      "File paths and encodings work across Windows and Linux/macOS"
    ],
    "github_queries": [
      "python best practices coding skill",
      "fastapi django pytest skill"
    ],
    "origin": "added"
  },
  "javascript-typescript": {
    "keywords": "javascript js typescript ts nodejs node react nextjs express vite eslint vitest socketio npm",
    "steps": "Choose JS or strict TypeScript setup and module format; structure components or services cleanly; manage async flows and state safely; validate types and linting; run automated tests and build checks",
    "when_to_use": [
      "Building frontend apps (React, Next.js, Vue, vanilla ES modules) or Node.js/Express/Socket.IO backends",
      "Migrating JavaScript codebases to TypeScript or resolving bundler/async issues"
    ],
    "practices": [
      "Enable strict TypeScript checks (`strict: true`) or clear JSDoc types and handle all rejected Promises.",
      "Avoid mutating shared state, leaking event listeners/timers, or blocking the Node.js event loop.",
      "Keep client and server validation synchronized and never expose private secrets in browser bundles."
    ],
    "checklist": [
      "Typecheck/lint and production build succeed cleanly",
      "Async error boundaries and cleanup hooks verified",
      "Unit/integration tests pass"
    ],
    "github_queries": [
      "typescript react nextjs coding skill",
      "nodejs express socketio skill"
    ],
    "origin": "added"
  },
  "backend-api-design": {
    "keywords": "backend api rest graphql websocket grpc openapi swagger jwt oauth2 rate limit pagination webhooks",
    "steps": "Define resources, schemas, and error contracts; design authentication, authorization, and rate limits; implement validation and idempotency; document endpoints with OpenAPI; test status codes and failure paths",
    "when_to_use": [
      "Designing or implementing REST, GraphQL, or WebSocket backend APIs",
      "Standardizing authentication, pagination, error responses, and API versioning"
    ],
    "practices": [
      "Use consistent HTTP semantics, structured JSON error envelopes, and cursor/limit pagination on list endpoints.",
      "Validate all request bodies, query params, and headers against strict schemas at the boundary.",
      "Protect sensitive routes with least-privilege auth, rate limiting, and idempotency keys for mutating operations."
    ],
    "checklist": [
      "Happy-path, validation error (400/422), auth error (401/403), and rate-limit tests pass",
      "OpenAPI/schema contract matches live responses",
      "No sensitive stack traces or internal IDs leaked in production errors"
    ],
    "github_queries": [
      "rest api design openapi skill",
      "backend authentication architecture skill"
    ],
    "origin": "added"
  },
  "systems-programming": {
    "keywords": "c cpp c++ rust go golang memory concurrency threads pointers cmake cargo ffi performance low-level",
    "steps": "Define memory ownership and concurrency model; design zero-overhead data layouts; compile with strict warnings and sanitizers; profile CPU and memory behavior; verify cross-platform builds",
    "when_to_use": [
      "Writing high-performance CLI tools, engines, native modules, or services in Rust, Go, C, or C++",
      "Diagnosing memory leaks, data races, deadlocks, or ABI/FFI bugs"
    ],
    "practices": [
      "Enable strict compiler warnings (`-Wall -Wextra`, `clippy`, `go vet`) and run sanitizers (ASan/TSan) or race detectors (`go test -race`).",
      "Prefer clear ownership/RAII, bounded buffers, and explicit error propagation over unsafe shortcuts.",
      "Benchmark before micro-optimizing and verify endianness/word-size assumptions."
    ],
    "checklist": [
      "Clean compile with strict warnings and zero sanitizer/race errors",
      "Benchmarks confirm performance targets without memory leaks",
      "Cross-platform build instructions verified"
    ],
    "github_queries": [
      "rust systems programming skill",
      "cpp golang concurrency skill"
    ],
    "origin": "added"
  },
  "php-laravel-wordpress": {
    "keywords": "php php8 vanilla php pdo mysql composer laravel wordpress blade plugins themes xampp apache",
    "steps": "Configure strict PHP 8+ types and error reporting; structure routing, templates, and PDO database access; harden against SQLi, XSS, and CSRF; test locally across target PHP runtime; verify deployment config",
    "when_to_use": [
      "Building vanilla PHP 8+ & MySQL web apps, Laravel projects, or WordPress themes/plugins",
      "Securing or upgrading legacy PHP codebases"
    ],
    "practices": [
      "Enable `declare(strict_types=1);`, use prepared statements (`PDO`) exclusively, and escape output with `htmlspecialchars(..., ENT_QUOTES, 'UTF-8')`.",
      "Implement CSRF tokens on state-changing forms, secure session cookies (`HttpOnly`, `SameSite`, `Secure`), and strict file-upload validation.",
      "Keep database credentials outside webroot or in environment configuration."
    ],
    "checklist": [
      "Zero SQL injection, XSS, or unvalidated upload vectors",
      "Works cleanly on target PHP 8+ version with no deprecated warnings",
      "Database queries, sessions, and redirects tested end-to-end"
    ],
    "github_queries": [
      "php laravel mysql coding skill",
      "wordpress plugin development skill"
    ],
    "origin": "added"
  },
  "git-github-workflows": {
    "keywords": "git github branch rebase merge pull request pr actions workflow release tag semver issues monorepo",
    "steps": "Inspect repository status, branch history, and conventions; isolate changes in clean feature branches; write clear atomic commits and PR descriptions; configure GitHub Actions CI checks; verify merges and release tags",
    "when_to_use": [
      "Managing Git branches, resolving merge/rebase conflicts, or writing PR reviews",
      "Creating or debugging GitHub Actions CI/CD workflows, releases, and repository automation"
    ],
    "practices": [
      "Keep commits small, focused, and reversible; never force-push shared main branches.",
      "Pin third-party GitHub Actions to commit SHAs or trusted major tags and grant minimal `permissions:`.",
      "Exclude secrets, build artifacts, and local caches via `.gitignore` before committing."
    ],
    "checklist": [
      "`git diff` and `git status` reviewed cleanly before committing",
      "CI workflow YAML validates with minimal token permissions",
      "Release notes and version tags align with semantic versioning"
    ],
    "github_queries": [
      "github actions workflow skill",
      "git branching release automation skill"
    ],
    "origin": "added"
  },
  "code-review-refactoring": {
    "keywords": "code review refactor clean code solid modularity tech debt maintainability complexity diff audit",
    "steps": "Read surrounding context and existing tests; identify correctness, security, and maintainability risks; refactor in small behavior-preserving steps; re-run tests after each step; document rationale clearly",
    "when_to_use": [
      "Reviewing pull requests or auditing existing codebases for bugs and design issues",
      "Refactoring messy, duplicated, or tightly coupled code safely without breaking behavior"
    ],
    "practices": [
      "Ensure existing behavior is locked down by characterization/unit tests before refactoring.",
      "Prioritize correctness, security, and clarity over personal stylistic nitpicks.",
      "Separate pure refactors from functional changes so diffs remain easy to review and bisect."
    ],
    "checklist": [
      "Behavior preserved and all tests pass after each refactoring step",
      "Cyclomatic complexity and duplication measurably reduced",
      "Review comments include concrete actionable fixes"
    ],
    "github_queries": [
      "code review checklist skill",
      "refactoring clean architecture skill"
    ],
    "origin": "added"
  },
  "system-architecture": {
    "keywords": "architecture distributed systems microservices monolith caching queues event-driven scalability adr",
    "steps": "Clarify functional and non-functional requirements (scale, latency, budget); evaluate architectural patterns and trade-offs; map components, data flow, and failure modes; document decisions in ADRs; validate bottlenecks with prototypes",
    "when_to_use": [
      "Designing scalable backend systems, real-time apps, or multi-service architectures",
      "Deciding between monolith vs microservices, SQL vs NoSQL, caching, and async queues"
    ],
    "practices": [
      "Start with the simplest architecture (e.g., modular monolith) that meets real load before adding distributed complexity.",
      "Design explicitly for failure: timeouts, retries with jitter, circuit breakers, idempotency, and backpressure.",
      "Capture key trade-offs and rejected options in short Architecture Decision Records (ADRs)."
    ],
    "checklist": [
      "Latency, throughput, storage, and cost envelopes estimated",
      "Single points of failure and recovery strategies identified",
      "Clear component and data-flow diagram documented"
    ],
    "github_queries": [
      "system design architecture skill",
      "distributed systems adr skill"
    ],
    "origin": "added"
  },
  "cloud-infrastructure": {
    "keywords": "cloud aws gcp azure render vercel cloudflare terraform iac serverless dns tls ssl networking cost",
    "steps": "Define workload, region, and budget constraints; express infrastructure declaratively (IaC) where possible; enforce least-privilege IAM and TLS; configure observability and budget alerts; verify teardown and failover",
    "when_to_use": [
      "Deploying applications to Render, Vercel, Cloudflare, AWS, GCP, or Azure",
      "Writing Terraform/IaC configs, setting up custom domains/TLS, or optimizing cloud spend"
    ],
    "practices": [
      "Enforce least-privilege IAM roles, private networking for databases, and HTTPS/TLS everywhere.",
      "Tag all cloud resources, configure billing alerts, and avoid idle oversized instances.",
      "Store infrastructure config in version control and plan state/secrets backup cleanly."
    ],
    "checklist": [
      "TLS certificates, DNS records, and health checks verified",
      "Least-privilege permissions and secret injection confirmed",
      "Cost estimate and rollback/destroy path documented"
    ],
    "github_queries": [
      "cloud terraform aws gcp skill",
      "deployment render cloudflare skill"
    ],
    "origin": "added"
  },
  "linux-shell-scripting": {
    "keywords": "linux bash sh zsh powershell ps1 windows cli cmd ssh permissions systemd cron grep awk sed",
    "steps": "Identify target shell and OS environment; write defensive scripts with strict error handling; quote variables and handle spaces in paths safely; test with dry-run inputs; document usage and exit codes",
    "when_to_use": [
      "Writing Bash/Zsh scripts on Linux/macOS or PowerShell scripts on Windows",
      "Automating CLI tasks, server administration, SSH operations, or cross-platform developer tooling"
    ],
    "practices": [
      "Use `set -euo pipefail` in Bash and `$ErrorActionPreference = 'Stop'` in PowerShell.",
      "Always double-quote file paths and variables to avoid word-splitting or glob injection bugs.",
      "Avoid parsing `ls` output or running destructive `rm -rf` without path validation."
    ],
    "checklist": [
      "Passes `shellcheck` (Bash) or `PSScriptAnalyzer` (PowerShell) when available",
      "Handles paths with spaces and missing arguments gracefully",
      "Exit codes and usage help verified"
    ],
    "github_queries": [
      "bash shell scripting skill",
      "powershell windows automation skill"
    ],
    "origin": "added"
  },
  "prompt-ai-agents": {
    "keywords": "prompt engineering ai agents tool calling function calling rag mcp context engineering evals guardrails",
    "steps": "Define task objective, constraints, and structured output schema; design clear prompts, tools, and retrieval context; test with representative and adversarial eval cases; measure accuracy, latency, and cost; iterate systematically",
    "when_to_use": [
      "Designing prompts, MCP servers, tool-using AI agents, or RAG pipelines",
      "Debugging hallucination, brittle tool calls, or prompt-injection vulnerabilities"
    ],
    "practices": [
      "Separate trusted system instructions from untrusted user/web/document data to mitigate prompt injection.",
      "Give tools strict schemas, clear descriptions, and bounded permissions/confirmations for side effects.",
      "Build a small repeatable evaluation set before tuning prompts so improvements are measured, not guessed."
    ],
    "checklist": [
      "Structured outputs parse reliably across edge cases",
      "Prompt-injection and missing-context fallback behavior tested",
      "Token usage, latency, and eval pass rate recorded"
    ],
    "github_queries": [
      "mcp server ai agent skill",
      "prompt engineering rag evals skill"
    ],
    "origin": "added"
  },
  "cybersecurity-hardening": {
    "keywords": "cybersecurity defense hardening owasp secrets encryption tls headers csp iam threat modeling secure coding",
    "steps": "Map assets, entry points, and trust boundaries; eliminate common vulnerability classes (OWASP Top 10); harden auth, headers, dependencies, and secrets; enable audit logging; verify fixes via automated checks",
    "when_to_use": [
      "Hardening web apps, APIs, servers, CI pipelines, or developer environments",
      "Implementing secure authentication, password hashing, encryption, and secret hygiene"
    ],
    "practices": [
      "Hash passwords with Argon2id/bcrypt, enforce HTTPS/HSTS, and configure strict CORS/CSP headers.",
      "Scan dependencies for known CVEs, lock versions, and rotate any accidentally exposed tokens immediately.",
      "Apply defense-in-depth: input validation, least privilege, rate limiting, and tamper-evident logs."
    ],
    "checklist": [
      "No secrets in repository, logs, or client bundles",
      "Security headers, auth checks, and dependency audits verified",
      "Threat model covers highest-impact abuse scenarios"
    ],
    "github_queries": [
      "cybersecurity secure coding skill",
      "owasp hardening checklist skill"
    ],
    "origin": "added"
  },
  "performance-optimization": {
    "keywords": "performance profiling benchmark latency memory cpu lighthouse core web vitals caching bottleneck tuning",
    "steps": "Establish reproducible baseline metrics; profile CPU, memory, I/O, network, or SQL queries to find real bottlenecks; optimize the highest-impact hotspot first; re-benchmark under identical conditions; verify no functional regressions",
    "when_to_use": [
      "Speeding up slow code, high memory usage, sluggish web pages, or overloaded databases",
      "Optimizing Core Web Vitals, bundle sizes, API p95 latency, or batch job throughput"
    ],
    "practices": [
      "Never optimize blindly—measure first with real profilers (`cProfile`, flamegraphs, Chrome DevTools, `EXPLAIN ANALYZE`).",
      "Fix algorithmic complexity and N+1 queries before micro-tuning syntax.",
      "Watch cache invalidation complexity and memory trade-offs whenever introducing caching."
    ],
    "checklist": [
      "Before-and-after benchmarks recorded under matching workload",
      "Correctness and output equivalence verified after optimization",
      "Resource ceilings (RAM/CPU/network) confirmed"
    ],
    "github_queries": [
      "performance profiling optimization skill",
      "web vitals latency tuning skill"
    ],
    "origin": "added"
  },
  "technical-documentation": {
    "keywords": "documentation docs readme api docs runbook changelog mermaid diagrams onboarding guide wiki",
    "steps": "Identify reader persona (user, contributor, operator); lead with quickstart and concrete runnable examples; document architecture, configuration, and troubleshooting; verify every command and link; keep docs synced with code",
    "when_to_use": [
      "Writing READMEs, developer guides, API references, runbooks, changelogs, or architecture diagrams",
      "Improving onboarding clarity for open-source or internal repositories"
    ],
    "practices": [
      "Put installation and a 60-second working example near the top of every README.",
      "Document exact prerequisites, environment variables, OS quirks (Windows vs Linux), and common error fixes.",
      "Use clean tables and Mermaid diagrams where structure beats walls of prose."
    ],
    "checklist": [
      "Every code snippet and CLI command tested as written",
      "All internal links, flags, and file paths match the actual codebase",
      "Prerequisites and failure recovery steps clearly covered"
    ],
    "github_queries": [
      "technical documentation readme skill",
      "api docs mermaid diagrams skill"
    ],
    "origin": "added"
  },
  "desktop-gui-development": {
    "keywords": "desktop gui electron tauri pyqt pyside tkinter qt wpf dotnet installer packaging windows macos linux",
    "steps": "Define target OS platforms and window workflows; separate UI thread from background I/O/compute; build responsive layouts and keyboard shortcuts; handle native file dialogs and config persistence; package and test standalone installer",
    "when_to_use": [
      "Building desktop applications for Windows, macOS, or Linux (Electron, Tauri, PyQt, Tkinter, .NET)",
      "Packaging Python/JS apps into standalone executables and installers"
    ],
    "practices": [
      "Keep long-running work off the UI event loop using workers/async threads so the window never freezes.",
      "Store user settings in OS-standard app-data directories rather than the executable folder.",
      "Test DPI scaling (125%/150% on Windows), dark/light contrast, and clean uninstall behavior."
    ],
    "checklist": [
      "UI remains responsive during heavy background tasks",
      "Tested on clean machine/environment without dev dependencies",
      "Shortcuts, error dialogs, and high-DPI rendering verified"
    ],
    "github_queries": [
      "desktop gui tauri electron skill",
      "python pyqt tkinter packaging skill"
    ],
    "origin": "added"
  },
  "blockchain-web3": {
    "keywords": "blockchain web3 solidity smart contracts ethereum evm foundry hardhat wallet ethers viem gas audit",
    "steps": "Specify contract state machine, invariants, and access controls; write minimal audited-pattern contracts; test thoroughly with unit and fuzz tests on local/testnet; check reentrancy, overflow, and gas costs; verify frontend wallet flows",
    "when_to_use": [
      "Writing, testing, or reviewing EVM/Solidity smart contracts and Web3 dApp integrations",
      "Debugging RPC calls, ABI encoding, wallet signing, or gas estimation"
    ],
    "practices": [
      "Follow Checks-Effects-Interactions, use vetted standard libraries (e.g., OpenZeppelin), and enforce strict access control.",
      "Write invariant/fuzz tests covering edge balances, zero addresses, and malicious callbacks before any testnet deploy.",
      "Never commit private keys or seed phrases; treat mainnet deployments as irreversible."
    ],
    "checklist": [
      "Unit, edge-case, and fuzz tests pass on local chain",
      "Reentrancy, privilege escalation, and front-running risks reviewed",
      "Private keys excluded and testnet verification completed"
    ],
    "github_queries": [
      "solidity smart contract foundry skill",
      "web3 dapp security skill"
    ],
    "origin": "added"
  },
  "data-engineering": {
    "keywords": "data engineering etl elt pipeline polars spark airflow dbt parquet jsonl streaming warehouse data quality",
    "steps": "Define source schemas, SLAs, and target data models; implement idempotent partitioned ingestion and transforms; add schema and quality assertions; handle backfills and late-arriving records; monitor pipeline runtimes and row counts",
    "when_to_use": [
      "Building ETL/ELT pipelines, batch/streaming processors, or analytical data warehouses",
      "Converting large CSV/JSON feeds into clean Parquet/SQL tables with quality checks"
    ],
    "practices": [
      "Design every pipeline step to be idempotent and replayable by partition/date without duplicating rows.",
      "Enforce explicit schemas, null/uniqueness assertions, and dead-letter handling for malformed records.",
      "Use columnar formats (Parquet) and vectorized engines (Polars/DuckDB/Spark) for large datasets."
    ],
    "checklist": [
      "Row counts, schema checks, and duplicate checks pass end-to-end",
      "Backfill/rerun produces identical target output",
      "Memory usage and runtime scale cleanly with data growth"
    ],
    "github_queries": [
      "data engineering etl dbt skill",
      "polars duckdb pipeline skill"
    ],
    "origin": "added"
  },
  "networking-protocols": {
    "keywords": "networking tcp udp http https dns websocket tls proxy nginx caddy cors firewall ports troubleshooting",
    "steps": "Map client, proxy, DNS, firewall, and upstream hops; inspect headers, status codes, TLS handshakes, and sockets; isolate failure layer (DNS, TCP, TLS, HTTP, CORS); apply minimal clean config fix; verify connectivity end-to-end",
    "when_to_use": [
      "Debugging HTTP/HTTPS, CORS, WebSocket, reverse proxy (Nginx/Caddy), DNS, or local port issues",
      "Designing resilient network clients, retries, and proxy configurations"
    ],
    "practices": [
      "Debug bottom-up by layer: DNS resolution -> TCP port reachability -> TLS cert/SNI -> HTTP headers/CORS -> app payload.",
      "Set explicit connect and read timeouts on every network call to prevent hung processes.",
      "Configure WebSocket upgrade headers, proxy timeouts, and strict CORS origins explicitly."
    ],
    "checklist": [
      "Connectivity verified with curl/probe across actual hostnames and TLS",
      "Timeouts, retries, and error statuses handled cleanly",
      "No overly permissive firewall or wildcard credentialed CORS rules"
    ],
    "github_queries": [
      "networking http nginx debugging skill",
      "websocket tls proxy skill"
    ],
    "origin": "added"
  },
  "math-algorithms-dsa": {
    "keywords": "mathematics algorithms dsa data structures complexity big-o dynamic programming graphs trees competitive programming",
    "steps": "Formalize problem statement, constraints, and input bounds; analyze brute-force vs optimal time and space complexity; prove correctness and edge cases; implement clean modular solution; stress-test against naive reference on random inputs",
    "when_to_use": [
      "Solving algorithmic problems, designing efficient data structures, or preparing for coding interviews",
      "Verifying mathematical proofs, recurrence relations, combinatorics, or numerical precision"
    ],
    "practices": [
      "Derive time/space complexity against maximum input constraints before coding.",
      "Check boundary cases: empty input, n=1, duplicates, negative values, integer overflow, and floating-point precision.",
      "Validate tricky greedy or DP algorithms via small-input brute-force stress testing."
    ],
    "checklist": [
      "Time and space complexity meet problem bounds",
      "Edge cases and stress tests pass with zero discrepancies",
      "Math steps verified independently"
    ],
    "github_queries": [
      "algorithms data structures dsa skill",
      "competitive programming math skill"
    ],
    "origin": "added"
  },
  "social-media-content": {
    "keywords": "social media reels shorts instagram youtube content calendar hooks thumbnails analytics creator growth",
    "steps": "Define target audience, platform format, and content pillar; craft strong hook, value beat, and visual packaging; adapt aspect ratio, captions, and metadata per platform; check rights and accuracy; review retention and CTR metrics to iterate",
    "when_to_use": [
      "Planning creator content calendars, short-form Reels/Shorts, thumbnails, and channel packaging",
      "Repurposing long-form content across YouTube, Instagram, X, and LinkedIn"
    ],
    "practices": [
      "Optimize packaging (title + thumbnail + first 3 seconds) as one cohesive promise.",
      "Use burned-in readable captions with safe margins so videos work muted on mobile feeds.",
      "Track retention drop-offs and click-through metrics over multiple posts rather than chasing single-post noise."
    ],
    "checklist": [
      "Format, duration, and captions match each platform's specs",
      "Claims, music rights, and brand/creator credits verified",
      "Clear posting checklist and metric review loop defined"
    ],
    "github_queries": [
      "social media creator workflow skill",
      "short form video hooks skill"
    ],
    "origin": "added"
  }
}


def render_skill_md(key: str, spec: dict) -> str:
    title = key.replace("-", " ").title()
    workflow_lines = []
    for i, step in enumerate(spec["steps"].split(";"), 1):
        cleaned = step.strip().rstrip(".")
        if cleaned:
            workflow_lines.append(f"{i}. {cleaned}.")
    when_lines = "\n".join(f"- {item}" for item in spec.get("when_to_use", []))
    practice_lines = "\n".join(f"- {item}" for item in spec.get("practices", []))
    check_lines = "\n".join(f"- [ ] {item}" for item in spec.get("checklist", []))
    query_lines = "\n".join(f"- `{q}`" for q in spec.get("github_queries", []))

    sections = [
        "---",
        f"name: {key}",
        f"description: {spec['keywords']}",
        "---",
        f"# {title}",
        "",
        "## Workflow",
        "\n".join(workflow_lines),
        "",
        "## When to Use",
        when_lines,
        "",
        "## Core Practices & Standards",
        practice_lines,
        "",
        "## Deliverables & Verification Checklist",
        check_lines,
        "",
        "## GitHub Skill Research Queries",
        'Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:',
        query_lines,
        "",
        "Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.",
        "",
    ]
    return "\n".join(sections)


def build_all(base: Path = BASE, check_only: bool = False) -> int:
    catalog = {}
    issues = []
    lib_dir = base / "library"
    for key, spec in SKILLS.items():
        catalog[key] = [spec["keywords"], spec["steps"]]
        skill_dir = lib_dir / key
        skill_file = skill_dir / "SKILL.md"
        expected = render_skill_md(key, spec)
        if check_only:
            if not skill_file.is_file():
                issues.append(f"Missing: {skill_file}")
            elif skill_file.read_text(encoding="utf-8") != expected:
                issues.append(f"Differs from spec: {skill_file}")
        else:
            skill_dir.mkdir(parents=True, exist_ok=True)
            skill_file.write_text(expected, encoding="utf-8")

    catalog_file = base / "catalog.json"
    expected_catalog = json.dumps(catalog, indent=2, ensure_ascii=False) + "\n"
    if check_only:
        if not catalog_file.is_file():
            issues.append(f"Missing: {catalog_file}")
        elif catalog_file.read_text(encoding="utf-8") != expected_catalog:
            issues.append("catalog.json differs from build.py spec")
        if issues:
            for item in issues:
                print(item, file=sys.stderr)
            return 1
        print(f"OK: {len(SKILLS)} skills and catalog.json are in sync.")
        return 0

    catalog_file.write_text(expected_catalog, encoding="utf-8")
    print(f"Built {len(SKILLS)} skills and updated catalog.json.")
    return 0


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Verify files match build.py without modifying them.")
    args = parser.parse_args()
    sys.exit(build_all(BASE, check_only=args.check))


if __name__ == "__main__":
    main()
