#!/usr/bin/env python3
"""Architecture Template Wizard — Interactive CLI for generating project architecture documents.

Usage:
    python init.py                          # Interactive mode
    python init.py --ai-native              # AI-native interactive mode
    python init.py --config FILE.json       # Non-interactive from JSON config
    python init.py --output PATH            # Custom output directory
    python init.py --ai-native --output PATH
"""

import json
import os
import re
import sys
import shutil
from datetime import datetime, timezone
from pathlib import Path


# ── Constants ──────────────────────────────────────────────────────────────

BANNER = r"""
    ╔══════════════════════════════════════════════════════════════╗
    ║                                                              ║
    ║     █████╗ ██████╗  ██████╗██╗  ██╗                         ║
    ║    ██╔══██╗██╔══██╗██╔════╝██║  ██║                         ║
    ║    ███████║██████╔╝██║     ███████║                         ║
    ║    ██╔══██║██╔══██╗██║     ██╔══██║                         ║
    ║    ██║  ██║██║  ██║╚██████╗██║  ██║                         ║
    ║    ╚═╝  ╚═╝╚═╝  ╚═╝ ╚═════╝╚═╝  ╚═╝                         ║
    ║                                                              ║
    ║       Architecture Template Wizard v1.0.0                    ║
    ║       Generate complete project architecture docs            ║
    ║                                                              ║
    ╚══════════════════════════════════════════════════════════════╝
"""

TEMPLATES = [
    ("01-charter",           "Project Charter",                True),
    ("02-prd",               "Product Requirements Document",   True),
    ("03-architecture",      "System Architecture",             True),
    ("04-data-model",        "Data Model",                      False),
    ("05-api-contract",      "API Contract",                    False),
    ("06-ai-spec",           "AI Specification",                False),
    ("07-agent-rules",       "Agent Rules",                     False),
    ("08-evaluation",        "Evaluation",                      False),
    ("09-security-privacy",  "Security & Privacy",              True),
    ("10-implementation-plan","Implementation Plan",             True),
]

PLACEHOLDER_RE = re.compile(r"\{\{\s*([A-Z_][A-Z0-9_]*)\s*\}\}")
AI_NATIVE_START_RE = re.compile(r"<!--\s*AI-NATIVE\s*:\s*START\s*-->", re.IGNORECASE)
AI_NATIVE_END_RE = re.compile(r"<!--\s*AI-NATIVE\s*:\s*END\s*-->", re.IGNORECASE)
CODE_FENCE_RE = re.compile(r"^```")


# ── Input helpers ──────────────────────────────────────────────────────────

def prompt(text: str, default: str = "", required: bool = False) -> str:
    """Prompt the user for text input with an optional default value.

    Args:
        text: The prompt text to display.
        default: Default value if user enters nothing.
        required: If True, requires non-empty input (re-prompts on blank).

    Returns:
        The user's input, or the default if provided and input was empty.
    """
    suffix = ""
    if default:
        suffix = f" [{default}]"
    elif required:
        suffix = " (required)"

    while True:
        try:
            value = input(f"  {text}{suffix}: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            raise

        if not value and default:
            return default
        if not value and required:
            print(f"  [!] This field is required. Please enter a value.")
            continue
        return value


def prompt_yn(text: str, default: bool = True) -> bool:
    """Prompt the user for a yes/no response.

    Args:
        text: The prompt text.
        default: The default if user presses Enter without input.

    Returns:
        True for yes, False for no.
    """
    yn = "Y/n" if default else "y/N"
    while True:
        try:
            value = input(f"  {text} [{yn}]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            raise

        if not value:
            return default
        if value in ("y", "yes"):
            return True
        if value in ("n", "no"):
            return False
        print(f"  [!] Please enter 'y' or 'n'.")


# ── AI-Native detection ────────────────────────────────────────────────────

def detect_ai_native_config(base_dir: Path) -> dict:
    """Auto-detect AI-native configuration from project files.

    Scans the given directory for:
        - .mcp.json → MCP server list
        - CLAUDE.md → path reference
        - .claude/skills/ → skills directory listing
        - .codegraph/ → code index tool presence

    Args:
        base_dir: The project root directory to scan.

    Returns:
        A dict with keys: mcp_servers, claude_md_path, skills_dir, code_index_tool,
        agent_types, mcp_json_path.
    """
    config = {
        "mcp_servers": "None detected",
        "claude_md_path": "None detected",
        "skills_dir": "None detected",
        "code_index_tool": "None detected",
        "agent_types": "None detected",
        "mcp_json_path": "None detected",
    }

    # .mcp.json
    mcp_json = base_dir / ".mcp.json"
    if mcp_json.exists():
        config["mcp_json_path"] = str(mcp_json)
        try:
            with open(mcp_json, "r", encoding="utf-8") as f:
                mcp_data = json.load(f)
            servers = mcp_data.get("mcpServers", {})
            if servers:
                names = list(servers.keys())
                config["mcp_servers"] = ", ".join(names)
            else:
                config["mcp_servers"] = "No servers defined"
        except (json.JSONDecodeError, OSError):
            config["mcp_servers"] = "Error reading .mcp.json"

    # CLAUDE.md
    claude_md = base_dir / "CLAUDE.md"
    if claude_md.exists():
        config["claude_md_path"] = str(claude_md)

    # .claude/skills/
    skills_dir = base_dir / ".claude" / "skills"
    if skills_dir.is_dir():
        try:
            skills = [
                p.name for p in skills_dir.iterdir()
                if p.is_dir() or p.suffix in (".md", ".json")
            ]
            if skills:
                config["skills_dir"] = str(skills_dir)
                config["agent_types"] = ", ".join(sorted(skills[:8]))
                if len(skills) > 8:
                    config["agent_types"] += f" (+{len(skills) - 8} more)"
        except OSError:
            pass

    # .codegraph/
    codegraph_dir = base_dir / ".codegraph"
    if codegraph_dir.is_dir():
        config["code_index_tool"] = "Codegraph (pre-built symbol index)"

    return config


# ── Metadata collection ───────────────────────────────────────────────────

def collect_metadata(ai_native: bool, base_dir: Path) -> dict:
    """Interactively collect project metadata from the user.

    Args:
        ai_native: Whether AI-native mode is active.
        base_dir: The project root directory for auto-detection.

    Returns:
        A dict of placeholder key → value mappings.
    """
    print()
    print("  ── Project Metadata ──")
    print("  (Press Enter to accept defaults, Ctrl+C to cancel)")
    print()

    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")

    data = {}
    data["PROJECT_NAME"] = prompt("Project name", default="My Project", required=True)
    data["CODENAME"] = prompt("Codename", default=data["PROJECT_NAME"].split()[0].upper())
    data["VERSION"] = prompt("Version", default="0.1.0")
    data["CREATED_AT"] = prompt("Created date", default=now)
    data["UPDATED_AT"] = prompt("Updated date", default=now)
    data["AUTHOR"] = prompt("Author / Team", default=os.environ.get("USER", os.environ.get("USERNAME", "Team")))
    data["REPO_URL"] = prompt("Repository URL", default="https://github.com/org/repo")

    # Vision & goals
    print()
    print("  ── Vision & Goals ──")
    print()
    data["VISION"] = prompt("Project vision (one sentence)", default="A tool that helps teams ship faster.", required=True)
    data["GOAL_1"] = prompt("Goal 1", default="Launch MVP")
    data["GOAL_1_METRIC"] = prompt("  Goal 1 metric", default="Signups in first month")
    data["GOAL_2"] = prompt("Goal 2", default="Achieve product-market fit")
    data["GOAL_2_METRIC"] = prompt("  Goal 2 metric", default="Retention rate after 30 days")
    data["GOAL_3"] = prompt("Goal 3", default="Scale to 1K users")
    data["GOAL_3_METRIC"] = prompt("  Goal 3 metric", default="Monthly active users")
    data["NON_GOAL_1"] = prompt("Non-goal 1", default="Mobile app")
    data["NON_GOAL_2"] = prompt("Non-goal 2", default="Offline support")
    data["NON_GOAL_3"] = prompt("Non-goal 3", default="Multi-language in v1")

    # Stakeholders
    print()
    print("  ── Stakeholders ──")
    print()
    data["PO_NAME"] = prompt("Product Owner name", default="Alice")
    data["PO_RESPONSIBILITY"] = prompt("  PO responsibility", default="Define requirements and priorities")
    data["PO_CONTACT"] = prompt("  PO contact", default="alice@example.com")
    data["TL_NAME"] = prompt("Tech Lead name", default="Bob")
    data["TL_RESPONSIBILITY"] = prompt("  TL responsibility", default="Architecture and technical decisions")
    data["TL_CONTACT"] = prompt("  TL contact", default="bob@example.com")
    data["DEV_NAME"] = prompt("Developer name", default="Team")
    data["DEV_RESPONSIBILITY"] = prompt("  Dev responsibility", default="Implementation and testing")
    data["DEV_CONTACT"] = prompt("  Dev contact", default="dev@example.com")

    # Metrics
    print()
    print("  ── Success Metrics ──")
    print()
    data["METRIC_1_NAME"] = prompt("Metric 1 name", default="User Adoption")
    data["METRIC_1_TARGET"] = prompt("  Target", default="100 signups")
    data["METRIC_1_METHOD"] = prompt("  Measurement method", default="Database query")
    data["METRIC_1_FREQ"] = prompt("  Frequency", default="Weekly")
    data["METRIC_2_NAME"] = prompt("Metric 2 name", default="Performance")
    data["METRIC_2_TARGET"] = prompt("  Target", default="P95 < 200ms")
    data["METRIC_2_METHOD"] = prompt("  Measurement method", default="APM dashboard")
    data["METRIC_2_FREQ"] = prompt("  Frequency", default="Daily")

    # Tech stack
    print()
    print("  ── Tech Stack ──")
    print()
    data["LANG"] = prompt("Language", default="Python")
    data["LANG_ALT"] = prompt("  Alternative", default="TypeScript")
    data["LANG_REASON"] = prompt("  Reason", default="Team expertise")
    data["FRAMEWORK"] = prompt("Framework", default="Streamlit")
    data["FRAMEWORK_ALT"] = prompt("  Alternative", default="FastAPI")
    data["FRAMEWORK_REASON"] = prompt("  Reason", default="Rapid prototyping")
    data["DB"] = prompt("Database", default="PostgreSQL")
    data["DB_ALT"] = prompt("  Alternative", default="SQLite")
    data["DB_REASON"] = prompt("  Reason", default="Reliability")
    data["DEPLOY"] = prompt("Deployment", default="Docker + Vercel")
    data["DEPLOY_ALT"] = prompt("  Alternative", default="AWS ECS")
    data["DEPLOY_REASON"] = prompt("  Reason", default="Simplicity")

    # Constraints
    print()
    print("  ── Constraints & Assumptions ──")
    print()
    data["CONSTRAINT_1"] = prompt("Constraint 1", default="Must run on CPU-only instances")
    data["CONSTRAINT_2"] = prompt("Constraint 2", default="Budget < $500/month")
    data["ASSUMPTION_1"] = prompt("Assumption 1", default="Users have modern browser")
    data["ASSUMPTION_2"] = prompt("Assumption 2", default="Internet connectivity available")

    # Architecture placeholders
    print()
    print("  ── Architecture Quick Fill ──")
    print()
    data["USER_ROLE"] = prompt("Primary user role", default="End User")
    data["USER_DESC"] = prompt("  User description", default="A person who uses the application")
    data["SYSTEM_DESC"] = prompt("System description", default="Core application providing value to users")
    data["EXT_SYSTEM_1"] = prompt("External system 1", default="Payment Gateway")
    data["EXT_SYSTEM_1_DESC"] = prompt("  Description", default="Handles payment processing")
    data["USER_INTERACTION"] = prompt("User interaction", default="Views and manages data")
    data["SYSTEM_INTEGRATION"] = prompt("System integration", default="Sends payment requests")
    data["WEB_APP"] = prompt("Web app name", default="Web Frontend")
    data["WEB_TECH"] = prompt("  Tech", default="React")
    data["WEB_DESC"] = prompt("  Description", default="User-facing single-page application")
    data["API_SERVER"] = prompt("API server name", default="Backend API")
    data["API_TECH"] = prompt("  Tech", default="FastAPI")
    data["API_DESC"] = prompt("  Description", default="REST API for business logic")
    data["DATABASE"] = prompt("Database name", default="Primary DB")
    data["DB_TECH"] = prompt("  Tech", default="PostgreSQL")
    data["DB_DESC"] = prompt("  Description", default="Persistent data store")
    data["PROTOCOL"] = prompt("Web protocol", default="HTTPS")
    data["API_PROTOCOL"] = prompt("API protocol", default="REST/JSON")
    data["DB_PROTOCOL"] = prompt("DB protocol", default="SQL/TCP")

    # Module decomposition
    data["MOD1_NAME"] = prompt("Module 1 name", default="auth")
    data["MOD1_RESP"] = prompt("  Responsibility", default="User authentication and authorization")
    data["MOD1_TECH"] = prompt("  Tech", default="JWT + OAuth2")
    data["MOD1_IFACE"] = prompt("  Interface", default="REST /login, /register")
    data["MOD1_DEPS"] = prompt("  Dependencies", default="DB")
    data["MOD2_NAME"] = prompt("Module 2 name", default="core")
    data["MOD2_RESP"] = prompt("  Responsibility", default="Business logic and workflows")
    data["MOD2_TECH"] = prompt("  Tech", default="Python")
    data["MOD2_IFACE"] = prompt("  Interface", default="Internal API")
    data["MOD2_DEPS"] = prompt("  Dependencies", default="auth, DB")
    data["MOD3_NAME"] = prompt("Module 3 name", default="api")
    data["MOD3_RESP"] = prompt("  Responsibility", default="External API endpoints")
    data["MOD3_TECH"] = prompt("  Tech", default="FastAPI")
    data["MOD3_IFACE"] = prompt("  Interface", default="REST")
    data["MOD3_DEPS"] = prompt("  Dependencies", default="core, auth")
    data["MOD4_NAME"] = prompt("Module 4 name", default="frontend")
    data["MOD4_RESP"] = prompt("  Responsibility", default="User interface")
    data["MOD4_TECH"] = prompt("  Tech", default="React")
    data["MOD4_IFACE"] = prompt("  Interface", default="HTTP")
    data["MOD4_DEPS"] = prompt("  Dependencies", default="api")

    # Tech details
    data["LAYER_1"] = prompt("Layer 1", default="Frontend")
    data["TECH_1"] = prompt("  Tech", default="React 19")
    data["VER_1"] = prompt("  Version", default="19.x")
    data["USE_1"] = prompt("  Use", default="UI rendering")
    data["WHY_1"] = prompt("  Why", default="Team familiarity, ecosystem")
    data["LAYER_2"] = prompt("Layer 2", default="Backend")
    data["TECH_2"] = prompt("  Tech", default="Python 3.12")
    data["VER_2"] = prompt("  Version", default="3.12")
    data["USE_2"] = prompt("  Use", default="Business logic, API")
    data["WHY_2"] = prompt("  Why", default="Type safety, performance")
    data["LAYER_3"] = prompt("Layer 3", default="Database")
    data["TECH_3"] = prompt("  Tech", default="PostgreSQL")
    data["VER_3"] = prompt("  Version", default="16")
    data["USE_3"] = prompt("  Use", default="Persistent storage")
    data["WHY_3"] = prompt("  Why", default="Reliability, extensions")
    data["LAYER_4"] = prompt("Layer 4", default="Deployment")
    data["TECH_4"] = prompt("  Tech", default="Docker")
    data["VER_4"] = prompt("  Version", default="27")
    data["USE_4"] = prompt("  Use", default="Containerization")
    data["WHY_4"] = prompt("  Why", default="Portability, reproducibility")

    # Deployment
    data["ENV_NAME"] = prompt("Env name", default="Production")
    data["COMPONENT_1"] = prompt("Component 1", default="Load Balancer")
    data["COMPONENT_2"] = prompt("Component 2", default="App Server")
    data["COMPONENT_3"] = prompt("Component 3", default="Database Cluster")

    # Cross-cutting
    data["LOG_SOLUTION"] = prompt("Logging solution", default="Structured JSON logging")
    data["LOG_TOOL"] = prompt("  Tool", default="structlog / winston")
    data["MONITOR_SOLUTION"] = prompt("Monitoring solution", default="Metrics + Traces + Logs")
    data["MONITOR_TOOL"] = prompt("  Tool", default="OpenTelemetry + Grafana")
    data["CONFIG_SOLUTION"] = prompt("Config solution", default="Environment variables + config file")
    data["CONFIG_TOOL"] = prompt("  Tool", default="python-dotenv / dotenv")
    data["ERROR_SOLUTION"] = prompt("Error handling solution", default="Global error boundary + structured errors")
    data["ERROR_TOOL"] = prompt("  Tool", default="Custom error types")
    data["AUTH_SOLUTION"] = prompt("Auth solution", default="JWT + RBAC")
    data["AUTH_TOOL"] = prompt("  Tool", default="OAuth2 / Clerk / Auth0")

    # ADR
    data["ADR1_TITLE"] = prompt("ADR-001 title", default="Use microservices architecture")
    data["ADR1_STATUS"] = prompt("  Status", default="Proposed")
    data["ADR1_CONTEXT"] = prompt("  Context", default="Monolith is becoming hard to scale")
    data["ADR1_DECISION"] = prompt("  Decision", default="Adopt microservices")
    data["ADR1_CONSEQUENCES"] = prompt("  Consequences", default="Increased operational complexity")

    # Fill remaining global placeholders with sensible defaults
    _fill_default_placeholders(data)

    if ai_native:
        _collect_ai_native_fields(data, base_dir)

    return data


def _fill_default_placeholders(data: dict) -> None:
    """Fill any remaining known placeholders with sensible defaults.

    Covers all placeholders found across the 10 templates so that
    --config mode can also work with a sparse JSON input.

    Args:
        data: Mutable dict of placeholder → value. Only sets keys not already present.
    """
    defaults = {
        # Charter fields (collected by collect_metadata)
        "GOAL_1": "Launch MVP",
        "GOAL_1_METRIC": "Signups in first month",
        "GOAL_2": "Achieve product-market fit",
        "GOAL_2_METRIC": "Retention rate after 30 days",
        "GOAL_3": "Scale to 1K users",
        "GOAL_3_METRIC": "Monthly active users",
        "NON_GOAL_1": "Mobile app",
        "NON_GOAL_2": "Offline support",
        "NON_GOAL_3": "Multi-language in v1",
        "PO_NAME": "Alice",
        "PO_RESPONSIBILITY": "Define requirements and priorities",
        "PO_CONTACT": "alice@example.com",
        "TL_NAME": "Bob",
        "TL_RESPONSIBILITY": "Architecture and technical decisions",
        "TL_CONTACT": "bob@example.com",
        "DEV_NAME": "Team",
        "DEV_RESPONSIBILITY": "Implementation and testing",
        "DEV_CONTACT": "dev@example.com",
        "METRIC_1_NAME": "User Adoption",
        "METRIC_1_TARGET": "100 signups",
        "METRIC_1_METHOD": "Database query",
        "METRIC_1_FREQ": "Weekly",
        "METRIC_2_NAME": "Performance",
        "METRIC_2_TARGET": "P95 < 200ms",
        "METRIC_2_METHOD": "APM dashboard",
        "METRIC_2_FREQ": "Daily",
        "LANG": "Python",
        "LANG_ALT": "TypeScript",
        "LANG_REASON": "Team expertise",
        "FRAMEWORK": "Streamlit",
        "FRAMEWORK_ALT": "FastAPI",
        "FRAMEWORK_REASON": "Rapid prototyping",
        "DB": "PostgreSQL",
        "DB_ALT": "SQLite",
        "DB_REASON": "Reliability",
        "DEPLOY": "Docker + Vercel",
        "DEPLOY_ALT": "AWS ECS",
        "DEPLOY_REASON": "Simplicity",
        "CONSTRAINT_1": "Must run on CPU-only instances",
        "CONSTRAINT_2": "Budget < $500/month",
        "ASSUMPTION_1": "Users have modern browser",
        "ASSUMPTION_2": "Internet connectivity available",
        # Architecture fields
        "USER_ROLE": "End User",
        "USER_DESC": "A person who uses the application",
        "SYSTEM_DESC": "Core application providing value to users",
        "EXT_SYSTEM_1": "Payment Gateway",
        "EXT_SYSTEM_1_DESC": "Handles payment processing",
        "USER_INTERACTION": "Views and manages data",
        "SYSTEM_INTEGRATION": "Sends payment requests",
        "WEB_APP": "Web Frontend",
        "WEB_TECH": "React",
        "WEB_DESC": "User-facing single-page application",
        "API_SERVER": "Backend API",
        "API_TECH": "FastAPI",
        "API_DESC": "REST API for business logic",
        "DATABASE": "Primary DB",
        "DB_TECH": "PostgreSQL",
        "DB_DESC": "Persistent data store",
        "PROTOCOL": "HTTPS",
        "API_PROTOCOL": "REST/JSON",
        "DB_PROTOCOL": "SQL/TCP",
        "MOD1_NAME": "auth",
        "MOD1_RESP": "User authentication and authorization",
        "MOD1_TECH": "JWT + OAuth2",
        "MOD1_IFACE": "REST /login, /register",
        "MOD1_DEPS": "DB",
        "MOD2_NAME": "core",
        "MOD2_RESP": "Business logic and workflows",
        "MOD2_TECH": "Python",
        "MOD2_IFACE": "Internal API",
        "MOD2_DEPS": "auth, DB",
        "MOD3_NAME": "api",
        "MOD3_RESP": "External API endpoints",
        "MOD3_TECH": "FastAPI",
        "MOD3_IFACE": "REST",
        "MOD3_DEPS": "core, auth",
        "MOD4_NAME": "frontend",
        "MOD4_RESP": "User interface",
        "MOD4_TECH": "React",
        "MOD4_IFACE": "HTTP",
        "MOD4_DEPS": "api",
        "LAYER_1": "Frontend",
        "TECH_1": "React 19",
        "VER_1": "19.x",
        "USE_1": "UI rendering",
        "WHY_1": "Team familiarity, ecosystem",
        "LAYER_2": "Backend",
        "TECH_2": "Python 3.12",
        "VER_2": "3.12",
        "USE_2": "Business logic, API",
        "WHY_2": "Type safety, performance",
        "LAYER_3": "Database",
        "TECH_3": "PostgreSQL",
        "VER_3": "16",
        "USE_3": "Persistent storage",
        "WHY_3": "Reliability, extensions",
        "LAYER_4": "Deployment",
        "TECH_4": "Docker",
        "VER_4": "27",
        "USE_4": "Containerization",
        "WHY_4": "Portability, reproducibility",
        "ENV_NAME": "Production",
        "COMPONENT_1": "Load Balancer",
        "COMPONENT_2": "App Server",
        "COMPONENT_3": "Database Cluster",
        "LOG_SOLUTION": "Structured JSON logging",
        "LOG_TOOL": "structlog / winston",
        "MONITOR_SOLUTION": "Metrics + Traces + Logs",
        "MONITOR_TOOL": "OpenTelemetry + Grafana",
        "CONFIG_SOLUTION": "Environment variables + config file",
        "CONFIG_TOOL": "python-dotenv / dotenv",
        "ERROR_SOLUTION": "Global error boundary + structured errors",
        "ERROR_TOOL": "Custom error types",
        "AUTH_SOLUTION": "JWT + RBAC",
        "AUTH_TOOL": "OAuth2 / Clerk / Auth0",
        "ADR1_TITLE": "Use microservices architecture",
        "ADR1_STATUS": "Proposed",
        "ADR1_CONTEXT": "Monolith is becoming hard to scale",
        "ADR1_DECISION": "Adopt microservices",
        "ADR1_CONSEQUENCES": "Increased operational complexity",
        # AI-native config fields
        "CLAUDE_MD_PATH": "CLAUDE.md",
        "MCP_JSON_PATH": ".mcp.json",
        "SKILLS_DIR": ".claude/skills/",
        "MCP_SERVERS": "filesystem, codegraph, context7",
        "AGENT_TYPES": "arch-wizard, brainstorming, systematic-debugging",
        "CODE_INDEX_TOOL": "Codegraph (pre-built symbol index)",
        "AGENT1_NAME": "arch-wizard",
        "AGENT1_ROLE": "Architecture design and documentation",
        "AGENT1_TOOLS": "filesystem, codegraph, context7",
        "AGENT1_MODEL": "Claude Opus 4.5",
        "AGENT1_CONSTRAINTS": "Only reads/writes docs/architecture/",
        "AGENT2_NAME": "code-reviewer",
        "AGENT2_ROLE": "Code review and quality assurance",
        "AGENT2_TOOLS": "filesystem, codegraph, playwright",
        "AGENT2_MODEL": "Claude Sonnet 4.5",
        "AGENT2_CONSTRAINTS": "Never commits without approval",
        "MCP_SERVER_1": "filesystem",
        "MCP_SERVER_2": "codegraph",
        "EXT_RESOURCE_1": "Project filesystem",
        "EXT_RESOURCE_2": "Code knowledge graph",
        # PRD fields
        "PROBLEM": "Users need a simpler way to accomplish their tasks.",
        "SOLUTION": "An AI-powered tool that automates the workflow.",
        "TARGET_USER": "End users with basic technical skills",
        "USER_STORY_1": "As a user, I want to sign up easily.",
        "USER_STORY_2": "As a user, I want to view my dashboard.",
        "USER_STORY_3": "As a user, I want to export my data.",
        "USER_STORY_1_ACCEPT": "User can create account with email.",
        "USER_STORY_2_ACCEPT": "Dashboard shows key metrics.",
        "USER_STORY_3_ACCEPT": "Data exports in CSV format.",
        "MVP_SCOPE": "Core workflow with essential features only.",
        "MVP_OUT": "Advanced analytics, team features.",
        "SUCCESS_CRITERIA_1": "Users complete onboarding in < 5 min.",
        "SUCCESS_CRITERIA_2": "Core task completion rate > 80%.",
        "SUCCESS_CRITERIA_3": "NPS score > 30 after 30 days.",
        "RISK_1": "Scope creep",
        "RISK_1_MITIGATION": "Strict MVP definition and change control",
        "RISK_2": "Technical debt",
        "RISK_2_MITIGATION": "Weekly refactoring time allocated",
        "COMPETITOR_1": "Existing solution A",
        "COMPETITOR_1_STRENGTH": "Market presence",
        "COMPETITOR_1_WEAKNESS": "High cost",
        "COMPETITOR_2": "Existing solution B",
        "COMPETITOR_2_STRENGTH": "Feature completeness",
        "COMPETITOR_2_WEAKNESS": "Complex UX",
        # Data model
        "ENTITY_1": "User",
        "ENTITY_1_DESC": "Represents an authenticated user",
        "ENTITY_1_ATTRS": "id, email, name, created_at, updated_at",
        "ENTITY_2": "Project",
        "ENTITY_2_DESC": "A project container for user work",
        "ENTITY_2_ATTRS": "id, name, description, owner_id, created_at",
        "ENTITY_3": "Task",
        "ENTITY_3_DESC": "An actionable item within a project",
        "ENTITY_3_ATTRS": "id, title, status, project_id, assignee_id",
        "REL_1": "User 1:N Project",
        "REL_1_DESC": "A user owns many projects",
        "REL_2": "Project 1:N Task",
        "REL_2_DESC": "A project contains many tasks",
        "REL_3": "User N:N Task",
        "REL_3_DESC": "Tasks can be assigned to multiple users",
        "INDEX_1": "idx_user_email ON User(email)",
        "INDEX_2": "idx_task_status ON Task(status)",
        "MIGRATION_STRATEGY": "Incremental with versioned SQL files",
        "BACKUP_STRATEGY": "Daily pg_dump with 30-day retention",
        # API contract
        "API_TITLE": "Service API",
        "API_DESCRIPTION": "REST API for the core service",
        "API_BASE_URL": "https://api.example.com/v1",
        "EP_1_METHOD": "GET",
        "EP_1_PATH": "/users",
        "EP_1_DESC": "List all users",
        "EP_2_METHOD": "POST",
        "EP_2_PATH": "/users",
        "EP_2_DESC": "Create a new user",
        "EP_3_METHOD": "GET",
        "EP_3_PATH": "/users/{id}",
        "EP_3_DESC": "Get user by ID",
        "AUTH_TYPE": "Bearer JWT",
        "RATE_LIMIT": "100 requests/minute per user",
        "API_VERSIONING": "URL path versioning (/v1, /v2)",
        "ERROR_FORMAT": '{"error": {"code": "string", "message": "string"}}',
        # AI spec
        "MODEL_1_NAME": "Claude Sonnet 4.5",
        "MODEL_1_PURPOSE": "Primary coding agent",
        "MODEL_1_TEMP": "0.3",
        "MODEL_1_MAX_TOK": "8192",
        "MODEL_1_COST": "$3/$15 per 1M",
        "MODEL_1_PROVIDER": "Anthropic",
        "MODEL_1_LATENCY": "< 2s",
        "MODEL_2_NAME": "Claude Opus 4.5",
        "MODEL_2_PURPOSE": "Complex reasoning & planning",
        "MODEL_2_TEMP": "0.1",
        "MODEL_2_MAX_TOK": "4096",
        "MODEL_2_COST": "$15/$75 per 1M",
        "MODEL_2_PROVIDER": "Anthropic",
        "MODEL_2_LATENCY": "< 5s",
        "MODEL_3_NAME": "Claude Haiku 4.5",
        "MODEL_3_PURPOSE": "Simple tasks, classification",
        "MODEL_3_TEMP": "0.2",
        "MODEL_3_MAX_TOK": "2048",
        "MODEL_3_COST": "$1/$5 per 1M",
        "MODEL_3_PROVIDER": "Anthropic",
        "MODEL_3_LATENCY": "< 1s",
        "MODEL_4_NAME": "DeepSeek V4",
        "MODEL_4_PURPOSE": "Code generation, review",
        "MODEL_4_TEMP": "0.3",
        "MODEL_4_MAX_TOK": "8192",
        "MODEL_4_COST": "$0.50/$2 per 1M",
        "MODEL_4_PROVIDER": "DeepSeek",
        "MODEL_4_LATENCY": "< 3s",
        "MODEL_5_NAME": "GPT-5",
        "MODEL_5_PURPOSE": "Fallback for complex tasks",
        "MODEL_5_TEMP": "0.3",
        "MODEL_5_MAX_TOK": "8192",
        "MODEL_5_COST": "$5/$25 per 1M",
        "MODEL_5_PROVIDER": "OpenAI",
        "MODEL_5_LATENCY": "< 4s",
        "MODEL_1_RATIONALE": "Best balance of cost and capability for coding",
        "MODEL_2_RATIONALE": "Highest reasoning quality for architecture decisions",
        "MODEL_3_RATIONALE": "Fastest, cheapest for simple tasks",
        "MODEL_4_RATIONALE": "Cost-effective for code generation",
        "MODEL_5_RATIONALE": "Broad knowledge, good fallback",
        "SYSTEM_PROMPT_ROLE": "You are an expert software engineer.",
        "SYSTEM_PROMPT_BOUNDARIES": "Only answer questions about the codebase.",
        "SYSTEM_PROMPT_OUTPUT_FORMAT": "Use markdown with code blocks.",
        "SYSTEM_PROMPT_GUARDRAILS": "Do not generate harmful or malicious code.",
        "SYSTEM_PROMPT_TEMPLATE": "You are a {{ ROLE }}. Follow these rules:\n1. {{ RULE_1 }}\n2. {{ RULE_2 }}",
        "FEWSHOT_SCENARIO_1": "Code review",
        "FEWSHOT_COUNT_1": "3",
        "FEWSHOT_SOURCE_1": "Curated from past reviews",
        "FEWSHOT_REFRESH_1": "Monthly",
        "FEWSHOT_SCENARIO_2": "Bug fix",
        "FEWSHOT_COUNT_2": "2",
        "FEWSHOT_SOURCE_2": "Git history",
        "FEWSHOT_REFRESH_2": "Weekly",
        "FEWSHOT_SCENARIO_3": "Feature implementation",
        "FEWSHOT_COUNT_3": "2",
        "FEWSHOT_SOURCE_3": "Design docs",
        "FEWSHOT_REFRESH_3": "Per feature",
        "COT_SCENARIOS": "Complex debugging, architecture decisions",
        "COT_TRIGGER": "Task complexity score > 7/10",
        "COT_FORMAT": '<thinking>...</thinking> followed by <response>...</response>',
        "COT_VALIDATION": "Parse thinking tags and verify reasoning chain",
        "JSON_SCHEMA_VALIDATION": "Validate output against JSON Schema",
        "PYDANTIC_MAPPING": "Map LLM output to Pydantic models",
        "PARSE_TOLERANCE": "Strip markdown fences, extract JSON from text",
        "CONTEXT_BUDGET_SYSTEM": "2000",
        "CONTEXT_BUDGET_SYSTEM_PCT": "10%",
        "CONTEXT_BUDGET_HISTORY": "8000",
        "CONTEXT_BUDGET_HISTORY_PCT": "40%",
        "CONTEXT_BUDGET_TOOLS": "4000",
        "CONTEXT_BUDGET_TOOLS_PCT": "20%",
        "CONTEXT_BUDGET_INPUT": "4000",
        "CONTEXT_BUDGET_INPUT_PCT": "20%",
        "CONTEXT_BUDGET_OUTPUT": "2000",
        "CONTEXT_BUDGET_OUTPUT_PCT": "10%",
        "COMPACTION_METHOD": "Summarize older messages, keep recent ones intact",
        "COMPACTION_THRESHOLD": "> 80% context window usage",
        "COMPACTION_RETENTION": "System prompt, last 5 user messages, tool results",
        "TRUNCATION_PRIORITY": "Oldest messages first, keep system prompt",
        "TRUNCATION_MIN_MESSAGES": "10",
        "TRUNCATION_MARKER": "[... truncated ...]",
        "SUMMARIZATION_TRIGGER": "Conversation > 20 turns",
        "SUMMARIZATION_FORMAT": "Bullet points of key decisions and context",
        "SUMMARIZATION_STORAGE": "Appended to conversation metadata",
        "CACHE_SYSTEM_TYPE": "Anthropic prompt caching",
        "CACHE_SYSTEM_TTL": "5 min",
        "CACHE_SYSTEM_VERSIONS": "3",
        "CACHE_SYSTEM_INVALIDATION": "System prompt content change",
        "CACHE_TOOLS_TYPE": "Anthropic prompt caching",
        "CACHE_TOOLS_TTL": "5 min",
        "CACHE_TOOLS_VERSIONS": "3",
        "CACHE_TOOLS_INVALIDATION": "Tool definition change",
        "CACHE_FEWSHOT_TYPE": "Anthropic prompt caching",
        "CACHE_FEWSHOT_TTL": "5 min",
        "CACHE_FEWSHOT_VERSIONS": "2",
        "CACHE_FEWSHOT_INVALIDATION": "Example update",
        "CACHE_PREFIX_TYPE": "Anthropic prompt caching",
        "CACHE_PREFIX_TTL": "5 min",
        "CACHE_PREFIX_VERSIONS": "2",
        "CACHE_PREFIX_INVALIDATION": "Context window rotation",
        "CACHE_HIT_SYS_TARGET": "> 90%",
        "CACHE_HIT_SYS_ALERT": "< 70%",
        "CACHE_HIT_TOOL_TARGET": "> 90%",
        "CACHE_HIT_TOOL_ALERT": "< 70%",
        "CACHE_HIT_OVERALL_TARGET": "> 80%",
        "CACHE_HIT_OVERALL_ALERT": "< 60%",
        "PRIMARY_MODEL": "Claude Sonnet 4.5",
        "FAILOVER_1_CONDITION": "Rate limited",
        "FALLBACK_1_MODEL": "DeepSeek V4",
        "FAILOVER_2_CONDITION": "Unavailable",
        "FALLBACK_2_MODEL": "GPT-5",
        "FAILOVER_3_CONDITION": "All primary models down",
        "EMERGENCY_MODEL": "Claude Haiku 4.5",
        "FALLBACK_1_TRIGGER": "429 Too Many Requests",
        "FALLBACK_1_DEGRADATION": "Slightly lower code quality",
        "FALLBACK_2_TRIGGER": "503 Service Unavailable",
        "FALLBACK_2_DEGRADATION": "Different instruction following style",
        "EMERGENCY_TRIGGER": "All primary and fallback models unavailable",
        "EMERGENCY_DEGRADATION": "Reduced capability, limited context",
        "COST_SCENARIO_1": "Code generation",
        "COST_MODEL_1": "Claude Sonnet 4.5",
        "COST_TOKENS_1": "5000",
        "COST_DAILY_1": "50",
        "COST_MONTHLY_TOK_1": "7.5M",
        "COST_BUDGET_1": "$50",
        "COST_SCENARIO_2": "Code review",
        "COST_MODEL_2": "Claude Sonnet 4.5",
        "COST_TOKENS_2": "3000",
        "COST_DAILY_2": "20",
        "COST_MONTHLY_TOK_2": "1.8M",
        "COST_BUDGET_2": "$15",
        "COST_SCENARIO_3": "Planning & architecture",
        "COST_MODEL_3": "Claude Opus 4.5",
        "COST_TOKENS_3": "8000",
        "COST_DAILY_3": "5",
        "COST_MONTHLY_TOK_3": "1.2M",
        "COST_BUDGET_3": "$25",
        "COST_SCENARIO_4": "Simple tasks",
        "COST_MODEL_4": "Claude Haiku 4.5",
        "COST_TOKENS_4": "1000",
        "COST_DAILY_4": "100",
        "COST_MONTHLY_TOK_4": "3M",
        "COST_BUDGET_4": "$5",
        "COST_SCENARIO_5": "Fallback / overflow",
        "COST_MODEL_5": "DeepSeek V4",
        "COST_TOKENS_5": "4000",
        "COST_DAILY_5": "10",
        "COST_MONTHLY_TOK_5": "1.2M",
        "COST_BUDGET_5": "$5",
        "COST_TOTAL_TOKENS": "14.7M",
        "COST_TOTAL_BUDGET": "$100",
        "TRACK_GRANULARITY_MODEL": "Per API call",
        "TRACK_STORE_MODEL": "Time-series DB",
        "TRACK_RETENTION_MODEL": "90 days",
        "TRACK_GRANULARITY_AGENT": "Per agent session",
        "TRACK_STORE_AGENT": "Time-series DB",
        "TRACK_RETENTION_AGENT": "90 days",
        "TRACK_GRANULARITY_SCENE": "Per task",
        "TRACK_STORE_SCENE": "Time-series DB",
        "TRACK_RETENTION_SCENE": "90 days",
        "TRACK_GRANULARITY_USER": "Per developer",
        "TRACK_STORE_USER": "Time-series DB",
        "TRACK_RETENTION_USER": "90 days",
        "ALERT_1_NAME": "Cost spike",
        "ALERT_1_CONDITION": "Daily cost > 2x 7-day avg",
        "ALERT_1_LEVEL": "Warning",
        "ALERT_1_CHANNEL": "Slack #eng-alerts",
        "ALERT_1_RECIPIENT": "Engineering Lead",
        "ALERT_2_NAME": "Budget threshold",
        "ALERT_2_CONDITION": "Monthly spend > 80% budget",
        "ALERT_2_LEVEL": "Critical",
        "ALERT_2_CHANNEL": "Email + Slack",
        "ALERT_2_RECIPIENT": "Engineering Manager",
        "ALERT_3_NAME": "Latency degradation",
        "ALERT_3_CONDITION": "P95 latency > 2x baseline",
        "ALERT_3_LEVEL": "Warning",
        "ALERT_3_CHANNEL": "Slack #eng-alerts",
        "ALERT_3_RECIPIENT": "On-call engineer",
        "ALERT_4_NAME": "Error rate spike",
        "ALERT_4_CONDITION": "Error rate > 5% for 5 min",
        "ALERT_4_LEVEL": "Critical",
        "ALERT_4_CHANNEL": "PagerDuty + Slack",
        "ALERT_4_RECIPIENT": "On-call engineer",
        "EVAL_CYCLE": "Quarterly",
        "EVAL_BENCHMARK": "Custom task suite + SWE-bench",
        "EVAL_METRICS": "Accuracy, latency, cost per task",
        "EVAL_AB_TEST_PROCESS": "Split traffic 50/50, run for 1 week, compare metrics",
        "EVAL_DECISION_PROCESS": "Evaluate results, team review, document decision",
        "PROMPT_BUILDER": "dynamic-prompt-builder",
        "PROMPT_COMP_1_ID": "system",
        "PROMPT_COMP_1_SOURCE": "config/system-prompt.md",
        "PROMPT_COMP_1_CONDITION": "always",
        "PROMPT_COMP_1_PRIORITY": "1",
        "PROMPT_COMP_2_ID": "context",
        "PROMPT_COMP_2_SOURCE": "auto-generated",
        "PROMPT_COMP_2_CONDITION": "always",
        "PROMPT_COMP_2_PRIORITY": "2",
        "PROMPT_OPT_1_NAME": "DSPy optimizer",
        "PROMPT_OPT_1_METHOD": "BootstrapFewShot + MIPRO",
        "PROMPT_OPT_1_FREQ": "Weekly",
        "PROMPT_OPT_1_VALIDATION": "Hold-out test set",
        "PROMPT_OPT_2_NAME": "Manual review",
        "PROMPT_OPT_2_METHOD": "A/B comparison in production",
        "PROMPT_OPT_2_FREQ": "Monthly",
        "PROMPT_OPT_2_VALIDATION": "Metrics dashboard",
        "MODEL_ROUTER": "adaptive-router",
        "ROUTE_RULE_1_COND": "task_complexity < 3",
        "ROUTE_RULE_1_MODEL": "Claude Haiku 4.5",
        "ROUTE_RULE_1_PRIORITY": "1",
        "ROUTE_RULE_2_COND": "task_complexity >= 3 AND task_complexity < 7",
        "ROUTE_RULE_2_MODEL": "Claude Sonnet 4.5",
        "ROUTE_RULE_2_PRIORITY": "2",
        # Agent rules
        "RULE_1_NAME": "Never push to main",
        "RULE_1_DESC": "All changes go through feature branches with PRs",
        "RULE_1_SEVERITY": "Critical",
        "RULE_2_NAME": "Write tests first",
        "RULE_2_DESC": "Follow TDD: write failing test, implement, refactor",
        "RULE_2_SEVERITY": "High",
        "RULE_3_NAME": "Document decisions",
        "RULE_3_DESC": "Every architectural decision gets an ADR",
        "RULE_3_SEVERITY": "Medium",
        "WORKFLOW_1": "Feature development",
        "WORKFLOW_1_STEPS": "Create branch → TDD → Implement → Review → Merge",
        "WORKFLOW_2": "Bug fix",
        "WORKFLOW_2_STEPS": "Reproduce → Write regression test → Fix → Verify → Deploy",
        "WORKFLOW_3": "Code review",
        "WORKFLOW_3_STEPS": "Read diff → Run tests → Review logic → Approve/Request changes",
        "SKILL_1": "brainstorming",
        "SKILL_1_TRIGGER": "Before any creative or design work",
        "SKILL_1_OUTCOME": "Clear requirements and design decisions",
        "SKILL_2": "systematic-debugging",
        "SKILL_2_TRIGGER": "When encountering any bug or unexpected behavior",
        "SKILL_2_OUTCOME": "Root cause identified and fix proposed",
        "SKILL_3": "verification-before-completion",
        "SKILL_3_TRIGGER": "Before claiming work is complete",
        "SKILL_3_OUTCOME": "Verified results, no premature success claims",
        "SKILL_4": "writing-plans",
        "SKILL_4_TRIGGER": "Before multi-step implementation work",
        "SKILL_4_OUTCOME": "Structured implementation plan",
        "SKILL_5": "caveman",
        "SKILL_5_TRIGGER": "When token budget is tight",
        "SKILL_5_OUTCOME": "75% token savings in communication",
        "SKILL_6": "multi-agent-workflow",
        "SKILL_6_TRIGGER": "Complex multi-module tasks",
        "SKILL_6_OUTCOME": "Parallel agent dispatch and result integration",
        # Evaluation
        "EVAL_1_NAME": "Code correctness",
        "EVAL_1_METRIC": "Pass rate on test suite",
        "EVAL_1_TARGET": "> 95%",
        "EVAL_1_FREQ": "Per commit",
        "EVAL_2_NAME": "Code quality",
        "EVAL_2_METRIC": "Review acceptance rate",
        "EVAL_2_TARGET": "> 90% on first review",
        "EVAL_2_FREQ": "Per PR",
        "EVAL_3_NAME": "Task completion",
        "EVAL_3_METRIC": "Task success rate",
        "EVAL_3_TARGET": "> 85%",
        "EVAL_3_FREQ": "Weekly",
        "EVAL_4_NAME": "Cost efficiency",
        "EVAL_4_METRIC": "Cost per completed task",
        "EVAL_4_TARGET": "< $0.50",
        "EVAL_4_FREQ": "Monthly",
        "TEST_SUITE_1": "Unit tests",
        "TEST_SUITE_1_COUNT": "200+",
        "TEST_SUITE_1_COVERAGE": "> 80%",
        "TEST_SUITE_2": "Integration tests",
        "TEST_SUITE_2_COUNT": "50+",
        "TEST_SUITE_2_COVERAGE": "Critical paths",
        "TEST_SUITE_3": "E2E tests",
        "TEST_SUITE_3_COUNT": "20+",
        "TEST_SUITE_3_COVERAGE": "Core user journeys",
        "REVIEW_CHECKLIST_1": "All tests pass",
        "REVIEW_CHECKLIST_2": "No unfilled placeholders",
        "REVIEW_CHECKLIST_3": "Linter and formatter pass",
        "REVIEW_CHECKLIST_4": "Manual verification completed",
        "REVIEW_CHECKLIST_5": "Security review for auth/data changes",
        # Security & privacy
        "SEC_AUTH_METHOD": "JWT + OAuth2",
        "SEC_AUTH_DETAIL": "Access tokens (15 min) + refresh tokens (7 days)",
        "SEC_AUTHZ_MODEL": "RBAC with 3 roles: Admin, Editor, Viewer",
        "SEC_AUTHZ_DETAIL": "Permissions checked at API gateway and service layer",
        "SEC_DATA_AT_REST": "AES-256-GCM",
        "SEC_DATA_AT_REST_DETAIL": "All persistent storage encrypted, keys in KMS",
        "SEC_DATA_IN_TRANSIT": "TLS 1.3",
        "SEC_DATA_IN_TRANSIT_DETAIL": "All service-to-service communication over mTLS",
        "SEC_PII_FIELDS": "email, name, IP address",
        "SEC_PII_RETENTION": "Account lifetime + 30 days after deletion",
        "SEC_PII_MASKING": "Logs auto-redact PII via regex patterns",
        "SEC_VULN_SCAN": "Weekly SAST + DAST scan",
        "SEC_VULN_REMEDIATION": "Critical: 24h, High: 7d, Medium: 30d",
        "SEC_PEN_TEST": "Before major release, at least annually",
        "SEC_PEN_SCOPE": "API endpoints, auth flow, data access controls",
        "SEC_COMPLIANCE_1": "SOC 2 Type II",
        "SEC_COMPLIANCE_1_STATUS": "Planned for Q3",
        "SEC_COMPLIANCE_2": "GDPR",
        "SEC_COMPLIANCE_2_STATUS": "Compliant",
        "SEC_COMPLIANCE_3": "CCPA",
        "SEC_COMPLIANCE_3_STATUS": "Compliant",
        "SEC_INCIDENT_SEVERITY": "P1 (data breach) / P2 (service degradation) / P3 (minor)",
        "SEC_INCIDENT_RESPONSE": "Detect → Contain → Eradicate → Recover → Post-mortem",
        "SEC_INCIDENT_CONTACT": "security@example.com",
        "SEC_INCIDENT_SLACK": "#security-incidents",
        # Implementation plan
        "PHASE_1_NAME": "Foundation",
        "PHASE_1_DURATION": "2 weeks",
        "PHASE_1_GOAL": "Project scaffold, CI/CD, core data model",
        "PHASE_1_DELIVERABLES": "Repo setup, DB schema, auth module",
        "PHASE_2_NAME": "Core Features",
        "PHASE_2_DURATION": "4 weeks",
        "PHASE_2_GOAL": "MVP feature set working end-to-end",
        "PHASE_2_DELIVERABLES": "All API endpoints, basic UI, tests",
        "PHASE_3_NAME": "Polish & Launch",
        "PHASE_3_DURATION": "2 weeks",
        "PHASE_3_GOAL": "Production-ready quality",
        "PHASE_3_DELIVERABLES": "Performance optimization, security hardening, docs",
        "PHASE_4_NAME": "Post-Launch",
        "PHASE_4_DURATION": "Ongoing",
        "PHASE_4_GOAL": "Monitor, iterate, scale",
        "PHASE_4_DELIVERABLES": "Metrics dashboard, feedback loop, iteration plan",
        "MILESTONE_1": "MVP Release",
        "MILESTONE_1_DATE": "Week 8",
        "MILESTONE_2": "Public Beta",
        "MILESTONE_2_DATE": "Week 12",
        "MILESTONE_3": "GA Launch",
        "MILESTONE_3_DATE": "Week 16",
        "TEAM_SIZE": "3-5 developers",
        "TEAM_ROLES": "1 Tech Lead, 2-3 Full-stack, 1 Designer",
        "COLLABORATION_TOOL": "GitHub + Linear + Slack + Notion",
        "STANDUP_TIME": "Daily 9:30am, 15 min",
        "SPRINT_LENGTH": "2 weeks",
        "RETRO_FREQ": "End of each sprint",
    }
    for key, value in defaults.items():
        if key not in data:
            data[key] = value


def _collect_ai_native_fields(data: dict, base_dir: Path) -> None:
    """Collect AI-native specific fields when --ai-native mode is active.

    Args:
        data: Mutable dict of placeholder → value.
        base_dir: Project root directory for auto-detection.
    """
    print()
    print("  ── AI-Native Configuration ──")
    print()

    auto = detect_ai_native_config(base_dir)

    data["CLAUDE_MD_PATH"] = prompt("CLAUDE.md path", default=auto["claude_md_path"])
    data["MCP_JSON_PATH"] = prompt(".mcp.json path", default=auto["mcp_json_path"])
    data["SKILLS_DIR"] = prompt("Skills directory", default=auto["skills_dir"])
    data["MCP_SERVERS"] = prompt("MCP Servers", default=auto["mcp_servers"])
    data["AGENT_TYPES"] = prompt("Agent types", default=auto["agent_types"])
    data["CODE_INDEX_TOOL"] = prompt("Code index tool", default=auto["code_index_tool"])

    # AI-native architecture fields
    data["AGENT1_NAME"] = prompt("Agent 1 name", default="arch-wizard")
    data["AGENT1_ROLE"] = prompt("  Role", default="Architecture design and documentation")
    data["AGENT1_TOOLS"] = prompt("  Tools", default="filesystem, codegraph, context7")
    data["AGENT1_MODEL"] = prompt("  Model", default="Claude Opus 4.5")
    data["AGENT1_CONSTRAINTS"] = prompt("  Constraints", default="Only reads/writes docs/architecture/")
    data["AGENT2_NAME"] = prompt("Agent 2 name", default="code-reviewer")
    data["AGENT2_ROLE"] = prompt("  Role", default="Code review and quality assurance")
    data["AGENT2_TOOLS"] = prompt("  Tools", default="filesystem, codegraph, playwright")
    data["AGENT2_MODEL"] = prompt("  Model", default="Claude Sonnet 4.5")
    data["AGENT2_CONSTRAINTS"] = prompt("  Constraints", default="Never commits without approval")

    data["MCP_SERVER_1"] = prompt("MCP Server 1", default="filesystem")
    data["MCP_SERVER_2"] = prompt("MCP Server 2", default="codegraph")
    data["EXT_RESOURCE_1"] = prompt("  External resource 1", default="Project filesystem")
    data["EXT_RESOURCE_2"] = prompt("  External resource 2", default="Code knowledge graph")


# ── Template filling ──────────────────────────────────────────────────────

def fill_template(template_path: Path, data: dict, ai_native: bool) -> str:
    """Load a template file, replace placeholders, and handle AI-NATIVE blocks.

    Args:
        template_path: Path to the template markdown file.
        data: Dict of placeholder → value mappings.
        ai_native: If True, keep AI-NATIVE blocks; if False, strip them.

    Returns:
        The filled template content as a string.
    """
    try:
        with open(template_path, "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print(f"  [!] Template not found: {template_path}")
        return ""
    except OSError as e:
        print(f"  [!] Error reading {template_path}: {e}")
        return ""

    # Handle AI-NATIVE blocks
    if ai_native:
        # Keep content but remove the marker comments
        content = AI_NATIVE_START_RE.sub("", content)
        content = AI_NATIVE_END_RE.sub("", content)
    else:
        # Strip entire AI-NATIVE blocks
        while True:
            start_match = AI_NATIVE_START_RE.search(content)
            if not start_match:
                break
            end_match = AI_NATIVE_END_RE.search(content, start_match.end())
            if not end_match:
                break
            content = content[:start_match.start()] + content[end_match.end():]

    # Replace placeholders
    def replace_placeholder(match: re.Match) -> str:
        key = match.group(1)
        if key in data:
            return data[key]
        # Leave unknown placeholders as-is
        return match.group(0)

    content = PLACEHOLDER_RE.sub(replace_placeholder, content)

    return content


# ── Template generation ───────────────────────────────────────────────────

def generate_templates(
    output_dir: Path,
    data: dict,
    ai_native: bool,
    selected: list[str],
    templates_dir: Path,
) -> tuple[int, int]:
    """Generate filled template files into the output directory.

    Args:
        output_dir: Directory to write filled templates.
        data: Placeholder → value mappings.
        ai_native: Whether AI-native mode is active.
        selected: List of template IDs to generate.
        templates_dir: Directory containing source .md template files.

    Returns:
        Tuple of (generated_count, skipped_count).
    """
    generated = 0
    skipped = 0

    output_dir.mkdir(parents=True, exist_ok=True)

    for template_id, name, _required in TEMPLATES:
        if template_id not in selected:
            continue

        src = templates_dir / f"{template_id}.md"
        dst = output_dir / f"{template_id}.md"

        if not src.exists():
            print(f"  [!] Template source not found: {src}")
            skipped += 1
            continue

        filled = fill_template(src, data, ai_native)
        if not filled:
            skipped += 1
            continue

        try:
            with open(dst, "w", encoding="utf-8") as f:
                f.write(filled)
            print(f"  [+] Generated: {dst.name}  ({name})")
            generated += 1
        except OSError as e:
            print(f"  [!] Error writing {dst}: {e}")
            skipped += 1

    return generated, skipped


# ── Template selection ────────────────────────────────────────────────────

def select_templates() -> list[str]:
    """Interactive template selection menu.

    Returns:
        List of template IDs the user selected.
    """
    print()
    print("  ── Template Selection ──")
    print()
    print(f"  Available templates ({len(TEMPLATES)} total):")
    print()

    for idx, (tid, name, required) in enumerate(TEMPLATES, 1):
        tag = " [REQUIRED]" if required else ""
        print(f"    {idx:2d}. {tid}  — {name}{tag}")

    print()
    print("  Options:")
    print("    all          Generate all 10 templates")
    print("    1,3,5        Generate by number (comma or space separated)")
    print("    1-5          Generate a range")
    print("    required     Generate only required (5) templates")
    print()

    while True:
        try:
            choice = input("  Select templates [all]: ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            print()
            raise

        if not choice or choice == "all":
            return [tid for tid, _, _ in TEMPLATES]

        if choice == "required":
            return [tid for tid, _, req in TEMPLATES if req]

        # Parse numeric selections
        selected_indices: set[int] = set()
        parts = re.split(r"[,\s]+", choice)
        try:
            for part in parts:
                part = part.strip()
                if not part:
                    continue
                if "-" in part:
                    start_str, end_str = part.split("-", 1)
                    start = int(start_str.strip())
                    end = int(end_str.strip())
                    if start < 1 or end > len(TEMPLATES) or start > end:
                        print(f"  [!] Range {start}-{end} is out of bounds (1-{len(TEMPLATES)}).")
                        raise ValueError
                    for i in range(start, end + 1):
                        selected_indices.add(i)
                else:
                    num = int(part)
                    if num < 1 or num > len(TEMPLATES):
                        print(f"  [!] Number {num} out of range (1-{len(TEMPLATES)}).")
                        raise ValueError
                    selected_indices.add(num)
        except ValueError:
            continue

        if not selected_indices:
            print("  [!] No valid selections. Try again.")
            continue

        result = [TEMPLATES[i - 1][0] for i in sorted(selected_indices)]
        print()
        print("  Selected:")
        for tid in result:
            name = next(n for t, n, _ in TEMPLATES if t == tid)
            req = next(r for t, _, r in TEMPLATES if t == tid)
            tag = " (required)" if req else ""
            print(f"    - {tid} ({name}){tag}")

        if prompt_yn("  Confirm selection?", default=True):
            return result
        print()


# ── Summary ────────────────────────────────────────────────────────────────

def print_summary(mode: str, output_dir: Path, generated: int, skipped: int) -> None:
    """Print a summary of the generation run.

    Args:
        mode: 'ai-native' or 'standard'.
        output_dir: The output directory path.
        generated: Number of files successfully generated.
        skipped: Number of files skipped or failed.
    """
    print()
    print("  ═══════════════════════════════════════════")
    print(f"  Mode:            {mode}")
    print(f"  Output:          {output_dir}")
    print(f"  Generated:       {generated} file(s)")
    print(f"  Skipped/Failed:  {skipped}")
    print("  ═══════════════════════════════════════════")
    print()
    print("  Next steps:")
    print(f"  1. Review filled templates in {output_dir}/")
    print("  2. Replace any remaining {{ PLACEHOLDER }} values manually")
    print(f"  3. Run: python scripts/validate.py --path {output_dir}")
    print("  4. Commit or share with your team")
    print()


# ── Config file loading ───────────────────────────────────────────────────

def load_config(config_path: str) -> dict:
    """Load generation config from a JSON file for non-interactive mode.

    Expected format:
    {
        "project": { "PROJECT_NAME": "...", "VERSION": "...", ... },
        "templates": ["01-charter", "02-prd", ...] or "all" or "required",
        "output": "docs/architecture/"
    }

    Args:
        config_path: Path to the JSON config file.

    Returns:
        A dict with keys: data, selected, output_dir.
    """
    try:
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)
    except FileNotFoundError:
        print(f"Error: Config file not found: {config_path}")
        sys.exit(1)
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {config_path}: {e}")
        sys.exit(1)

    raw_data = config.get("project", {})
    if not raw_data:
        print("Error: Config file must contain a 'project' key with metadata.")
        sys.exit(1)

    # Fill defaults for any missing placeholders
    _fill_default_placeholders(raw_data)

    # Determine template selection
    templates_raw = config.get("templates", "all")
    if templates_raw == "all":
        selected = [tid for tid, _, _ in TEMPLATES]
    elif templates_raw == "required":
        selected = [tid for tid, _, req in TEMPLATES if req]
    elif isinstance(templates_raw, list):
        valid_ids = {tid for tid, _, _ in TEMPLATES}
        selected = [t for t in templates_raw if t in valid_ids]
        if not selected:
            print("Error: No valid template IDs found in config.")
            sys.exit(1)
    else:
        print("Error: 'templates' must be 'all', 'required', or a list of template IDs.")
        sys.exit(1)

    output_dir = Path(config.get("output", "docs/architecture/"))

    return {
        "data": raw_data,
        "selected": selected,
        "output_dir": output_dir,
    }


# ── CLI argument parsing (stdlib only) ────────────────────────────────────

def parse_args(argv: list[str]) -> dict:
    """Parse command-line arguments.

    Args:
        argv: Raw argv list (sys.argv[1:] typically).

    Returns:
        Dict with keys: ai_native, output, config, help_requested.
    """
    args = {
        "ai_native": False,
        "output": None,
        "config": None,
        "help_requested": False,
    }
    i = 0
    while i < len(argv):
        arg = argv[i]
        if arg in ("-h", "--help"):
            args["help_requested"] = True
            return args
        elif arg == "--ai-native":
            args["ai_native"] = True
        elif arg == "--output":
            i += 1
            if i >= len(argv):
                print("Error: --output requires a path argument.")
                sys.exit(1)
            args["output"] = argv[i]
        elif arg == "--config":
            i += 1
            if i >= len(argv):
                print("Error: --config requires a file argument.")
                sys.exit(1)
            args["config"] = argv[i]
        else:
            print(f"Error: Unknown argument: {arg}")
            print_help()
            sys.exit(1)
        i += 1
    return args


def print_help() -> None:
    """Print usage help."""
    print()
    print("Usage: python init.py [OPTIONS]")
    print()
    print("Options:")
    print("  --ai-native        Enable AI-native mode (auto-detect agent config)")
    print("  --output PATH      Custom output directory (default: docs/architecture/)")
    print("  --config FILE.json Non-interactive mode, load from JSON config")
    print("  -h, --help         Show this help and exit")
    print()
    print("Examples:")
    print("  python init.py")
    print("  python init.py --ai-native")
    print("  python init.py --ai-native --output docs/arch/")
    print("  python init.py --config my-project.json")
    print()


# ── Main ───────────────────────────────────────────────────────────────────

def main() -> None:
    """Entry point for the Architecture Template Wizard."""
    args = parse_args(sys.argv[1:])

    if args["help_requested"]:
        print_help()
        return

    # Determine script directory and templates path
    script_dir = Path(__file__).resolve().parent
    templates_dir = (script_dir / ".." / "templates").resolve()

    if not templates_dir.is_dir():
        print(f"Error: Templates directory not found at {templates_dir}")
        print("Expected: ../templates/ relative to the scripts/ directory.")
        sys.exit(1)

    # --config mode: non-interactive
    if args["config"]:
        config = load_config(args["config"])
        data = config["data"]
        selected = config["selected"]
        output_dir = config["output_dir"]
        ai_native = args["ai_native"]
        base_dir = Path.cwd()

        # Apply auto-detection if AI-native
        if ai_native:
            auto = detect_ai_native_config(base_dir)
            for key in ("CLAUDE_MD_PATH", "MCP_JSON_PATH", "SKILLS_DIR",
                        "MCP_SERVERS", "AGENT_TYPES", "CODE_INDEX_TOOL"):
                if key not in data:
                    mapped_key = {
                        "CLAUDE_MD_PATH": "claude_md_path",
                        "MCP_JSON_PATH": "mcp_json_path",
                        "SKILLS_DIR": "skills_dir",
                        "MCP_SERVERS": "mcp_servers",
                        "AGENT_TYPES": "agent_types",
                        "CODE_INDEX_TOOL": "code_index_tool",
                    }.get(key, key)
                    data[key] = auto.get(mapped_key, "")

        print()
        print(f"  Mode: {'AI-Native' if ai_native else 'Standard'} (non-interactive)")
        print(f"  Config: {args['config']}")
        print(f"  Templates: {len(selected)} selected")
        print()

        # Resolve output relative to cwd if not absolute
        if not output_dir.is_absolute():
            output_dir = Path.cwd() / output_dir

        generated, skipped = generate_templates(output_dir, data, ai_native, selected, templates_dir)
        print_summary("AI-Native" if ai_native else "Standard", output_dir, generated, skipped)
        return

    # Interactive mode
    print(BANNER)

    # Override output if specified
    output_dir = Path(args["output"]) if args["output"] else Path("docs/architecture/")
    if not output_dir.is_absolute():
        output_dir = Path.cwd() / output_dir
    ai_native = args["ai_native"]
    base_dir = Path.cwd()

    mode_str = "AI-NATIVE MODE" if ai_native else "STANDARD MODE"
    print(f"  Mode: {mode_str}")
    print(f"  Output: {output_dir}")
    print(f"  Templates source: {templates_dir}")
    print()

    if ai_native:
        print("  ── Auto-Detection ──")
        print()
        auto = detect_ai_native_config(base_dir)
        print(f"    .mcp.json:     {auto['mcp_json_path']}")
        print(f"    CLAUDE.md:     {auto['claude_md_path']}")
        print(f"    Skills dir:    {auto['skills_dir']}")
        print(f"    MCP Servers:   {auto['mcp_servers']}")
        print(f"    Code index:    {auto['code_index_tool']}")
        print()

    try:
        data = collect_metadata(ai_native, base_dir)
        selected = select_templates()
    except KeyboardInterrupt:
        print()
        print()
        print("  Cancelled. No files were generated.")
        sys.exit(0)

    print()
    print(f"  Generating templates to {output_dir} ...")
    print()

    try:
        generated, skipped = generate_templates(output_dir, data, ai_native, selected, templates_dir)
    except KeyboardInterrupt:
        print()
        print()
        print("  Interrupted. Partial output may exist in {output_dir}.")
        sys.exit(1)

    print_summary("AI-Native" if ai_native else "Standard", output_dir, generated, skipped)


if __name__ == "__main__":
    main()
