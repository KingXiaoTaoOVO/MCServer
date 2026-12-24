#!/usr/bin/env python3
"""One-shot: append GameClub 26.3 jar to official 1.15.2 pack -> 1.15.3 and publish to release v2.9.5."""
import hashlib, json, os, shutil, subprocess, sys, time, urllib.error, urllib.parse, urllib.request, zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
TOKEN = os.environ["GH_TOKEN"]
TAG = "v2.9.5"
OLD_VERSION, NEW_VERSION = "1.15.2", "1.15.3"
OLD_NAME = f"MCServer-Fabric-26.3-Client-{OLD_VERSION}.mrpack"
NEW_NAME = f"MCServer-Fabric-26.3-Client-{NEW_VERSION}.mrpack"
JAR_NAME = "gameclub-26.3.jar"
JAR_MD5 = "7a486316eab18951d0e87d39b0a4d8fe"
OLD_FILE, NEW_FILE, JAR_FILE = Path("old.mrpack"), Path("new.mrpack"), Path("gameclub-26.3.jar")

def log(m): print(m, flush=True)

def api(method, url, body=None, accept="application/vnd.github+json", timeout=120):
    data=None; headers={"Authorization":f"Bearer {TOKEN}","Accept":accept,"X-GitHub-Api-Version":"2022-11-28","User-Agent":"MCServer-Repack"}
    if body is not None:
        if isinstance(body,(dict,list)):
            data=json.dumps(body).encode(); headers["Content-Type"]="application/json"
        else: data=body
    req=urllib.request.Request(url,data=data,method=method,headers=headers)
    try:
        with urllib.request.urlopen(req,timeout=timeout) as resp:
            raw=resp.read()
            if resp.status==204: return None
            if resp.headers.get("Content-Type","").startswith("application/json"): return json.loads(raw.decode("utf-8"))
            return raw
    except urllib.error.HTTPError as e:
        detail=e.read().decode("utf-8","replace")
        raise RuntimeError(f"{method} {url} -> HTTP {e.code}: {detail[:1200]}") from None

def curl(args, timeout=1800):
    proc=subprocess.run(["curl","-sS","--fail-with-body",*args],capture_output=True,text=True,timeout=timeout)
    if proc.returncode!=0: raise RuntimeError(f"curl failed ({proc.returncode}): {proc.stderr[-1200:] or proc.stdout[-1200:]}")
    return proc.stdout

def hfile(path,alg):
    h=hashlib.new(alg)
    with open(path,"rb") as f:
        for c in iter(lambda:f.read(4*1024*1024),b""): h.update(c)
    return h.hexdigest()

def download_asset(repo, asset, dest):
    log(f"downloading {asset['name']} ({asset['size']} bytes) ...")
    t0=time.time()
    curl(["-L","--retry","5","--retry-delay","3","-H",f"Authorization: Bearer {TOKEN}","-H","Accept: application/octet-stream","-o",str(dest),f"https://api.github.com/repos/{repo}/releases/assets/{asset['id']}"])
    if dest.stat().st_size != asset["size"]: raise RuntimeError(f"{dest} size {dest.stat().st_size} != {asset['size']}")
    log(f"downloaded {dest.stat().st_size} bytes in {time.time()-t0:.1f}s")

def main():
    release=api("GET",f"https://api.github.com/repos/{REPO}/releases/tags/{TAG}")
    rel_id=release["id"]; assets=release.get("assets",[])
    old_asset=next((a for a in assets if a["name"]==OLD_NAME),None)
    jar_asset=next((a for a in assets if a["name"]==JAR_NAME),None)
    manifest_asset=next((a for a in assets if a["name"]=="latest-pack.json"),None)
    if not old_asset: raise RuntimeError(f"missing {OLD_NAME}; have {[a['name'] for a in assets]}")
    if not jar_asset: raise RuntimeError(f"missing temporary asset {JAR_NAME}")
    if any(a["name"]==NEW_NAME for a in assets): raise RuntimeError(f"{NEW_NAME} already exists")
    log(f"old id={old_asset['id']} jar id={jar_asset['id']} manifest id={manifest_asset['id'] if manifest_asset else None}")
    download_asset(REPO, old_asset, OLD_FILE)
    download_asset(REPO, jar_asset, JAR_FILE)
    jar_md5=hfile(JAR_FILE,"md5")
    if jar_md5 != JAR_MD5: raise RuntimeError(f"jar md5 mismatch: {jar_md5}")

    tmp_index=None
    with zipfile.ZipFile(OLD_FILE,"r") as zin:
        infos=zin.infolist()
        old_idx=json.loads(zin.read("modrinth.index.json"))
        if old_idx.get("versionId") != OLD_VERSION: raise RuntimeError(f"old index versionId={old_idx.get('versionId')}")
        opt=zin.read("overrides/options.txt"); iris=zin.read("overrides/config/iris.properties")
        if b"enableShaders=false" not in iris: raise RuntimeError("iris enableShaders not false")
        if b"resourcePacks:" not in opt: raise RuntimeError("missing resourcePacks")
        if any(i.filename=="overrides/mods/gameclub-26.3.jar" for i in infos): raise RuntimeError("old pack already has gameclub")
        summary=("统一客户端整合包 1.15.3（PC / Linux / macOS / Android / iOS 通用）：在 1.15.2 基础上内置 GameClub 0.8.3-26.3.30（gameclub-26.3.jar，53 个多人小游戏，按 Esc 暂停菜单点击「游戏俱乐部」打开），并与 Fabric 26.3 模组服服务端同步适配；保持全部默认停用的材质包与光影设置不变（小困 256x 系列、INF_SE_256、MCSGlass 本地资源包默认停用，光影 iterationT 3.2.0 默认关闭 enableShaders=false），仅保留模组自带资源包（tacz_resources、punchy:punchy）与动作类材质包（DetailedAnimations、FreshMovesPlus、HyperPunchy）默认启用。全部模组、材质包与光影内嵌 overrides，零 CDN 外链下载。")
        new_idx=dict(old_idx); new_idx.update({"versionId":NEW_VERSION,"summary":summary,"files":[]})
        new_idx_text=(json.dumps(new_idx,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
        log(f"patching zip: {len(infos)} entries ...")
        t0=time.time()
        with zipfile.ZipFile(NEW_FILE,"w",allowZip64=True,compression=zipfile.ZIP_STORED) as zout:
            for info in infos:
                ni=zipfile.ZipInfo(info.filename,date_time=info.date_time)
                ni.compress_type=info.compress_type; ni.external_attr=info.external_attr; ni.internal_attr=info.internal_attr; ni.create_system=info.create_system; ni.comment=info.comment
                if info.is_dir(): zout.writestr(ni,b"")
                elif info.filename=="modrinth.index.json": zout.writestr(ni,new_idx_text)
                else:
                    with zin.open(info,"r") as src, zout.open(ni,"w") as dst: shutil.copyfileobj(src,dst,4*1024*1024)
            zi=zipfile.ZipInfo("overrides/mods/gameclub-26.3.jar",date_time=(2026,12,24,18,0,0))
            zi.compress_type=zipfile.ZIP_STORED; zi.external_attr=(0o100644 & 0xFFFF)<<16; zi.create_system=3
            with open(JAR_FILE,"rb") as f, zout.open(zi,"w") as dst: shutil.copyfileobj(f,dst,4*1024*1024)
        log(f"zip written in {time.time()-t0:.1f}s size={NEW_FILE.stat().st_size}")
    with zipfile.ZipFile(NEW_FILE,"r") as zc:
        bad=zc.testzip()
        if bad: raise RuntimeError(f"CRC fail {bad}")
        if len(zc.infolist()) != len(infos)+1: raise RuntimeError("entry count mismatch")
        if zc.read("overrides/options.txt")!=opt or zc.read("overrides/config/iris.properties")!=iris: raise RuntimeError("options/iris changed")
        if hashlib.md5(zc.read("overrides/mods/gameclub-26.3.jar")).hexdigest()!=JAR_MD5: raise RuntimeError("packed jar md5 mismatch")
        if json.loads(zc.read("modrinth.index.json")).get("versionId")!=NEW_VERSION: raise RuntimeError("new index mismatch")
    new_size=NEW_FILE.stat().st_size; new_sha1=hfile(NEW_FILE,"sha1"); new_sha256=hfile(NEW_FILE,"sha256")
    log(f"verified new size={new_size} sha1={new_sha1} sha256={new_sha256}")

    log("uploading new mrpack...")
    t0=time.time()
    upload_url=f"https://uploads.github.com/repos/{REPO}/releases/{rel_id}/assets?name={urllib.parse.quote(NEW_NAME)}"
    out=curl(["-X","POST","-H",f"Authorization: Bearer {TOKEN}","-H","Content-Type: application/zip","--upload-file",str(NEW_FILE),upload_url])
    uploaded=json.loads(out)
    if uploaded.get("state")!="uploaded" or uploaded.get("size")!=new_size or uploaded.get("name")!=NEW_NAME: raise RuntimeError(f"upload verify failed: {out[:800]}")
    log(f"uploaded asset id={uploaded['id']} in {time.time()-t0:.1f}s")
    api("DELETE",f"https://api.github.com/repos/{REPO}/releases/assets/{old_asset['id']}")
    log("old mrpack asset deleted")
    api("DELETE",f"https://api.github.com/repos/{REPO}/releases/assets/{jar_asset['id']}")
    log("temporary jar asset deleted")

    manifest=json.loads(Path("latest-pack.json").read_text(encoding="utf-8"))
    if "1.15.3 更新" not in manifest.get("notes",""):
        manifest["notes"]=manifest.get("notes","").rstrip("；;。")+"；1.15.3 更新：客户端整合包内置 GameClub 0.8.3-26.3.30（gameclub-26.3.jar，53 个多人小游戏，按 Esc 暂停菜单点击「游戏俱乐部」打开），并已在 Fabric 26.3 模组服安装同版本服务端同步；zMenu 新增游戏俱乐部入口与 /gameclub 菜单（共 22 个菜单）；保持 1.15.2 的默认停用材质包与光影设置不变。"
    now=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec="seconds")
    download_url=f"https://github.com/{REPO}/releases/download/{TAG}/{NEW_NAME}"
    manifest.update({"version":NEW_VERSION,"tag":TAG,"publishedAt":now,"fileName":NEW_NAME,"downloadUrl":download_url,"size":new_size,"sha256":new_sha256,"sha1":new_sha1,"mirrorUrls":[f"https://gh-proxy.com/{download_url}?v={new_sha1[:10]}"],"releaseUrl":f"https://github.com/{REPO}/releases/tag/{TAG}"})
    Path("latest-pack.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    if manifest_asset:
        api("DELETE",f"https://api.github.com/repos/{REPO}/releases/assets/{manifest_asset['id']}")
    out2=curl(["-X","POST","-H",f"Authorization: Bearer {TOKEN}","-H","Content-Type: application/json","--upload-file","latest-pack.json",f"https://uploads.github.com/repos/{REPO}/releases/{rel_id}/assets?name=latest-pack.json"])
    u2=json.loads(out2)
    if u2.get("state")!="uploaded" or u2.get("name")!="latest-pack.json": raise RuntimeError(f"manifest upload failed: {out2[:800]}")
    log("release latest-pack.json asset replaced")

    subprocess.run(["git","config","user.name","MCServer Release Bot"],check=True)
    subprocess.run(["git","config","user.email","actions@users.noreply.github.com"],check=True)
    subprocess.run(["git","add","latest-pack.json"],check=True)
    subprocess.run(["git","commit","-m",f"pack {NEW_VERSION}: add GameClub 0.8.3-26.3.30"],check=True)
    subprocess.run(["git","push","origin","HEAD:main"],check=True)
    log("latest-pack.json committed and pushed")
    summary=os.environ.get("GITHUB_STEP_SUMMARY")
    if summary:
        with open(summary,"a",encoding="utf-8") as f:
            f.write(f"### Official pack {NEW_VERSION} published\n\n- File: `{NEW_NAME}`\n- Size: {new_size}\n- SHA1: `{new_sha1}`\n- SHA256: `{new_sha256}`\n- Added: `gameclub-26.3.jar` (md5 `{JAR_MD5}`)\n")
    log("DONE")

if __name__=="__main__":
    try: main()
    except Exception as exc:
        print(f"ERROR: {exc}",file=sys.stderr,flush=True); sys.exit(1)