# Adding a work · 作品の追加 · 添加作品

[English](README.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

## English

1. Create a folder under `scores/<composer>/<work-edition>/`. Keep a suite in one folder. Give a different orchestration or edition its own folder.
2. Use [the first work](scores/mussorgsky/pictures-at-an-exhibition-ravel-1929/score.json) as a metadata example. Supply the three README files, the source edition, the credit and the license. List the files relative to that work. A single piece has one entry in `movements`. Use short ASCII paths and two-digit numbers for the movements. Optionally add `source_details` to link the exact copy and transcription notes from the catalog. Use `label` and `catalog_url` for the source, `method` for the three language paths and `bar_index` for a bar-to-page table.
3. Export from the saved score, reopen the files, then check the bar count, pitches, timing, rests, repeats and ties. Note unresolved readings in `review/`. Only include material that you are entitled to share on these terms.
4. Run the commands below from the repository root. Commit the work, the generated catalogs and the checksums together. For a correction, update the existing folder and include the page, measure, part and reason in the change.

## 日本語

1. `scores/作曲者/作品名と版/` を半角英数字とハイフンで作ります。組曲は1フォルダにまとめ、別編曲や別の版はフォルダを分けます。
2. [最初の作品の score.json](scores/mussorgsky/pictures-at-an-exhibition-ravel-1929/score.json) を参考に、曲名、底本、クレジット、ライセンス、各ファイルへの相対パスを記入します。単独の曲は `movements` に1件だけ登録します。下の3言語のREADMEを用意します。 底本と採譜方法へのリンクを一覧に載せる場合は、`source_details` の `label` と `catalog_url` に書誌名とURL、`method` に3言語の解説へのパス、`bar_index` に小節とページの対応表へのパスを指定します。
3. 保存した採譜データから書き出し、再度開いて小節数・音高・音価・休符・反復・タイを確認します。判断の分かれる箇所は `review/` に残します。公開できる権利のあるファイルだけを含めます。
4. リポジトリの先頭で次のコマンドを実行し、作品と自動更新された一覧・チェックサムを一緒にコミットします。訂正は既存フォルダに反映し、印刷頁・小節・楽器と訂正理由を記録します。

## 简体中文

1. 在 `scores/<作曲家>/<作品及版本>/` 下新建目录，路径使用英文字母、数字和连字符。组曲放在同一目录，其他编配或版本另建目录。
2. 参照[首部作品的 score.json](scores/mussorgsky/pictures-at-an-exhibition-ravel-1929/score.json) 填写曲名、底本、署名、许可和文件相对路径。单曲只需在 `movements` 中填一项。准备下列三种语言的说明文件。 如需从目录链接到底本与录谱说明，可在 `source_details` 中用 `label` 和 `catalog_url` 标明底本名称和网址，用 `method` 指定三种语言的说明路径，用 `bar_index` 指定小节与页码对照表的路径。
3. 将保存的乐谱数据导出后重新打开，核对小节数、音高、时值、休止、反复和延音线。在 `review/` 中记录存疑之处。只提交有权按此许可公开的文件。
4. 在仓库根目录执行下列命令，将作品、自动生成的目录与校验值一同提交。修订时请沿用原目录，注明印刷页码、小节、乐器和修订原因。

## Python 3.9+

```sh
python tools/catalog.py
python tools/catalog.py --check
```

```text
scores/
  mussorgsky/
    pictures-at-an-exhibition-ravel-1929/
      README.md
      README.ja.md
      README.zh-CN.md
      score.json
      musicxml/
      midi/
      data/
      review/
      SHA256SUMS
```
