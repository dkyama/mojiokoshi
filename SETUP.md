# セットアップガイド

このプログラムを実行する前に、必要なソフトウェアをインストールする必要があります。

## 必須要件

### 1. Python 3.12以上

プロジェクトには既にPython 3.12が設定されています。

### 2. uv（Pythonパッケージマネージャー）

既にインストール済みの場合はスキップしてください。

[公式インストールガイド](https://docs.astral.sh/uv/getting-started/installation/)

### 3. ffmpeg（重要！）

**Whisperは音声処理にffmpegが必須です。**

## ffmpegのインストール方法

### 方法1: Chocolatey（推奨 - 管理者権限が必要）

1. PowerShellを**管理者として実行**
2. 以下のコマンドを実行：

```powershell
choco install ffmpeg
```

### 方法2: 手動インストール（管理者権限不要）

1. [ffmpeg公式サイト](https://www.gyan.dev/ffmpeg/builds/)から最新版をダウンロード
   - 「ffmpeg-release-essentials.zip」を選択

2. ダウンロードしたZIPファイルを解凍
   - 例: `C:\ffmpeg` に解凍

3. 環境変数PATHに追加
   - Windowsキー + R → `sysdm.cpl` を実行
   - 「詳細設定」タブ → 「環境変数」
   - ユーザー環境変数の「Path」を選択 → 「編集」
   - 「新規」をクリック → `C:\ffmpeg\bin` を追加（解凍先に応じて変更）
   - すべてのウィンドウで「OK」をクリック

4. 新しいPowerShellウィンドウを開いて確認：

```powershell
ffmpeg -version
```

### 方法3: Scoop（管理者権限不要）

Scoopがインストールされている場合：

```powershell
scoop install ffmpeg
```

## インストール確認

ffmpegが正しくインストールされたか確認：

```powershell
ffmpeg -version
```

以下のような出力が表示されればOKです：
```
ffmpeg version ...
```

## プロジェクトのセットアップ

ffmpegのインストール後：

```powershell
# 依存関係のインストール
uv sync

# プログラムの実行
uv run python main.py
```

## トラブルシューティング

### 「ffmpegが見つかりません」エラー

**原因**: ffmpegがPATHに追加されていない

**解決方法**:
1. PowerShellを再起動（環境変数の変更を反映）
2. `ffmpeg -version` で確認
3. それでも動作しない場合は、ffmpegのインストールパスを確認し、環境変数PATHに正しく追加されているか確認

### Chocolateyで権限エラーが出る

**原因**: 管理者権限で実行していない

**解決方法**:
- PowerShellを右クリック → 「管理者として実行」
- または「方法2: 手動インストール」を使用

### メモリ不足エラー

**原因**: 音声ファイルが大きすぎる、またはシステムメモリが不足

**解決方法**:
- [`main.py`](main.py:23)の `whisper.load_model("base")` を `whisper.load_model("tiny")` に変更
- 音声ファイルを短く分割して処理

## 初回実行時の注意

初回実行時、Whisperモデル（約140MB）が自動的にダウンロードされます。
インターネット接続が必要で、数分かかる場合があります。

## 次のステップ

セットアップが完了したら、[README.md](README.md)の「使い方」セクションを参照してください。
