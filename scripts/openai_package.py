#!/usr/bin/env python3
"""Check an assembled OpenAI plugin package against OpenAI's rules, then zip it.

Usage: openai_package.py PACKAGE_DIR ZIP_PATH --mtime EPOCH_SECONDS

scripts/build-openai.sh assembles PACKAGE_DIR and calls this. The rules come from
OpenAI's plugin docs; docs/openai.md lists them with their sources. Every failure is
printed, and no ZIP is written unless all of them pass. Standard library only.
"""

import argparse
import json
import re
import sys
import time
import unicodedata
import zipfile
from pathlib import Path
from urllib.parse import urlsplit

PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
MCP_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"
# The plugin's identity: an update must keep the name of the published plugin.
PLUGIN_NAME = "empwr"
# OpenAI never lets a published plugin change its MCP origin, and changing the URL
# needs a support request, so the build refuses any other.
MCP_URL = "https://app.empwr.ai/api/mcp"
OAUTH_HOST = "app.empwr.ai"

ROOT_ENTRIES = {"plugin.json", "mcp.json", "assets", "skills"}
ROOT_KEYS = {
    "$schema", "name", "version", "description", "author", "homepage",
    "repository", "license", "keywords", "extensions",
}
OPENAI_KEYS = {"interface", "review", "publication", "onboardingSkill", "id"}
CATEGORIES = {
    "Productivity", "Creativity", "Developer Tools", "Business & Operations",
    "Data & Analytics", "Communication", "Education & Research", "Security",
    "Finance", "Healthcare", "Travel", "Entertainment", "Other",
}
# Keys that would put a credential in the ZIP, compared without case, "_" or "-".
SECRET_KEYS = {
    "clientsecret", "secret", "apikey", "password", "accesstoken", "refreshtoken",
    "bearertoken", "token", "privatekey", "headers", "env", "testcredentials",
    "reviewerinstructions",
}
# The manifest may name the host it's for, but never Claude's. Skills name no host.
HOSTS_IN_MANIFEST = re.compile(r"\b(claude|anthropic|cowork)\b", re.IGNORECASE)
HOSTS_IN_SKILLS = re.compile(
    r"\b(claude|anthropic|cowork|chatgpt|openai|codex|copilot)\b", re.IGNORECASE
)
KEBAB = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SEMVER = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(-[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?(\+[0-9A-Za-z-]+(\.[0-9A-Za-z-]+)*)?$"
)
NAME_SUFFIX = re.compile(r"\b(mcp|mcp server|plugin)\s*$", re.IGNORECASE)
PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"

errors = []


def fail(message):
    errors.append(message)


def load_json(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as error:
        fail(f"{path.name}: can't read it as JSON: {error}")
        return None


def strings(value, path=""):
    """Yield (path, string) for every string value in a JSON document."""
    if isinstance(value, str):
        yield path, value
    elif isinstance(value, dict):
        for key, item in value.items():
            yield from strings(item, f"{path}.{key}" if path else key)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from strings(item, f"{path}[{index}]")


def keys(value, path=""):
    """Yield (path, key) for every object key in a JSON document."""
    if isinstance(value, dict):
        for key, item in value.items():
            here = f"{path}.{key}" if path else key
            yield here, key
            yield from keys(item, here)
    elif isinstance(value, list):
        for index, item in enumerate(value):
            yield from keys(item, f"{path}[{index}]")


def has_control_characters(text, allow_newlines):
    allowed = {"\n"} if allow_newlines else set()
    return any(
        unicodedata.category(c) == "Cc" and c not in allowed for c in text
    )


def check_text(label, value, limit, multiline=False, required=True):
    if value is None:
        if required:
            fail(f"{label} is required")
        return
    if not isinstance(value, str) or not value.strip():
        fail(f"{label} must be a non-empty string")
        return
    if len(value) > limit:
        fail(f"{label} is {len(value)} characters; the limit is {limit}")
    if not multiline and ("\n" in value or "\r" in value):
        fail(f"{label} must fit on one line")
    if has_control_characters(value, multiline):
        fail(f"{label} has a control character OpenAI doesn't accept")


def check_url(label, value, host=None):
    if not isinstance(value, str):
        fail(f"{label} must be a URL string")
        return
    parts = urlsplit(value)
    if parts.scheme != "https" or not parts.hostname:
        fail(f"{label} must be an absolute HTTPS URL: {value}")
    if parts.username or parts.password or parts.fragment:
        fail(f"{label} must have no credentials or fragment: {value}")
    if len(value) > 1024:
        fail(f"{label} is longer than 1,024 characters")
    if host and parts.hostname != host:
        fail(f"{label} must be on {host}: {value}")


def luminance(hex_color):
    def channel(c):
        c = c / 255
        return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = (int(hex_color[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * channel(r) + 0.7152 * channel(g) + 0.0722 * channel(b)


def contrast(a, b):
    high, low = sorted((luminance(a), luminance(b)), reverse=True)
    return (high + 0.05) / (low + 0.05)


def check_color(label, value, background):
    if value is None:
        return
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9A-Fa-f]{6}", value):
        fail(f"{label} must be a six-digit hex color such as #1ABCFE")
        return
    ratio = contrast(value, background)
    if ratio < 2:
        fail(f"{label} {value} has {ratio:.2f}:1 contrast against {background}; OpenAI needs 2:1")


def check_icon(package, label, value):
    if not isinstance(value, str) or not value.startswith("./"):
        fail(f"{label} must be a path that starts with ./")
        return
    if ".." in Path(value).parts:
        fail(f"{label} must stay inside the plugin: {value}")
        return
    path = package / value[2:]
    if not path.is_file():
        fail(f"{label} points at a file that isn't in the package: {value}")
        return
    if path.suffix.lower() != ".png":
        fail(f"{label} isn't a PNG; this checker only reads PNG sizes: {value}")
        return
    data = path.read_bytes()
    if len(data) > 5 * 1024 * 1024:
        fail(f"{label} is larger than 5 MiB")
    if data[:8] != PNG_SIGNATURE or data[12:16] != b"IHDR":
        fail(f"{label} isn't a valid PNG: {value}")
        return
    width = int.from_bytes(data[16:20], "big")
    height = int.from_bytes(data[20:24], "big")
    if width != height:
        fail(f"{label} must be square; it's {width}x{height}")
    if not 48 <= width <= 4096:
        fail(f"{label} must be 48 to 4,096 pixels; it's {width}")


def check_manifest(package):
    manifest = load_json(package / "plugin.json")
    if not isinstance(manifest, dict):
        if manifest is not None:
            fail("plugin.json must hold a JSON object")
        return None

    if manifest.get("$schema") != PLUGIN_SCHEMA:
        fail(f"plugin.json $schema must be {PLUGIN_SCHEMA}")
    for key in sorted(set(manifest) - ROOT_KEYS):
        fail(f"plugin.json has {key}, which the Agent Plugins schema doesn't allow")
    if manifest.get("name") != PLUGIN_NAME:
        fail(f"plugin.json name must stay {PLUGIN_NAME!r}, the published plugin's identity")
    version = manifest.get("version")
    if not isinstance(version, str) or not SEMVER.match(version) or len(version) > 64:
        fail(f"plugin.json version must be a semantic version: {version!r}")
    # The package reference allows 4,000 characters, but the uploader stops at 1,024
    # (plugin_description_too_long).
    check_text("plugin.json description", manifest.get("description"), 1024, multiline=True)
    # Leaving out the repository keeps the listing from showing a repository named
    # after another AI host.
    if "repository" in manifest:
        fail("plugin.json must not have a repository")
    if "homepage" in manifest:
        check_url("plugin.json homepage", manifest["homepage"])
    # The Agent Plugins schema makes author optional, but the uploader requires
    # author.name (plugin_developer_missing).
    author = manifest.get("author")
    if not isinstance(author, dict):
        fail("plugin.json needs an author object with a name")
    elif set(author) - {"name", "email", "url"}:
        fail("plugin.json author may hold only name, email and url")
    else:
        check_text("author.name", author.get("name"), 120)
        if "email" in author:
            check_text("author.email", author["email"], 320)
        if "url" in author:
            check_url("author.url", author["url"])
    keywords = manifest.get("keywords", [])
    if not isinstance(keywords, list) or not all(isinstance(k, str) and k for k in keywords):
        fail("plugin.json keywords must be a list of strings")
    elif len(keywords) > 25:
        fail(f"plugin.json has {len(keywords)} keywords; the limit is 25")

    extensions = manifest.get("extensions", {})
    if not isinstance(extensions, dict):
        fail("plugin.json extensions must be an object")
        return manifest
    openai = extensions.get("com.openai")
    if not isinstance(openai, dict):
        fail('plugin.json needs extensions["com.openai"] for the listing')
        return manifest
    for key in sorted(set(openai) - OPENAI_KEYS):
        # apps, hooks and component paths can't be submitted to the directory.
        fail(f'extensions["com.openai"].{key} isn\'t allowed in a directory submission')

    ui = openai.get("interface")
    if not isinstance(ui, dict):
        fail('extensions["com.openai"].interface is required')
        return manifest
    check_text("displayName", ui.get("displayName"), 30)
    if isinstance(ui.get("displayName"), str) and NAME_SUFFIX.search(ui["displayName"]):
        fail('displayName must not end in "MCP", "MCP Server" or "Plugin"')
    check_text("shortDescription", ui.get("shortDescription"), 30)
    check_text("longDescription", ui.get("longDescription"), 4000, multiline=True)
    check_text("developerName", ui.get("developerName"), 80)
    if ui.get("category") not in CATEGORIES:
        fail(f"category must be one of OpenAI's: {ui.get('category')!r}")
    capabilities = ui.get("capabilities", [])
    if not isinstance(capabilities, list) or len(capabilities) > 20:
        fail("capabilities must be a list of at most 20 labels")
    else:
        for index, capability in enumerate(capabilities):
            check_text(f"capabilities[{index}]", capability, 120)
    for field in ("websiteURL", "supportURL", "privacyPolicyURL", "termsOfServiceURL"):
        # All four are required for a plugin with an MCP server.
        check_url(field, ui.get(field))
    prompts = ui.get("defaultPrompt", [])
    if isinstance(prompts, str):
        prompts = [prompts]
    if not isinstance(prompts, list) or len(prompts) > 3:
        fail("defaultPrompt must hold at most three prompts")
    else:
        seen = set()
        for index, prompt in enumerate(prompts):
            check_text(f"defaultPrompt[{index}]", prompt, 128)
            if not isinstance(prompt, str):
                continue
            if re.search(r"(^|\s)@\w", prompt):
                fail(f"defaultPrompt[{index}] must not @mention a server")
            normalized = " ".join(unicodedata.normalize("NFKC", prompt).split()).casefold()
            if normalized in seen:
                fail(f"defaultPrompt[{index}] repeats another prompt")
            seen.add(normalized)
    check_color("brandColor", ui.get("brandColor"), "#FFFFFF")
    check_color("brandColorDark", ui.get("brandColorDark"), "#212121")
    for field in ("logo", "composerIcon"):
        check_icon(package, field, ui.get(field))
    for field in ("logoDark", "composerIconDark"):
        if field in ui:
            check_icon(package, field, ui[field])

    review = openai.get("review")
    if isinstance(review, dict) and isinstance(review.get("test_cases"), dict):
        cases = review["test_cases"]
        for kind, needed in (("positive", ("tools_triggered", "expected_behavior")), ("negative", ())):
            for index, case in enumerate(cases.get(kind) or []):
                for field in ("description", "prompt", *needed):
                    if not isinstance(case, dict) or not case.get(field):
                        fail(f"review.test_cases.{kind}[{index}] needs {field}")
        counts = (len(cases.get("positive") or []), len(cases.get("negative") or []))
        if counts != (5, 3):
            # The upload takes partial lists; only the submission needs five and three.
            print(f"note: {counts[0]} positive and {counts[1]} negative review cases; submitting needs 5 and 3")
    return manifest


def check_mcp(package):
    config = load_json(package / "mcp.json")
    if not isinstance(config, dict):
        if config is not None:
            fail("mcp.json must hold a JSON object")
        return None
    if config.get("$schema") != MCP_SCHEMA:
        fail(f"mcp.json $schema must be {MCP_SCHEMA}")
    servers = config.get("mcpServers")
    if not isinstance(servers, dict) or len(servers) != 1:
        fail("mcp.json must declare exactly one server; a plugin connects only one")
        return config
    (name, server), = servers.items()
    if not isinstance(server, dict):
        fail(f"mcp.json server {name} must be an object")
        return config
    if server.get("type") != "streamable-http":
        fail(f"mcp.json server {name} must use type streamable-http")
    if server.get("url") != MCP_URL:
        fail(f"mcp.json server {name} must use {MCP_URL}; OpenAI can't move a published plugin's server")
    extensions = server.get("extensions", {})
    openai = extensions.get("com.openai", {}) if isinstance(extensions, dict) else None
    auth = openai.get("auth") if isinstance(openai, dict) else None
    if not isinstance(auth, dict):
        fail(f'mcp.json server {name} needs extensions["com.openai"].auth (mcp_auth_incomplete)')
        return config
    if auth.get("type") != "oauth":
        fail("auth.type must be oauth: the server requires sign-in")
    for field in ("authorizationUrl", "tokenUrl", "registrationUrl"):
        check_url(f"auth.{field}", auth.get(field), host=OAUTH_HOST)
    if auth.get("client") != {"mode": "dcr"}:
        fail('auth.client must be {"mode": "dcr"}: the server registers clients dynamically')
    return config


def check_skills(package, plugin_name):
    skills = package / "skills"
    if not skills.is_dir():
        fail("skills/ is missing")
        return
    names = set()
    folders = sorted(p for p in skills.iterdir())
    if not folders:
        fail("skills/ has no skills")
    for folder in folders:
        if folder.name.startswith("."):
            fail(f"skills/{folder.name}: a skill folder can't start with a dot")
            continue
        if not folder.is_dir():
            fail(f"skills/{folder.name} must be a folder")
            continue
        skill_md = folder / "SKILL.md"
        if not skill_md.is_file():
            fail(f"skills/{folder.name} has no SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        match = re.match(r"---\n(.*?)\n---\n(.*)", text, re.DOTALL)
        if not match:
            fail(f"skills/{folder.name}/SKILL.md must start with front matter between --- lines")
            continue
        front, body = match.groups()
        fields = {}
        for line in front.splitlines():
            parsed = re.fullmatch(r"([A-Za-z_][\w-]*):\s*(.*)", line)
            if not parsed or parsed.group(2)[:1] in ("|", ">"):
                fail(f"skills/{folder.name}/SKILL.md front matter has a line this checker can't read: {line!r}")
                continue
            key, value = parsed.groups()
            if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
                value = value[1:-1]
            fields[key] = value
        name = fields.get("name", "")
        if name != folder.name or not KEBAB.match(name) or len(name) > 64:
            fail(f"skills/{folder.name}: name must be kebab-case, at most 64 characters and match its folder")
        if len(f"{plugin_name}:{name}") > 64:
            fail(f"skills/{folder.name}: {plugin_name}:{name} is longer than 64 characters")
        if name in names:
            fail(f"skills/{folder.name}: another skill has the name {name}")
        names.add(name)
        check_text(f"skills/{folder.name} description", fields.get("description"), 1024)
        if not body.strip():
            fail(f"skills/{folder.name}/SKILL.md has no instructions")
        for path in sorted(folder.rglob("*")):
            if not path.is_file():
                continue
            try:
                content = path.read_text(encoding="utf-8")
            except UnicodeDecodeError:
                continue
            for number, line in enumerate(content.splitlines(), 1):
                if HOSTS_IN_SKILLS.search(line):
                    fail(f"{path.relative_to(package)}:{number} names an AI host: {line.strip()}")


def check_package(package):
    for entry in sorted(p.name for p in package.iterdir()):
        if entry not in ROOT_ENTRIES:
            fail(f"{entry} doesn't belong in the package (only {', '.join(sorted(ROOT_ENTRIES))})")
    manifest = check_manifest(package)
    config = check_mcp(package)
    for label, document in (("plugin.json", manifest), ("mcp.json", config)):
        if document is None:
            continue
        for where, value in strings(document):
            if HOSTS_IN_MANIFEST.search(value):
                fail(f"{label} {where} names Claude or Anthropic")
        for where, key in keys(document):
            if re.sub(r"[_-]", "", key).lower() in SECRET_KEYS:
                fail(f"{label} {where}: credentials and headers never go in the ZIP")
    check_skills(package, (manifest or {}).get("name", PLUGIN_NAME))


def write_zip(package, destination, mtime):
    # Fixed timestamps, order and permissions, so a tag builds the same bytes with the same
    # Python and zlib. Compressed bytes can differ between versions, so compare a local
    # build with the release asset by its files, not its checksum.
    stamp = time.gmtime(max(mtime, 315532800))[:6]
    files = sorted(p for p in package.rglob("*") if p.is_file())
    with zipfile.ZipFile(destination, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            info = zipfile.ZipInfo(path.relative_to(package).as_posix(), date_time=stamp)
            info.external_attr = 0o644 << 16
            info.compress_type = zipfile.ZIP_DEFLATED
            archive.writestr(info, path.read_bytes())


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("package", type=Path)
    parser.add_argument("zip", type=Path)
    parser.add_argument("--mtime", type=int, required=True)
    args = parser.parse_args()

    check_package(args.package)
    if errors:
        for message in errors:
            print(f"error: {message}", file=sys.stderr)
        print(f"{len(errors)} problem(s); no ZIP written.", file=sys.stderr)
        return 1
    write_zip(args.package, args.zip, args.mtime)
    return 0


if __name__ == "__main__":
    sys.exit(main())
