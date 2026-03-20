import whisper
from pathlib import Path
import sys
import json
from datetime import datetime


def select_input_file(input_dir: Path) -> Path:
    """
    10_inputフォルダ内のファイルを表示し、ユーザーに選択させる
    
    Args:
        input_dir: 入力ファイルが格納されているディレクトリ
        
    Returns:
        選択されたファイルのPath
    """
    # 入力ディレクトリの存在確認
    if not input_dir.exists():
        print(f"エラー: 入力ディレクトリが見つかりません: {input_dir}")
        sys.exit(1)
    
    # ディレクトリ内のファイル一覧を取得（隠しファイルを除く）
    files = [f for f in input_dir.iterdir() if f.is_file() and not f.name.startswith('.')]
    
    if not files:
        print(f"エラー: {input_dir} にファイルが見つかりません")
        sys.exit(1)
    
    # ファイル一覧を表示
    print("\n" + "=" * 60)
    print("利用可能な音声ファイル:")
    print("=" * 60)
    for idx, file in enumerate(files, 1):
        file_size = file.stat().st_size / (1024 * 1024)  # MB単位
        print(f"{idx}. {file.name} ({file_size:.2f} MB)")
    print("=" * 60)
    
    # ユーザーに選択させる
    while True:
        try:
            choice = input(f"\n処理するファイルの番号を入力してください (1-{len(files)}): ").strip()
            choice_num = int(choice)
            if 1 <= choice_num <= len(files):
                selected_file = files[choice_num - 1]
                print(f"\n選択されたファイル: {selected_file.name}")
                return selected_file
            else:
                print(f"エラー: 1から{len(files)}の間の数字を入力してください")
        except ValueError:
            print("エラー: 有効な数字を入力してください")
        except KeyboardInterrupt:
            print("\n\n処理を中断しました")
            sys.exit(0)


def main():
    """
    OpenAI Whisperを使用して音声ファイルを文字起こしするプログラム
    """
    # ディレクトリの設定
    input_dir = Path("10_input")
    output_dir = Path("20_output")
    model_size = "large"
    # ["tiny", "base", "small", "medium", "large", "turbo"]
    
    try:
        # ユーザーに入力ファイルを選択させる
        input_file = select_input_file(input_dir)
        
        # 出力ファイル名を入力ファイル名から生成
        base_name = input_file.stem  # 拡張子を除いたファイル名
        output_file_txt = output_dir / f"{base_name}_{model_size}.txt"
        output_file_json = output_dir / f"{base_name}_{model_size}_segments.json"
        
        # 出力ディレクトリの作成（存在しない場合）
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # Whisperモデルの読み込み
        print(f"\nWhisper {model_size}モデルを読み込んでいます...")
        model = whisper.load_model(model_size)
        print("モデルの読み込みが完了しました。")
        
        # 音声ファイルの文字起こし
        print(f"\n文字起こしを開始します: {input_file.name}")
        
        # 処理開始時刻を記録・表示
        start_time = datetime.now()
        print(f"処理には時間がかかる場合があります。お待ちください... (開始時刻: {start_time.strftime('%Y-%m-%d %H:%M:%S')})")
        
        result = model.transcribe(str(input_file), language="ja", fp16=False)
        
        # 処理終了時刻を記録・処理時間を計算
        end_time = datetime.now()
        processing_time = (end_time - start_time).total_seconds()
        
        # 文字起こし結果の取得
        transcription_text = result["text"]
        detected_language = result.get("language", "不明")
        segments = result.get("segments", [])
        
        # テキスト結果をファイルに保存
        with open(output_file_txt, "w", encoding="utf-8") as f:
            f.write(transcription_text)
        
        # セグメント情報をJSONファイルに保存
        with open(output_file_json, "w", encoding="utf-8") as f:
            json.dump(segments, f, ensure_ascii=False, indent=2)
        
        # ファイルサイズを取得（MB単位）
        file_size_mb = input_file.stat().st_size / (1024 * 1024)
        
        # 処理時間を分と秒に変換
        minutes = int(processing_time // 60)
        seconds = processing_time % 60
        
        # 成功メッセージの表示
        print("\n" + "=" * 60)
        print("文字起こしが完了しました！")
        print(f"検出された言語: {detected_language}")
        print(f"テキスト出力ファイル: {output_file_txt}")
        print(f"セグメントJSONファイル: {output_file_json}")
        print(f"セグメント数: {len(segments)}")
        print("=" * 60)
        
        # 処理ログの出力
        print("\n" + "=" * 60)
        print("処理ログ:")
        print(f"  入力ファイル名: {input_file.name}")
        print(f"  ファイルサイズ: {file_size_mb:.2f} MB")
        print(f"  使用モデル: {model_size}")
        if minutes > 0:
            print(f"  処理時間: {minutes}分 {seconds:.2f}秒 (合計: {processing_time:.2f}秒)")
        else:
            print(f"  処理時間: {processing_time:.2f}秒")
        print("=" * 60)
        print(f"\n文字起こし結果のプレビュー:")
        print("-" * 60)
        # 最初の200文字を表示
        preview = transcription_text[:200] + ("..." if len(transcription_text) > 200 else "")
        print(preview)
        print("-" * 60)
        
    except FileNotFoundError as e:
        print(f"エラー: ファイルが見つかりません: {e}")
        sys.exit(1)
    except PermissionError as e:
        print(f"エラー: ファイルへのアクセス権限がありません: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"エラーが発生しました: {type(e).__name__}: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
