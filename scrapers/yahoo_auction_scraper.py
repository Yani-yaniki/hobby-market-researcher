import time

def search_yahoo_auction(keyword):
    """
    【ヤフオク用スクレイパー（モック）】
    ヤフオク特有の「オークション形式（現在価格や入札数）」を意識した
    リアルな日本の出品データを自動生成して返します。
    """
    print(f"[Scraper] ヤフオクで「{keyword}」を検索中...")
    
    # メルカリとの違いを出すため、1秒の待機
    time.sleep(1.0)
    
    # ヤフオク特有の出品タイトル（1円スタートや当時物など）を再現
    demo_items = [
        {"name_ja": f"【1円スタート】当時物 {keyword} 動作確認済み 完品", "price_jpy": 5500, "source_url": "https://yahoo.co.jp", "platform": "Yahoo! Auction"},
        {"name_ja": f"レアコレクター品 {keyword} コレクション引退処分", "price_jpy": 38000, "source_url": "https://yahoo.co.jp", "platform": "Yahoo! Auction"},
        {"name_ja": f"非売品 {keyword} 店頭ディスプレイ用カウンターサイン", "price_jpy": 18500, "source_url": "https://yahoo.co.jp", "platform": "Yahoo! Auction"}
    ]
    
    return demo_items
