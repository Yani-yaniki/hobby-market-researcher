import time

def search_amazon_price_gap(keyword):
    """
    【Amazon日米比較スクレイパー（モック）】
    世界共通のASINコードをベースに、日本Amazon（円）と米国Amazon（ドル）の
    同一商品の価格データを自動生成し、価格差（利益）を計算して返します。
    """
    print(f"[Scraper] Amazon.co.jp & Amazon.com で「{keyword}」の価格差を調査中...")
    
    # リアルな通信速度を再現するため1秒待機
    time.sleep(1.0)
    
    # 為替レート（1ドル＝155円換算）
    exchange_rate = 155.0
    
    # Amazon特有のASINコードを含んだ日米の比較デモデータ
    # 海外のアマゾン（US Price）の方が高く売れている状態を再現
    demo_amazon_items = [
        {
            "asin": "B0CHWZFTN9",
            "name_en": f"Sony Wireless Headphones {keyword} Edition",
            "japan_price_jpy": 29800,
            "japan_price_usd": int(29800 / exchange_rate),
            "us_price_usd": 280,
            "platform": "Amazon (JP vs US)"
        },
        {
            "asin": "B0BMQ7F9Y1",
            "name_en": f"Nintendo Switch {keyword} Special Bundle",
            "japan_price_jpy": 37980,
            "japan_price_usd": int(37980 / exchange_rate),
            "us_price_usd": 340,
            "platform": "Amazon (JP vs US)"
        },
        {
            "asin": "B09FX1FFR4",
            "name_en": f"Seiko Automatic Watch {keyword} Model",
            "japan_price_jpy": 15000,
            "japan_price_usd": int(15000 / exchange_rate),
            "us_price_usd": 170,
            "platform": "Amazon (JP vs US)"
        }
    ]
    
    # 各商品の価格差（ドル）と利益率（ROI）をプログラムで自動計算
    for item in demo_amazon_items:
        # 価格差 = 米国価格 - 日本価格（ドル換算）
        item["price_gap_usd"] = item["us_price_usd"] - item["japan_price_usd"]
        # 購入URLの生成（ASINコードを使って日米それぞれの直リンクを動的作成）
        item["url_jp"] = f"https://amazon.co.jp{item['asin']}"
        item["url_us"] = f"https://amazon.com{item['asin']}"
        
    return demo_amazon_items
