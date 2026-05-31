import streamlit as st
from scrapers.mercari_scraper import search_mercari_hobby
from scrapers.yahoo_auction_scraper import search_yahoo_auction
from scrapers.ebay_scraper import search_ebay_global_market
from scrapers.amazon_scraper import search_amazon_price_gap # 👈 Amazonをインポート

# ==============================================================================
# 1. Webページの基本設定
# ==============================================================================
st.set_page_config(
    page_title="Ultimate Cross-Border Market Researcher",
    page_icon="👑",
    layout="wide"
)

st.title("👑 Ultimate Cross-Border Market Researcher")
st.caption("Powered by Python & Gemini AI | The Definitive Edition of Freelance Portfolio")
st.markdown("""
This is an all-in-one marketing dashboard for global e-commerce sellers. 
It aggregates data from **Flea Markets (Mercari, Yahoo! Auction)**, **Global Marketplace (eBay)**, 
and automatically analyzes **Amazon Arbitrage Price Gaps (Japan vs United States)**.
""")

st.write("---")

# ==============================================================================
# 2. 状態管理（セッション状態）の初期化
# ==============================================================================
if "domestic_results" not in st.session_state:
    st.session_state["domestic_results"] = None
if "ebay_results" not in st.session_state:
    st.session_state["ebay_results"] = None
if "amazon_results" not in st.session_state:
    st.session_state["amazon_results"] = None
if "searched" not in st.session_state:
    st.session_state["searched"] = False

# ==============================================================================
# 3. 操作パネル（サイドバー）
# ==============================================================================
st.sidebar.header("🔍 Search Settings")
search_keyword = st.sidebar.text_input(
    "Enter Product Keyword (e.g., Pikachu, Walkman, Seiko)", 
    value="Pikachu"
)
start_button = st.sidebar.button("Run Global Analysis")

# ==============================================================================
# 4. バックエンド処理の実行（全4ソース合流 ＆ AI加工）
# ==============================================================================
if start_button:
    if not search_keyword:
        st.sidebar.error("Please enter a keyword!")
    else:
        with st.spinner(f"Scraping and analyzing all global platforms... Please wait."):
            from analyzers.gemini_analyzer import analyze_and_translate_data
            
            # ① フリマ・オークション系データの取得とAI加工
            mercari_data = search_mercari_hobby(search_keyword)
            yahoo_data = search_yahoo_auction(search_keyword)
            combined_domestic_raw = mercari_data + yahoo_data
            if combined_domestic_raw:
                st.session_state["domestic_results"] = analyze_and_translate_data(combined_domestic_raw)
            else:
                st.session_state["domestic_results"] = None
                
            # ② eBay世界相場データの取得
            st.session_state["ebay_results"] = search_ebay_global_market(search_keyword)
            
            # ③ Amazon日米価格差データの取得
            st.session_state["amazon_results"] = search_amazon_price_gap(search_keyword)
            
            st.session_state["searched"] = True
            
        # 画面のバグを防ぐための強制リフレッシュ
        st.rerun()

# ==============================================================================
# 5. フロントエンド画面への描画（3つのタブでプロ仕様のダッシュボード化）
# ==============================================================================
if st.session_state["searched"]:
    domestic_res = st.session_state["domestic_results"]
    ebay_res = st.session_state["ebay_results"]
    amazon_res = st.session_state["amazon_results"]
    
    # 3つのタブを作成
    tab1, tab2, tab3 = st.tabs([
        "🇯🇵 C2C Supply (メルカリ/ヤフオク)", 
        "🇺🇸 eBay Market (世界相場)", 
        "📦 Amazon Price Gap (日米アマゾン比較)"
    ])
    
    # 【タブ1】日本のフリマ仕入れリスト
    with tab1:
        if domestic_res is None:
            st.warning("No domestic items found.")
        else:
            st.success(f"Found {len(domestic_res)} potential supply items from Japanese Flea Markets!")
            st.dataframe(
                domestic_res,
                column_config={
                    "name_en": "English Product Name",
                    "price_usd": st.column_config.NumberColumn("Japan Price (USD)", format="$%d"),
                    "condition": "Condition",
                    "demand_status": "Demand",
                    "source_url": st.column_config.LinkColumn("Source URL"),
                    "platform": "Platform"
                },
                hide_index=True, use_container_width=True
            )
            
    # 【タブ2】eBayの世界相場リスト
    with tab2:
        if not ebay_res:
            st.warning("No eBay items found.")
        else:
            st.info(f"Showing current active listings on eBay for market price research.")
            st.dataframe(
                ebay_res,
                column_config={
                    "name_en": "eBay Listing Title",
                    "price_usd": st.column_config.NumberColumn("Global Price (USD)", format="$%d"),
                    "platform": "Platform"
                },
                hide_index=True, use_container_width=True
            )
            
    # 🔥【タブ3】新設：Amazon日米価格差・自動計算ボード
    with tab3:
        if not amazon_res:
            st.warning("No Amazon data found.")
        else:
            # 利益が最も高い商品をトップに表示させるための案内
            st.success("ASIN matching completed! High-profit items are listed below.")
            st.dataframe(
                amazon_res,
                column_config={
                    "asin": "ASIN Code",
                    "name_en": "Product Name (Global Standard)",
                    "japan_price_jpy": st.column_config.NumberColumn("Amazon.co.jp (¥)", format="¥%d"),
                    "japan_price_usd": st.column_config.NumberColumn("Japan Price ($)", format="$%d"),
                    "us_price_usd": st.column_config.NumberColumn("Amazon.com ($)", format="$%d"),
                    "price_gap_usd": st.column_config.NumberColumn("🔥 Potential Profit (価格差)", format="+$%d"),
                    "url_jp": st.column_config.LinkColumn("Amazon JP Link"),
                    "url_us": st.column_config.LinkColumn("Amazon US Link"),
                    "platform": "Type"
                },
                hide_index=True, use_container_width=True
            )
else:
    st.info("👈 Please enter a keyword in the sidebar and click the **'Run Global Analysis'** button.")
