---
name: php-laravel-wordpress
description: php php8 vanilla php pdo mysql composer laravel wordpress blade plugins themes xampp apache
---
# Php Laravel Wordpress

## Workflow
1. Configure strict PHP 8+ types and error reporting.
2. structure routing, templates, and PDO database access.
3. harden against SQLi, XSS, and CSRF.
4. test locally across target PHP runtime.
5. verify deployment config.

## When to Use
- Building vanilla PHP 8+ & MySQL web apps, Laravel projects, or WordPress themes/plugins
- Securing or upgrading legacy PHP codebases

## Core Practices & Standards
- Enable `declare(strict_types=1);`, use prepared statements (`PDO`) exclusively, and escape output with `htmlspecialchars(..., ENT_QUOTES, 'UTF-8')`.
- Implement CSRF tokens on state-changing forms, secure session cookies (`HttpOnly`, `SameSite`, `Secure`), and strict file-upload validation.
- Keep database credentials outside webroot or in environment configuration.

## Deliverables & Verification Checklist
- [ ] Zero SQL injection, XSS, or unvalidated upload vectors
- [ ] Works cleanly on target PHP 8+ version with no deprecated warnings
- [ ] Database queries, sessions, and redirects tested end-to-end

## GitHub Skill Research Queries
Use `python manager.py search "<query>" --online` or `python manager.py ensure "<query>" --online` to discover deeper community skills on GitHub:
- `php laravel mysql coding skill`
- `wordpress plugin development skill`

Use only available tools and authorized resources. Report missing dependencies and unverified results. Never claim execution without evidence.
