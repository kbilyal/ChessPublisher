import json, os, pathlib, hashlib, subprocess, urllib.request, re
releases = json.loads(pathlib.Path("migration-manifest.json").read_text())
repo = os.environ["GITHUB_REPOSITORY"]
assert repo == "kbilyal/ChessPublisher-Releases", repo
for release in releases:
    tag = release["tag"]
    assert re.fullmatch(r"macos-v[0-9.]+-b[0-9]+", tag)
    assert release["prerelease"] is True
    folder = pathlib.Path(os.environ["RUNNER_TEMP"])/tag
    folder.mkdir(exist_ok=True)
    files = []
    for asset in release["assets"]:
        name = asset["name"]
        assert re.fullmatch(r"ChessPublisher-macOS-[0-9.]+-[0-9]+(?:\.dmg|-SHA256\.txt)", name), name
        assert asset["url"] == f"https://github.com/kbilyal/ChessPublisher/releases/download/{tag}/{name}"
        path = folder / name
        urllib.request.urlretrieve(asset["url"], path)
        assert path.stat().st_size == asset["size"], name
        assert "sha256:"+hashlib.file_digest(path.open("rb"),"sha256").hexdigest() == asset["digest"], name
        files.append(str(path))
    notes = folder/"release-notes.md"
    notes.write_text(release["body"], encoding="utf-8")
    existing = subprocess.run(["gh","release","view",tag,"--repo",repo,"--json","assets,isPrerelease"],capture_output=True,text=True)
    if existing.returncode == 0:
        data=json.loads(existing.stdout)
        expected={a["name"]:a["size"] for a in release["assets"]}
        actual={a["name"]:a["size"] for a in data["assets"]}
        assert actual==expected and data["isPrerelease"], tag
        print("Already mirrored:",tag,flush=True)
        continue
    subprocess.run(["gh","release","create",tag,*files,"--repo",repo,"--target",os.environ["GITHUB_SHA"],"--title",release["name"],"--notes-file",str(notes),"--prerelease","--latest=false"],check=True)
    print("Mirrored and verified:",tag,flush=True)
