# /// script
# requires-python = ">=3.10"
# dependencies = []
# ///
"""Exhaustive type-routed URL reconnaissance script for Personality / she.

Uses Python standard library only. Emits structured UTF-8 JSON to stdout.
"""

from __future__ import annotations

import argparse
import base64
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from html.parser import HTMLParser
from typing import Any


def _configure_stdio() -> None:
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")


class PageForensicParser(HTMLParser):
    """Lightweight HTML parser extracting structure, metadata, and link topology."""

    def __init__(self, base_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.base_url = base_url
        self.base_host = urllib.parse.urlparse(base_url).netloc.lower()
        self.html_lang: str | None = None
        self.title: str = ""
        self._in_title = False
        self._heading_tag: str | None = None
        self._heading_buf: list[str] = []
        self.headings: list[dict[str, str]] = []
        self.meta: dict[str, str] = {}
        self._in_ld_json = False
        self._ld_buf: list[str] = []
        self.json_ld: list[Any] = []
        self.scripts: list[str] = []
        self.stylesheets: list[str] = []
        self.internal_links: list[str] = []
        self.external_links: list[str] = []
        self.internal_link_count = 0
        self.external_link_count = 0
        self._seen_internal: set[str] = set()
        self._seen_external: set[str] = set()
        self._text_chunks: list[str] = []
        self._skip_depth = 0

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}

        if t == "html" and attr_map.get("lang"):
            self.html_lang = attr_map["lang"].strip()
        elif t == "title":
            self._in_title = True
        elif t in ("h1", "h2", "h3"):
            self._heading_tag = t
            self._heading_buf = []
        elif t == "meta":
            key = (
                attr_map.get("name")
                or attr_map.get("property")
                or attr_map.get("http-equiv")
                or ""
            ).strip().lower()
            content = attr_map.get("content", "").strip()
            if key and content and key not in self.meta:
                self.meta[key] = content[:400]
        elif t == "script":
            self._skip_depth += 1
            src = attr_map.get("src", "").strip()
            if src and len(self.scripts) < 40:
                self.scripts.append(urllib.parse.urljoin(self.base_url, src))
            if attr_map.get("type", "").strip().lower() == "application/ld+json":
                self._in_ld_json = True
                self._ld_buf = []
        elif t == "style":
            self._skip_depth += 1
        elif t == "link":
            rel = attr_map.get("rel", "").lower()
            href = attr_map.get("href", "").strip()
            if "stylesheet" in rel and href and len(self.stylesheets) < 30:
                self.stylesheets.append(urllib.parse.urljoin(self.base_url, href))
        elif t == "a":
            href = attr_map.get("href", "").strip()
            if href and not href.startswith(("#", "javascript:", "mailto:", "tel:")):
                resolved = urllib.parse.urljoin(self.base_url, href)
                parsed = urllib.parse.urlparse(resolved)
                host = parsed.netloc.lower()
                if host == self.base_host:
                    self.internal_link_count += 1
                    if resolved not in self._seen_internal and len(self.internal_links) < 25:
                        self._seen_internal.add(resolved)
                        self.internal_links.append(resolved)
                elif parsed.scheme in ("http", "https"):
                    self.external_link_count += 1
                    if resolved not in self._seen_external and len(self.external_links) < 25:
                        self._seen_external.add(resolved)
                        self.external_links.append(resolved)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "title":
            self._in_title = False
        elif t in ("h1", "h2", "h3") and self._heading_tag == t:
            text = " ".join("".join(self._heading_buf).split())
            if text and len(self.headings) < 35:
                self.headings.append({"level": t, "text": text[:200]})
            self._heading_tag = None
            self._heading_buf = []
        elif t == "script":
            if self._in_ld_json:
                raw_ld = "".join(self._ld_buf).strip()
                if raw_ld and len(self.json_ld) < 5:
                    try:
                        self.json_ld.append(json.loads(raw_ld))
                    except json.JSONDecodeError:
                        pass
                self._in_ld_json = False
                self._ld_buf = []
            if self._skip_depth > 0:
                self._skip_depth -= 1
        elif t == "style" and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._in_title:
            self.title += data
        if self._heading_tag:
            self._heading_buf.append(data)
        if self._in_ld_json:
            self._ld_buf.append(data)
        if self._skip_depth == 0 and len("".join(self._text_chunks)) < 4000:
            cleaned = " ".join(data.split())
            if cleaned:
                self._text_chunks.append(cleaned)

    def visible_text_excerpt(self, limit: int = 2000) -> str:
        joined = " ".join(self._text_chunks)
        return joined[:limit]


def classify_url(url: str) -> tuple[str, dict[str, str]]:
    parsed = urllib.parse.urlparse(url.strip())
    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError(f"Invalid HTTP/HTTPS URL: {url}")

    host = parsed.netloc.lower()
    parts = [p for p in parsed.path.strip("/").split("/") if p]

    if host in ("github.com", "www.github.com") and len(parts) >= 2:
        owner = parts[0]
        repo = re.sub(r"\.git$", "", parts[1])
        non_repo_roots = {
            "orgs", "topics", "explore", "marketplace", "settings",
            "notifications", "login", "signup", "features", "enterprise", "pricing",
        }
        if owner.lower() not in non_repo_roots:
            return "github_repo", {"owner": owner, "repo": repo}

    if "gitlab.com" in host and len(parts) >= 2:
        return "gitlab_repo", {"path": "/".join(parts[:2])}

    return "web_page", {}


def http_get_raw(
    url: str,
    timeout: int,
    headers: dict[str, str] | None = None,
) -> tuple[int, str, dict[str, str], bytes]:
    req_headers = {
        "User-Agent": "Personality-She/2.0 (+https://github.com/O-O1112/personality)",
        "Accept": "*/*",
    }
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        status = getattr(resp, "status", 200)
        final_url = resp.geturl()
        resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        body = resp.read(2_000_000)
        return status, final_url, resp_headers, body


def github_api_get(path: str, timeout: int) -> tuple[Any | None, dict[str, Any]]:
    url = f"https://api.github.com{path}"
    headers = {"Accept": "application/vnd.github+json"}
    token = os.environ.get("GITHUB_TOKEN", "").strip()
    if token:
        headers["Authorization"] = f"Bearer {token}"

    try:
        status, _, resp_headers, raw = http_get_raw(url, timeout, headers)
        data = json.loads(raw.decode("utf-8", errors="replace"))
        meta = {
            "status": status,
            "rate_remaining": resp_headers.get("x-ratelimit-remaining"),
        }
        return data, meta
    except urllib.error.HTTPError as exc:
        err_body = exc.read(1000).decode("utf-8", errors="replace")
        return None, {
            "status": exc.code,
            "error": str(exc.reason),
            "rate_remaining": exc.headers.get("x-ratelimit-remaining") if exc.headers else None,
            "detail": err_body[:300],
        }
    except Exception as exc:
        return None, {"status": None, "error": str(exc)}


def _parse_iso(iso_str: str | None) -> datetime | None:
    if not iso_str:
        return None
    try:
        return datetime.fromisoformat(iso_str.replace("Z", "+00:00"))
    except ValueError:
        return None


def _days_since(iso_str: str | None) -> int | None:
    dt = _parse_iso(iso_str)
    if not dt:
        return None
    return max(0, (datetime.now(timezone.utc) - dt).days)


def recon_github_repo(
    owner: str,
    repo: str,
    max_commits: int,
    timeout: int,
    max_tree: int = 250,
    follow_homepage: bool = False,
) -> dict[str, Any]:
    warnings: list[str] = []
    repo_data, repo_meta = github_api_get(f"/repos/{owner}/{repo}", timeout)
    if not isinstance(repo_data, dict):
        return {
            "url_type": "github_repo",
            "owner": owner,
            "repo": repo,
            "error": repo_meta,
            "warnings": ["GitHub API lookup failed; inspect webpage or use GITHUB_TOKEN if rate-limited."],
        }

    default_branch = str(repo_data.get("default_branch") or "main")
    langs_data, _ = github_api_get(f"/repos/{owner}/{repo}/languages", timeout)
    tree_data, _ = github_api_get(f"/repos/{owner}/{repo}/contents", timeout)
    rec_tree_data, rec_tree_meta = github_api_get(
        f"/repos/{owner}/{repo}/git/trees/{urllib.parse.quote(default_branch, safe='')}?recursive=1",
        timeout,
    )
    commits_data, commits_meta = github_api_get(
        f"/repos/{owner}/{repo}/commits?per_page={max_commits}", timeout
    )
    releases_data, _ = github_api_get(f"/repos/{owner}/{repo}/releases?per_page=5", timeout)
    readme_data, _ = github_api_get(f"/repos/{owner}/{repo}/readme", timeout)

    if commits_meta.get("status") in (403, 429):
        warnings.append("GitHub API rate limit encountered on commits endpoint.")
    if rec_tree_meta.get("status") in (403, 429):
        warnings.append("GitHub API rate limit encountered on recursive git tree endpoint.")

    language_breakdown: dict[str, float] = {}
    if isinstance(langs_data, dict) and langs_data:
        total_bytes = sum(v for v in langs_data.values() if isinstance(v, int))
        if total_bytes > 0:
            language_breakdown = {
                k: round((v / total_bytes) * 100, 2)
                for k, v in langs_data.items()
                if isinstance(v, int)
            }

    root_entries: list[dict[str, Any]] = []
    manifest_signals: list[str] = []
    known_manifests = {
        "package.json", "pyproject.toml", "requirements.txt", "cargo.toml",
        "go.mod", "pom.xml", "build.gradle", "dockerfile", "docker-compose.yml",
        "skill.md", "readme.md", "license", ".github", "tests", "test", "spec",
        "privacy.md", ".env.example",
    }
    if isinstance(tree_data, list):
        for item in tree_data[:80]:
            if isinstance(item, dict):
                name = str(item.get("name", ""))
                root_entries.append({
                    "name": name,
                    "type": item.get("type"),
                    "size": item.get("size"),
                })
                if name.lower() in known_manifests:
                    manifest_signals.append(name)

    high_signal_names = {
        "privacy.md", "security.md", ".env.example", "tauri.conf.json",
        "package.json", "cargo.toml", "pyproject.toml", "requirements.txt",
        "dockerfile", "docker-compose.yml", "skill.md", "license", "robots.txt",
    }
    all_blob_paths: list[str] = []
    test_file_count = 0
    workflow_files: list[str] = []
    doc_files: list[str] = []
    high_signal_files: list[str] = []
    tree_truncated = False

    if isinstance(rec_tree_data, dict) and isinstance(rec_tree_data.get("tree"), list):
        tree_truncated = bool(rec_tree_data.get("truncated"))
        for entry in rec_tree_data["tree"]:
            if not isinstance(entry, dict) or entry.get("type") != "blob":
                continue
            path_str = str(entry.get("path", ""))
            if not path_str:
                continue
            all_blob_paths.append(path_str)
            lower_path = path_str.lower()
            base_name = lower_path.rsplit("/", 1)[-1]
            if (
                "/test" in lower_path
                or "/tests/" in lower_path
                or "__tests__" in lower_path
                or ".test." in base_name
                or ".spec." in base_name
                or base_name.startswith("test_")
            ):
                test_file_count += 1
            if lower_path.startswith(".github/workflows/"):
                workflow_files.append(path_str)
            if lower_path.endswith(".md"):
                doc_files.append(path_str)
            if (
                base_name in high_signal_names
                or base_name.startswith(("next.config.", "vite.config.", "wrangler."))
            ):
                high_signal_files.append(path_str)

    tree_stats = {
        "total_files": len(all_blob_paths),
        "truncated": tree_truncated,
        "test_file_count": test_file_count,
        "workflow_files": workflow_files[:20],
        "doc_files": doc_files[:40],
        "high_signal_files": high_signal_files[:40],
        "file_paths": all_blob_paths[:max_tree],
    }

    recent_commits: list[dict[str, str]] = []
    authors: set[str] = set()
    commit_dates: list[datetime] = []
    if isinstance(commits_data, list):
        for c in commits_data[:max_commits]:
            if not isinstance(c, dict):
                continue
            commit_obj = c.get("commit", {}) or {}
            author_obj = commit_obj.get("author", {}) or {}
            author_name = str(author_obj.get("name", "unknown"))
            authors.add(author_name)
            date_str = str(author_obj.get("date", ""))
            parsed_dt = _parse_iso(date_str)
            if parsed_dt:
                commit_dates.append(parsed_dt)
            msg = str(commit_obj.get("message", "")).splitlines()[0][:160]
            recent_commits.append({
                "sha": str(c.get("sha", ""))[:7],
                "date": date_str,
                "author": author_name,
                "message": msg,
            })

    sample_span_hours: float | None = None
    newest_dt = max(commit_dates) if commit_dates else None
    oldest_dt = min(commit_dates) if commit_dates else None
    if newest_dt and oldest_dt:
        sample_span_hours = round((newest_dt - oldest_dt).total_seconds() / 3600.0, 2)

    commit_forensics = {
        "sample_size": len(recent_commits),
        "unique_authors": len(authors),
        "newest_commit_at": newest_dt.isoformat() if newest_dt else None,
        "oldest_sampled_commit_at": oldest_dt.isoformat() if oldest_dt else None,
        "sample_span_hours": sample_span_hours,
        "single_author_burst": bool(
            len(recent_commits) >= 5
            and len(authors) == 1
            and sample_span_hours is not None
            and sample_span_hours <= 72.0
        ),
    }

    releases: list[dict[str, Any]] = []
    total_release_downloads = 0
    if isinstance(releases_data, list):
        for r in releases_data[:5]:
            if not isinstance(r, dict):
                continue
            assets_summary: list[dict[str, Any]] = []
            for a in (r.get("assets") or [])[:15]:
                if not isinstance(a, dict):
                    continue
                dl_count = int(a.get("download_count") or 0)
                total_release_downloads += dl_count
                assets_summary.append({
                    "name": a.get("name"),
                    "download_count": dl_count,
                    "size_bytes": a.get("size"),
                })
            releases.append({
                "tag": r.get("tag_name"),
                "published_at": r.get("published_at"),
                "prerelease": r.get("prerelease"),
                "assets": assets_summary,
            })

    readme_excerpt = ""
    if isinstance(readme_data, dict) and readme_data.get("encoding") == "base64":
        try:
            decoded = base64.b64decode(readme_data.get("content", "")).decode("utf-8", errors="replace")
            readme_excerpt = decoded[:4000]
        except Exception:
            warnings.append("Failed to decode README base64 payload.")

    homepage_raw = str(repo_data.get("homepage") or "").strip()
    homepage_recon: dict[str, Any] | None = None
    if follow_homepage and homepage_raw:
        hp_parsed = urllib.parse.urlparse(homepage_raw)
        if hp_parsed.scheme in ("http", "https") and hp_parsed.netloc:
            homepage_recon = recon_web_page(homepage_raw, timeout, url_type="homepage_web_page")
        else:
            warnings.append(f"Skipped non-HTTP homepage URL: {homepage_raw}")

    result: dict[str, Any] = {
        "url_type": "github_repo",
        "full_name": repo_data.get("full_name"),
        "description": repo_data.get("description"),
        "homepage": repo_data.get("homepage"),
        "default_branch": default_branch,
        "license": (repo_data.get("license") or {}).get("spdx_id"),
        "topics": repo_data.get("topics", []),
        "metrics": {
            "stars": repo_data.get("stargazers_count"),
            "forks": repo_data.get("forks_count"),
            "open_issues": repo_data.get("open_issues_count"),
            "size_kb": repo_data.get("size"),
            "created_at": repo_data.get("created_at"),
            "updated_at": repo_data.get("updated_at"),
            "pushed_at": repo_data.get("pushed_at"),
            "repo_age_days": _days_since(repo_data.get("created_at")),
            "days_since_last_push": _days_since(repo_data.get("pushed_at")),
            "unique_authors_in_recent_commits": len(authors),
            "total_release_downloads": total_release_downloads,
        },
        "languages_pct": language_breakdown,
        "manifest_signals": manifest_signals,
        "root_tree": root_entries,
        "tree_stats": tree_stats,
        "commit_forensics": commit_forensics,
        "recent_commits": recent_commits,
        "recent_releases": releases,
        "readme_excerpt": readme_excerpt,
        "api_rate_remaining": repo_meta.get("rate_remaining"),
        "warnings": warnings,
    }
    if homepage_recon is not None:
        result["homepage_recon"] = homepage_recon
    return result


def detect_fingerprints(html_text: str, headers: dict[str, str], scripts: list[str]) -> list[str]:
    lower_html = html_text.lower()
    joined_scripts = " ".join(scripts).lower()
    server = headers.get("server", "").lower()
    powered = headers.get("x-powered-by", "").lower()
    hits: list[str] = []

    checks = [
        ("Next.js", "__next_data__" in lower_html or "/_next/" in joined_scripts or "next.js" in powered),
        ("Nuxt", "__nuxt" in lower_html or "/_nuxt/" in joined_scripts),
        ("Vite", "/@vite/" in joined_scripts or "assets/index-" in joined_scripts),
        ("Astro", "astro-island" in lower_html or "generator" in lower_html and "astro" in lower_html),
        ("React", "data-reactroot" in lower_html or "react" in joined_scripts),
        ("Vue", "data-v-" in lower_html or "vue" in joined_scripts),
        ("Svelte", "svelte-" in lower_html or "/_app/immutable/" in joined_scripts),
        ("WordPress", "wp-content/" in lower_html or "wp-includes/" in lower_html),
        ("Webflow", "webflow" in lower_html or "website-files.com" in joined_scripts),
        ("Framer", "framerusercontent.com" in lower_html or "framer" in joined_scripts),
        ("Shopify", "cdn.shopify.com" in lower_html or "x-shopify-stage" in headers),
        ("Vercel", "vercel" in server or "x-vercel-id" in headers),
        ("Netlify", "netlify" in server or "x-nf-request-id" in headers),
        ("Cloudflare", "cloudflare" in server or "cf-ray" in headers),
    ]
    for label, matched in checks:
        if matched:
            hits.append(label)
    return hits


def probe_aux_file(base_url: str, path: str, timeout: int) -> dict[str, Any]:
    parsed = urllib.parse.urlparse(base_url)
    target = f"{parsed.scheme}://{parsed.netloc}{path}"
    try:
        status, _, _, raw = http_get_raw(target, timeout)
        return {"exists": status == 200, "status": status, "bytes": len(raw)}
    except urllib.error.HTTPError as exc:
        return {"exists": False, "status": exc.code}
    except Exception as exc:
        return {"exists": False, "error": str(exc)}


def recon_web_page(url: str, timeout: int, url_type: str = "web_page") -> dict[str, Any]:
    try:
        status, final_url, resp_headers, raw = http_get_raw(
            url,
            timeout,
            headers={"Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8"},
        )
    except urllib.error.HTTPError as exc:
        return {
            "url_type": url_type,
            "requested_url": url,
            "http_status": exc.code,
            "error": str(exc.reason),
            "requires_browser_visual_audit": True,
        }
    except Exception as exc:
        return {
            "url_type": url_type,
            "requested_url": url,
            "error": str(exc),
            "requires_browser_visual_audit": True,
        }

    content_type = resp_headers.get("content-type", "")
    charset = "utf-8"
    m = re.search(r"charset=([\w-]+)", content_type, flags=re.IGNORECASE)
    if m:
        charset = m.group(1)

    html_text = raw.decode(charset, errors="replace")
    parser = PageForensicParser(final_url)
    parser.feed(html_text)
    parser.close()

    selected_headers = {
        k: resp_headers[k]
        for k in (
            "server", "x-powered-by", "content-type", "cache-control",
            "strict-transport-security", "content-security-policy",
            "x-frame-options", "cf-ray", "x-vercel-id",
        )
        if k in resp_headers
    }

    return {
        "url_type": url_type,
        "requested_url": url,
        "final_url": final_url,
        "redirected": final_url.rstrip("/") != url.rstrip("/"),
        "http_status": status,
        "html_bytes": len(raw),
        "html_lang": parser.html_lang,
        "title": " ".join(parser.title.split()),
        "meta": parser.meta,
        "headings": parser.headings,
        "json_ld": parser.json_ld,
        "fingerprints": detect_fingerprints(html_text, resp_headers, parser.scripts),
        "selected_headers": selected_headers,
        "link_topology": {
            "internal_count": parser.internal_link_count,
            "external_count": parser.external_link_count,
            "sample_internal": parser.internal_links,
            "sample_external": parser.external_links,
        },
        "script_count": len(parser.scripts),
        "stylesheet_count": len(parser.stylesheets),
        "aux_probes": {
            "robots_txt": probe_aux_file(final_url, "/robots.txt", min(timeout, 6)),
            "sitemap_xml": probe_aux_file(final_url, "/sitemap.xml", min(timeout, 6)),
        },
        "visible_text_excerpt": parser.visible_text_excerpt(),
        "requires_browser_visual_audit": True,
    }


def main() -> int:
    _configure_stdio()
    parser = argparse.ArgumentParser(
        description="Exhaustive type-routed URL reconnaissance tool for Personality ('she')."
    )
    parser.add_argument("url", help="Target project URL (GitHub/GitLab repo or live web page).")
    parser.add_argument("--max-commits", type=int, default=15, help="Max recent commits to fetch for repos.")
    parser.add_argument("--max-tree", type=int, default=250, help="Max recursive file paths to include for repos.")
    parser.add_argument(
        "--follow-homepage",
        action="store_true",
        help="Also run web recon on the repository's homepage URL if present.",
    )
    parser.add_argument("--timeout", type=int, default=15, help="HTTP request timeout in seconds.")
    parser.add_argument("--compact", action="store_true", help="Emit single-line compact JSON.")
    args = parser.parse_args()

    try:
        url_type, info = classify_url(args.url)
    except ValueError as exc:
        err_payload = {
            "ok": False,
            "error": str(exc),
            "retrieved_at": datetime.now(timezone.utc).isoformat(),
        }
        print(json.dumps(err_payload, ensure_ascii=False, indent=None if args.compact else 2))
        return 2

    if url_type == "github_repo":
        result = recon_github_repo(
            info["owner"],
            info["repo"],
            args.max_commits,
            args.timeout,
            max_tree=args.max_tree,
            follow_homepage=args.follow_homepage,
        )
    else:
        result = recon_web_page(args.url, args.timeout, url_type=url_type)

    payload = {
        "ok": "error" not in result or bool(result.get("http_status")),
        "retrieved_at": datetime.now(timezone.utc).isoformat(),
        "recon": result,
    }
    print(json.dumps(payload, ensure_ascii=False, indent=None if args.compact else 2))
    return 0 if payload["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
