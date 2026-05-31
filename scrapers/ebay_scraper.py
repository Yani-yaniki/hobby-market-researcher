import time

def search_ebay_global_market(keyword_en):
    """
    【eBay用スクレイパー（モック）】
    海外セラーが実際にeBayで販売している「世界相場のドル価格」を自動生成して返します。
    国内サイト（円）との差別化のため、最初から「ドル（USD）」のデータ構造にします。
    """
    print(f"[Scraper] eBayで世界相場（{keyword_en}）を検索中...")
    
    # リアルな処理速度を再現するため1秒待機
    time.sleep(1.0)
    
    # eBay特有の英語の出品タイトルや、日本より高値のドル価格を自動生成
    demo_ebay_items = [
        {"name_en": f"Rare! {keyword_en} Japan Limited Edition Mint", "price_usd": 350, "platform": "eBay"},
        {"name_en": f"Vintage {keyword_en} From Japan Excellent+5", "price_usd": 120, "platform": "eBay"},
        {"name_en": f"Lot of {keyword_en} Japan Import Bulk Sale", "price_usd": 190, "platform": "eBay"}
    ]
    
    return demo_ebay_items
