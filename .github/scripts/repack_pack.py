#!/usr/bin/env python3
"""Repack the official MCServer client modpack on GitHub Actions.

Downloads the currently published .mrpack, replaces overrides/options.txt with
the committed full keybind configuration, publishes the new versioned asset,
removes the old asset, and updates latest-pack.json (repo + release asset).
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
TOKEN = os.environ["GH_TOKEN"]
TAG = os.environ.get("RELEASE_TAG", "v2.9.5")
OLD_VERSION = os.environ.get("OLD_VERSION", "1.15.0")
NEW_VERSION = os.environ.get("NEW_VERSION", "1.15.1")
OLD_NAME = f"MCServer-Fabric-26.3-Client-{OLD_VERSION}.mrpack"
NEW_NAME = f"MCServer-Fabric-26.3-Client-{NEW_VERSION}.mrpack"
OPTIONS_PATH = Path(f"pack/{NEW_VERSION}/overrides/options.txt")
OLD_FILE = Path("old.mrpack")
NEW_FILE = Path("new.mrpack")


def log(msg):
    print(msg, flush=True)


def api(method, url, body=None, accept="application/vnd.github+json"):
    data = None
    headers = {
        "Authorization": f"Bearer {TOKEN}",
        "Accept": accept,
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "MCServer-Repack",
    }
    if body is not None:
        if isinstance(body, (dict, list)):
            data = json.dumps(body).encode("utf-8")
            headers["Content-Type"] = "application/json"
        else:
            data = body
    req = urllib.request.Request(url, data=data, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=120) as resp:
            raw = resp.read()
            if resp.status == 204:
                return None
            if resp.headers.get("Content-Type", "").startswith("application/json"):
                return json.loads(raw.decode("utf-8"))
            return raw
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        raise RuntimeError(f"{method} {url} -> HTTP {e.code}: {detail[:1200]}") from None


def curl(args, timeout=1800):
    proc = subprocess.run(["curl", "-sS", "--fail-with-body", *args], capture_output=True, text=True, timeout=timeout)
    if proc.returncode != 0:
        raise RuntimeError(f"curl failed ({proc.returncode}): {proc.stderr[-1200:] or proc.stdout[-1200:]}")
    return proc.stdout


def sha1_file(path):
    h = hashlib.sha1()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(4 * 1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    options = OPTIONS_PATH.read_bytes()
    options_lines = options.decode("utf-8-sig").splitlines()
    new_keys = [l for l in options_lines if l.startswith("key_")]
    if len(new_keys) < 180:
        raise RuntimeError(f"Refusing to repack: only {len(new_keys)} keybind lines in {OPTIONS_PATH}")
    log(f"options.txt: {len(options)} bytes, {len(new_keys)} keybinds")

    release = api("GET", f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}")
    release_id = release["id"]
    assets = release.get("assets", [])
    old_asset = next((a for a in assets if a["name"] == OLD_NAME), None)
    if not old_asset:
        raise RuntimeError(f"Old asset not found on {TAG}: {OLD_NAME}; have: {[a['name'] for a in assets]}")
    if any(a["name"] == NEW_NAME for a in assets):
        raise RuntimeError(f"Target asset already exists on {TAG}: {NEW_NAME}")
    manifest_asset = next((a for a in assets if a["name"] == "latest-pack.json"), None)
    log(f"old asset id={old_asset['id']} size={old_asset['size']}")

    # Download the previous release asset.
    log("downloading old mrpack...")
    t0 = time.time()
    curl([
        "-L", "--retry", "5", "--retry-delay", "3",
        "-H", f"Authorization: Bearer {TOKEN}",
        "-H", "Accept: application/octet-stream",
        "-o", str(OLD_FILE),
        f"https://api.github.com/repos/{REPO}/releases/assets/{old_asset['id']}",
    ])
    if OLD_FILE.stat().st_size != old_asset["size"]:
        raise RuntimeError(f"Downloaded size {OLD_FILE.stat().st_size} != expected {old_asset['size']}")
    log(f"downloaded {OLD_FILE.stat().st_size} bytes in {time.time() - t0:.1f}s")

    # Repack: copy every entry, replace overrides/options.txt only.
    log("patching zip...")
    t0 = time.time()
    with zipfile.ZipFile(OLD_FILE, "r") as zin:
        infos = zin.infolist()
        target_entries = [i for i in infos if i.filename == "overrides/options.txt"]
        if len(target_entries) != 1:
            raise RuntimeError(f"Expected exactly one overrides/options.txt, found {len(target_entries)}")
        old_options = zin.read(target_entries[0])
        log(f"old overrides/options.txt: {len(old_options)} bytes, {sum(1 for l in old_options.decode('utf-8-sig').splitlines() if l.startswith('key_'))} keybinds")
        with zipfile.ZipFile(NEW_FILE, "w", allowZip64=True, compression=zipfile.ZIP_STORED) as zout:
            for info in infos:
                ni = zipfile.ZipInfo(info.filename, date_time=info.date_time)
                ni.compress_type = info.compress_type
                ni.external_attr = info.external_attr
                ni.internal_attr = info.internal_attr
                ni.create_system = info.create_system
                ni.comment = info.comment
                if info.is_dir():
                    zout.writestr(ni, b"")
                elif info.filename == "overrides/options.txt":
                    zout.writestr(ni, options)
                else:
                    with zin.open(info, "r") as src, zout.open(ni, "w") as dst:
                        shutil.copyfileobj(src, dst, 4 * 1024 * 1024)
    log(f"zip written in {time.time() - t0:.1f}s, size={NEW_FILE.stat().st_size}")

    # Verify new zip thoroughly.
    with zipfile.ZipFile(NEW_FILE, "r") as zcheck:
        bad = zcheck.testzip()
        if bad:
            raise RuntimeError(f"CRC check failed at {bad}")
        patched = zcheck.read("overrides/options.txt")
        if patched != options:
            raise RuntimeError("Patched options.txt content mismatch")
        patched_keys = [l for l in patched.decode("utf-8-sig").splitlines() if l.startswith("key_")]
        if patched_keys != new_keys:
            raise RuntimeError("Patched keybind lines mismatch")
        if len(zcheck.infolist()) != len(infos):
            raise RuntimeError("Zip entry count changed unexpectedly")
    log("new zip verified")

    new_size = NEW_FILE.stat().st_size
    new_sha1 = sha1_file(NEW_FILE)
    new_sha256 = sha256_file(NEW_FILE)
    log(f"new size={new_size} sha1={new_sha1} sha256={new_sha256}")

    # Upload the new asset version.
    log("uploading new mrpack...")
    t0 = time.time()
    upload_url = f"https://uploads.github.com/repos/{REPO}/releases/{release_id}/assets?name={urllib.parse.quote(NEW_NAME)}"
    out = curl([
        "-X", "POST",
        "-H", f"Authorization: Bearer {TOKEN}",
        "-H", "Content-Type: application/zip",
        "--data-binary", f"@{NEW_FILE}",
        upload_url,
    ])
    uploaded = json.loads(out)
    if uploaded.get("state") != "uploaded" or uploaded.get("size") != new_size or uploaded.get("name") != NEW_NAME:
        raise RuntimeError(f"Upload verification failed: {out[:800]}")
    log(f"uploaded asset id={uploaded['id']} in {time.time() - t0:.1f}s")

    # Remove the superseded asset only after the replacement is uploaded and verified.
    api("DELETE", f"https://api.github.com/repos/{REPO}/releases/assets/{old_asset['id']}")
    log("old mrpack asset deleted")

    # Update latest-pack.json.
    manifest = json.loads(Path("latest-pack.json").read_text(encoding="utf-8"))
    download_url = f"https://github.com/{REPO}/releases/download/{TAG}/{NEW_NAME}"
    china_tz = timezone(timedelta(hours=8))
    now = datetime.now(china_tz).isoformat(timespec="seconds")
    base_notes = manifest.get("notes", "")
    note_suffix = f"；{NEW_VERSION} 更新：整合包内置当前客户端完整 {len(new_keys)} 项按键键位配置（options.txt），修复此前仅内置 1 项键位的问题。"
    if f"{NEW_VERSION} 更新" not in base_notes:
        base_notes = base_notes + note_suffix
    manifest.update({
        "version": NEW_VERSION,
        "tag": TAG,
        "publishedAt": now,
        "notes": base_notes,
        "fileName": NEW_NAME,
        "downloadUrl": download_url,
        "size": new_size,
        "sha256": new_sha256,
        "sha1": new_sha1,
        "mirrorUrls": [f"https://gh-proxy.com/{download_url}?v={new_sha1[:10]}"],
        "releaseUrl": f"https://github.com/{REPO}/releases/tag/{TAG}",
    })
    Path("latest-pack.json").write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # Replace the latest-pack.json release asset as well.
    if manifest_asset:
        api("DELETE", f"https://api.github.com/repos/{REPO}/releases/assets/{manifest_asset['id']}")
    upload_url2 = f"https://uploads.github.com/repos/{REPO}/releases/{release_id}/assets?name=latest-pack.json"
    out2 = curl([
        "-X", "POST",
        "-H", f"Authorization: Bearer {TOKEN}",
        "-H", "Content-Type: application/json",
        "--data-binary", "@latest-pack.json",
        upload_url2,
    ])
    uploaded2 = json.loads(out2)
    if uploaded2.get("state") != "uploaded" or uploaded2.get("name") != "latest-pack.json":
        raise RuntimeError(f"Manifest asset upload failed: {out2[:800]}")
    log("release latest-pack.json asset replaced")

    # Commit the manifest update to the public repository.
    subprocess.run(["git", "config", "user.name", "MCServer Release Bot"], check=True)
    subprocess.run(["git", "config", "user.email", "actions@users.noreply.github.com"], check=True)
    subprocess.run(["git", "add", "latest-pack.json"], check=True)
    subprocess.run(["git", "commit", "-m", f"pack {NEW_VERSION}: sync full client keybinds ({len(new_keys)})"], check=True)
    subprocess.run(["git", "push", "origin", "HEAD:main"], check=True)
    log("latest-pack.json committed and pushed")

    summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary, "a", encoding="utf-8") as f:
            f.write("### Official pack repacked\n\n")
            f.write(f"- Version: {NEW_VERSION}\n- File: {NEW_NAME}\n- Size: {new_size}\n")
            f.write(f"- SHA256: {new_sha256}\n- SHA1: {new_sha1}\n- Keybinds: {len(new_keys)}\n")
    log("DONE")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr, flush=True)
        sys.exit(1)