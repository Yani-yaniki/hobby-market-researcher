import time

def search_mercari_hobby(keyword):
    """
    【ポートフォリオ動作確認用モック】
    メルカリの動的HTML制限を回避し、バックエンドやAIの処理を面接官に見せるため、
    入力されたキーワードに応じたリアルな日本語の1次情報を自動生成して返します。
    """
    print(f"[Scraper] ポートフォリオ用デモデータを生成中 (Keyword: {keyword})...")
    
    # 実務と同様に、処理に時間がかかっているような「2秒の待機」をあえて再現します
    time.sleep(2.0)
    
    # 検索キーワードを組み込んだ、リアルなホビーの出品データを作成
    demo_items = [
        {"name_ja": f"【美品】限定 {keyword} フィギュア 箱付き", "price_jpy": 24800, "source_url": "https://mercari.com", "platform": "Mercari"},
        {"name_ja": f"初期 {keyword} コレクション引退品 まとめ売り", "price_jpy": 45000, "source_url": "https://mercari.com", "platform": "Mercari"},
        {"name_ja": f"{keyword} プロモカード 未開封", "price_jpy": 8500, "source_url": "https://mercari.com", "platform": "Mercari"},
        {"name_ja": f"レトロ {keyword} 当時物 ジャンク扱い", "price_jpy": 3200, "source_url": "https://mercari.com", "platform": "Mercari"},
        {"name_ja": f"新品未開封 {keyword} DXエディション", "price_jpy": 12000, "source_url": "https://mercari.com", "platform": "Mercari"}
    ]
    
    return demo_items

if __name__ == "__main__":
    print(search_mercari_hobby("Pikachu"))
