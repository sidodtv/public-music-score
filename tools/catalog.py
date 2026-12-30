"""Build the English, Japanese and Simplified Chinese catalogs. Python 3.9+."""
import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/sidodtv/public-music-score"
RAW = "https://raw.githubusercontent.com/sidodtv/public-music-score/main"
LANG = {"en": "README.md", "ja": "README.ja.md", "zh-CN": "README.zh-CN.md"}
NAV = "[English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)\n\n"
METHOD = {"en": "Transcription", "ja": "採譜方法", "zh-CN": "录谱方法"}
PLAYBACK = {
    "en": "Turn on sound in the player to hear the orchestra.",
    "ja": "プレーヤーのスピーカーを押すと音が出ます。",
    "zh-CN": "点击播放器的扬声器图标即可听到演奏。",
}
PERFORMANCE = {
    "en": ("Performances", "Download MP4", "How the instruments work", "Release notes",
           "The score’s CC BY 4.0 grant does not cover the linked video or its soundtrack."),
    "ja": ("演奏映像", "MP4をダウンロード", "物理音源の仕組みと聴きどころ", "公開ページ",
           "楽譜のCC BY 4.0は、リンク先の映像と演奏音源には適用されません。"),
    "zh-CN": ("演奏视频", "下载MP4", "物理建模音源与聆听指南", "发布页",
              "乐谱的 CC BY 4.0 许可不涵盖链接中的视频和演奏音频。"),
}
TEXT = {
    "en": (
        "Public Music Score",
        "Choose a work to find individual movements, the source edition and the revision history. The links in the last column give you the complete score.",
        "Composer | Work | Orchestrator | Sections | Source and method | Full score",
        "Open the compressed MusicXML file (.mxl) in a notation editor, or import the MIDI file (.mid) into a DAW. Each work page explains the playback settings and any editorial decisions.",
        "Add or revise a work", "Catalog data", "Download the collection", "License",
        "The original contributions to this collection, including transcriptions, editorial notes and documentation, are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit sidodtv, link to the work and the license, and indicate any changes. This grant covers only rights the contributor can license. See [LICENSE](LICENSE)."
    ),
    "ja": (
        "Public Music Score",
        "作品名を選ぶと、各曲のファイル、底本、校正記録が開きます。右端のリンクからは全曲版をダウンロードできます。",
        "作曲者 | 作品 | 管弦楽編曲 | 収録数 | 底本と採譜方法 | 全曲版",
        "楽譜を開くときは圧縮MusicXML（.mxl）、演奏をDAWで編集するときはMIDI（.mid）を選んでください。再生設定と採譜上の判断は各作品のページにまとめています。",
        "作品の追加・修正", "作品一覧データ", "全作品をまとめてダウンロード", "ライセンス",
        "このリポジトリで新たに作成した採譜データ、校正記録、解説などは [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.ja) で公開しています。sidodtv の表示、作品とライセンスへのリンクを添え、変更した場合はその旨を記してください。適用範囲は提供者が許諾できる権利に限ります。[LICENSE](LICENSE) もご覧ください。"
    ),
    "zh-CN": (
        "Public Music Score",
        "点击作品名可查看分曲文件、底本和校对记录。最右栏提供全曲文件。",
        "作曲 | 作品 | 管弦乐编配 | 分曲数 | 底本与录谱方法 | 全曲下载",
        "在制谱软件中打开压缩版 MusicXML（.mxl），或将 MIDI（.mid）导入数字音频工作站。各作品页面列出了播放设置和记谱时的取舍。",
        "添加或修订作品", "作品目录数据", "下载全部作品", "许可协议",
        "本仓库新增的录谱数据、校对记录和说明等内容采用 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.zh-hans) 许可。请注明 sidodtv，附上作品及许可协议链接，并说明所做的修改。授权仅限于贡献者有权许可的部分。详见 [LICENSE](LICENSE)。"
    )
}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def catalog(check):
    def output(path, content):
        matches = path.is_file() and path.read_bytes() == content.encode("utf-8")
        if check and not matches:
            raise SystemExit(f"Update required: {path.relative_to(ROOT)}")
        if not matches:
            path.write_bytes(content.encode("utf-8"))

    data, lines = [], {lang: [] for lang in LANG}
    films = {lang: [] for lang in LANG}
    # Windows and POSIX compare Path objects differently. Use the same order for every checkout.
    for path in sorted((ROOT / "scores").glob("*/*/score.json"), key=lambda p: p.parts):
        folder = path.parent
        rel = folder.relative_to(ROOT).as_posix()
        score = json.loads(path.read_text(encoding="utf-8"))
        for key in ("title", "composer", "source", "credit", "files", "movements"):
            if not score.get(key):
                raise ValueError(f"{rel}: missing {key}")
        if score["license"] != "CC-BY-4.0":
            raise ValueError(f"{rel}: check the license")
        links = []
        source = score.get("source_details", {})
        references = dict(source.get("method", {}))
        if "bar_index" in source:
            references["bar_index"] = source["bar_index"]
        for item in [score, *score["movements"], {"files": references}]:
            for name, value in item["files"].items():
                p = PurePosixPath(value)
                if p.is_absolute() or ".." in p.parts or "\\" in value or not (folder / p).is_file():
                    raise ValueError(f"{rel}: missing or invalid file {value}")
                if item is score:
                    links.append(f"[{name}]({RAW}/{rel}/{value})")
        for film in score.get("performances", []):
            if "comparison_audio" in film:
                audio = film["comparison_audio"]
                asset = ROOT / "docs" / audio["file"]
                if asset.stat().st_size != audio["bytes"] or digest(asset) != audio["sha256"]:
                    raise ValueError(f"{rel}: invalid comparison audio")
        for lang, filename in LANG.items():
            if not (folder / filename).is_file():
                raise ValueError(f"{rel}: missing {filename}")
            for film in score.get("performances", []):
                guide = PurePosixPath(film["guide"][lang])
                if guide.is_absolute() or ".." in guide.parts or not (folder / guide).is_file():
                    raise ValueError(f"{rel}: invalid performance guide {guide}")
                _, download_film, more, release, rights = PERFORMANCE[lang]
                mb = round(film["bytes"] / 1_000_000)
                preview = film.get("preview")
                caption = f'**{film["title"][lang]}**'
                if preview:
                    caption += f' · {preview["height"]}p'
                caption += f'\n\n{film["summary"][lang]}\n\n'
                if "listening_guide" in film:
                    link = film["listening_guide"]
                    guide_url = link.get("urls", {}).get(lang, link["url"])
                    caption += f'**[{link["label"][lang]}]({guide_url})**\n\n'
                if "comparison_audio" in film:
                    audio = film["comparison_audio"]
                    duration = round(audio["duration_seconds"])
                    label = f'{audio["label"][lang]} · {audio["format"]} · {duration // 60}:{duration % 60:02d} · {audio["bitrate_kbps"]} kbps'
                    caption += f'[{label}]({audio["url"]})\n\n'
                if preview:
                    caption += f'{preview["url"]}\n\n'
                caption += (
                    f'[{download_film} · {film["height"]}p · {mb} MB]({film["download_url"]}) · '
                    f'[{more}]({rel}/{guide}) · [{release}]({film["release_url"]})\n\n'
                )
                if not film["covered_by_score_license"]:
                    caption += rights + "\n\n"
                films[lang].append(caption)
            def localized(key):
                value = score.get(key) or "—"
                return value.get(lang) or value["en"] if isinstance(value, dict) else value
            source_links = []
            if source.get("catalog_url"):
                source_links.append(f'[{source["label"]}]({source["catalog_url"]})')
            if lang in references:
                source_links.append(f'[{METHOD[lang]}]({rel}/{references[lang]})')
            reference = " · ".join(source_links) or "—"
            lines[lang].append(f'| {localized("composer")} | [{localized("title")}]({rel}/{filename}) | {localized("arranger")} | {len(score["movements"])} | {reference} | {" · ".join(links)} |\n')
        files = sorted(
            (p for p in folder.rglob("*") if p.is_file() and p != folder / "SHA256SUMS"),
            key=lambda p: p.parts,
        )
        output(folder / "SHA256SUMS", "".join(f"{digest(p)}  {p.relative_to(folder).as_posix()}\n" for p in files))
        data.append({"path": rel, **score})
    if not data:
        raise SystemExit("No scores found")
    for lang, filename in LANG.items():
        title, intro, table, usage, howto, machine, download, license, notice = TEXT[lang]
        page = f"# {title}\n\n{NAV}{intro}\n\n| {table} |\n|---|---|---|---:|---|---|\n"
        page += "".join(lines[lang]) + "\n" + usage + "\n\n"
        if films[lang]:
            page += f"## {PERFORMANCE[lang][0]}\n\n"
            if any(film.get("preview") for item in data for film in item.get("performances", [])):
                page += PLAYBACK[lang] + "\n\n"
            page += "".join(films[lang])
            page += f"## {machine}\n\n"
        page += f"[{howto}](CONTRIBUTING.md) · [{machine}](catalog.json) · [{download}]({REPO}/archive/refs/heads/main.zip)\n\n"
        output(ROOT / filename, page + f"## {license}\n\n{notice}\n")
    output(ROOT / "catalog.json", json.dumps(data, ensure_ascii=False, indent=2) + "\n")
    print(f"{len(data)} works / {sum(len(s['movements']) for s in data)} movements")

if __name__ == "__main__":
    cli = argparse.ArgumentParser()
    cli.add_argument("--check", action="store_true", help="Verify links and checksums without writing")
    catalog(cli.parse_args().check)
