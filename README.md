# Python Module 08

<p align="center">
  <a href="#readme">English</a> | <a href="#readme-日本語">JP</a>
</p>

---

<a id="readme"></a>
<details open>
  <summary><b>English</b></summary>

## what's learned?
`sys`, `os`, `site`, `venv`, `pandas`, `numpy`, `matplotlib`, `pip`, `Poetry`, `requirements.txt`, `pyproject.toml`

## ex0
### keywords
`sys`, `os`, `site`, `venv`

### sys module
A Python prefix is the base directory of a Python installation.
It’s the root path used to locate libraries, packages, and runtime files.

`sys.prefix`: A string giving the site-specific directory prefix where the platform independent Python files are installed; on Unix, the default is `/usr/local`. When running under a virtual environment, `prefix` and `exec_prefix` are now set to the virtual environment prefix by the _path initialization_, instead of site. This means that prefix and exec_prefix always point to the virtual environment, even when site is disabled (-S).

`sys.base_prefix`: the prefix of the “real” Python installation before a virtual environment.

| Name              | Meaning                                          | Main use                     | Behavior in venv                  |
| ----------------- | ------------------------------------------------ | ---------------------------- | --------------------------------- |
| `sys.prefix`      | Base directory of the current Python environment | Library/package lookup       | Points to the virtual environment |
| `sys.base_prefix` | Base directory of the original Python install    | Detect/reference base Python | Stays unchanged                   |
| `sys.exec_prefix` | Base directory for platform-dependent binaries   | Extension modules/binaries   | Usually same as `prefix`          |


## ex1
### keywords
`pandas`, `numpy`, `matplotlib`, `pip`, `Poetry`, `requirements.txt`, `pyproject.toml`

### pandas

## ex2
### keywords
`.env`, `.gitignore`, **hardcoded secrets**

### hardcoded secrets

---

<a id="readme-日本語"></a>
<details>
  <summary><b>日本語</b></summary>

## what's learned?
`sys`, `os`, `site`, `venv`, `pandas`, `numpy`, `matplotlib`, `pip`, `Poetry`, `requirements.txt`, `pyproject.toml`

## ex0
### keywords
`sys`, `os`, `site`, `venv`

### sys module
prefix は Python では「インストール先ディレクトリの基準パス（起点）」という意味です。Python がライブラリや設定ファイルを探すときの“基準フォルダ”になります。

`sys.prefix` と `sys.exec_prefix` はどちらも「Pythonのインストール先の基準ディレクトリ」を表す。

- `sys.prefix`: 
Python の “プラットフォーム非依存” なもの（主に純粋 Python のライブラリ）を探す基準。例：.../lib/python3.x/... や venv のルートなど。

- `sys.exec_prefix`: 
プラットフォーム依存のもの（C拡張 .so/.pyd、バイナリ、実行時依存）を探す基準。例：.../lib-dynload や、OS/CPU 依存の場所。

多くの環境では 同じ値 になります（特に venv だとほぼ同じ）。
ただし、ビルド構成や古い仕組み（分離インストール）などで
「純粋 Python の置き場」と「バイナリの置き場」が分かれていると 値が分かれることがあります。

- `sys.base_prefix`: 元の Python（venv 作成前）の prefix

| 項目                | 意味                          | 主な用途                       | venv使用時の挙動         |
| ----------------- | --------------------------- | -------------------------- | ------------------ |
| `sys.prefix`      | 現在の Python 環境の基準ディレクトリ      | ライブラリや site-packages の探索基準 | 仮想環境のパスに変わる        |
| `sys.base_prefix` | 仮想環境作成前の元の Python の基準ディレクトリ | venv 判定・元環境の参照             | 元の Python のまま変わらない |
| `sys.exec_prefix` | OS依存バイナリや拡張モジュール用の基準ディレクトリ  | `.so` / `.pyd` など実行系ファイル探索 | 多くの場合 `prefix` と同じ |

- `sys.excutable`: 
`sys.prefix`が「その環境のルートディレクトリ（フォルダ）」を指すのに対し、`sys.executable`は「実行ファイルそのもの」を指します。

## os module
`os.environ.get()`, `os.getenv()`: 
コンピュータの「環境変数」の中から変数を探し、その値を参照します。

例: `os.environ.get("VIRTUAL_ENV")`

注意: `os.environ.get("VIRTUAL_ENV")` は、あくまで「シェルで activate コマンドを叩いた際」にセットされる変数を見ているに過ぎません。

## ex1
### keywords
`pandas`, `requests`, `numpy`, `matplotlib`, `pip`, `Poetry`, `requirements.txt`, `pyproject.toml`

### pandas
データの読み込みから加工、集計、そして分析の準備までを一貫して行うことができます。
- データの読み込み・書き出し: CSV、Excel、SQLデータベース、JSONなど、多様な形式のファイルを簡単に読み書きできます。
- データの清掃（クリーニング）: 欠損値（空のデータ）の穴埋めや削除、重複データの排除などが容易です。
- データの加工: 行や列の入れ替え、条件によるデータの抽出、複数の表の結合などが直感的に行えます。
- 統計解析・集計: 平均値や中央値の算出、グループごとの集計（ピボットテーブルのような機能）が数行のコードで実行可能です。

### requests
ブラウザ（ChromeやSafariなど）が裏側で行っている「サーバーへのリクエスト」を、Pythonプログラムから実行するために使われます。

```python
import requests

response = requests.get("https://api.example.com/data")
print(response.text)
```

### matplotlib


### pip vs poetry

| 項目       | pip                       | Poetry                                 |
| -------- | ------------------------- | -------------------------------------- |
| 役割       | Pythonパッケージの**インストールツール** | 依存管理＋パッケージ管理＋仮想環境管理をまとめたツール            |
| 管理対象     | パッケージのみ                   | パッケージ・依存関係・プロジェクト設定                    |
| 依存関係の記録  | `requirements.txt` を手動管理  | `pyproject.toml` と `poエtry.lock` を自動管理 |
| 仮想環境     | venv など別途用意               | 自動で作成・管理できる                            |
| バージョン固定  | 手動で freeze など             | lockファイルで自動固定                          |
| プロジェクト管理 | 基本しない                     | プロジェクト作成〜公開まで対応                        |


## ex2
### keywords
`.env`, `.gitignore`, **hardcoded secrets**

### hardcoded secrets


</details>