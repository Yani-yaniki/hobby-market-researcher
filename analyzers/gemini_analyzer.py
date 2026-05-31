import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

# .envファイルから環境変数（APIキー）を読み込む
load_dotenv()

def analyze_and_translate_data(japanese_item_list):
    """
    メルカリ等から取得した日本語の商品リストを受け取り、
    Gemini API（無料枠）を使って海外セラー向けの英語・ドル表記データに加工します。
    """
    # 1. APIクライアントの初期化（.envのGEMINI_API_KEYを自動適用）
    # 予算ゼロの制限をクリアするため、2026年現在も無料枠が提供されているGemini APIを使用します。
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key or api_key == "your_api_key_here":
        print("[Warning] Gemini APIキーが設定されていません。テスト用のダミーデータを返します。")
        return _get_dummy_analysis(japanese_item_list)
        
    client = genai.Client(api_key=api_key)
    
    # 2. 為替レートの設定（実務ではAPI等から自動取得しますが、今回はシンプルに1ドル=155円で計算）
    exchange_rate = 155.0
    
    # 3. AIに渡すためのデータを準備（不要な情報を削り、文字数を節約して無料枠の制限を回避）
    input_data = []
    for item in japanese_item_list:
        input_data.append({
            "name_ja": item["name_ja"],
            "price_jpy": item["price_jpy"]
        })
        
    # 4. AIへの明確な指示（プロンプト）の作成
    # 著作権法をクリアするため、「生データ」ではなく「完全に加工された統計・英語データ」として出力させます。
    prompt = f"""
    You are an expert market analyst specializing in Japanese Anime and Hobby goods for global e-commerce sellers.
    Analyze the following Japanese product data list and convert it into English data for global buyers.
    
    [Tasks]
    1. Translate "name_ja" into the correct English product name that global collectors use on eBay.
    2. Convert "price_jpy" to USD (assume 1 USD = {exchange_rate} JPY). Round to the nearest dollar.
    3. Analyze the high-demand potential and guess the global condition standard (New/Mint/Used).
    
    [Input Data]
    {json.dumps(input_data, ensure_ascii=False)}
    
    [Output Format]
    You MUST respond ONLY with a JSON array matching this schema:
    [
        {{
            "name_en": "Official English Product Name (e.g., Pokémon Card Mario Pikachu)",
            "price_usd": 250,
            "condition": "Mint / Used / New",
            "demand_status": "High / Medium / Low"
        }}
    ]
    """
    
    try:
        print("[AI Analyzer] Gemini APIを呼び出してデータを翻訳・加工中...")
        
        # 5. 無料枠で使える軽量・高速モデル（gemini-2.5-flashなど）を呼び出し
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
            # 出力形式をJSONに強制固定（プログラムで扱いやすくするプロの工夫）
            config=types.GenerateContentConfig(
                response_mime_type="application/json"
            )
        )
        
        # AIから返ってきたJSON文字列を、Pythonのリスト形式に変換
        analyzed_results = json.loads(response.text)
        
        # 6. 元のスクレイピングデータ（URLなど）と、AIの分析結果をドッキング
        for i, result in enumerate(analyzed_results):
            if i < len(japanese_item_list):
                result["source_url"] = japanese_item_list[i]["source_url"]
                result["platform"] = japanese_item_list[i]["platform"]
                
        return analyzed_results
        
    except Exception as e:
        print(f"[Error] Gemini API連携中にエラーが発生しました: {e}")
        return _get_dummy_analysis(japanese_item_list)

def _get_dummy_analysis(japanese_item_list):
    """APIキーがない場合やエラー時に動く、ポートフォリオ動作確認用のダミー処理"""
    dummy_results = []
    for item in japanese_item_list:
        dummy_results.append({
            "name_en": f"[Translated] {item['name_ja']} (Global Edition)",
            "price_usd": int(item["price_jpy"] / 155),
            "condition": "Used",
            "demand_status": "High",
            "source_url": item["source_url"],
            "platform": item["platform"]
        })
    return dummy_results

# テスト実行用のブロック
if __name__ == "__main__":
    test_data = [
        {"name_ja": "ポケモンカード マリオピカチュウ 未開封", "price_jpy": 45000, "source_url": "https://example.com", "platform": "Mercari"},
        {"name_ja": "ゲームボーイアドバンスSP リザードンエディション 本体", "price_jpy": 15000, "source_url": "https://example.com", "platform": "Mercari"}
    ]
    print("\n--- テスト結果 ---")
    results = analyze_and_translate_data(test_data)
    print(json.dumps(results, indent=2, ensure_ascii=False))
