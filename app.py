import streamlit as st
import pandas as pd
from datetime import datetime

# --- ページ設定 ---
st.set_page_config(
    page_title="Open Family モックアップ",
    layout="wide",
    page_icon="👨‍👩‍👧‍👦",
    initial_sidebar_state="collapsed"
)

# 状態管理のためのセッションステート初期化
if 'page' not in st.session_state:
    st.session_state.page = 'login'
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False

# st.session_state.user_id を初期化する
if 'user_id' not in st.session_state:
    # ユーザーが入力するまでは空の文字列として保持
    st.session_state.user_id = ''

# --- サンプルの投稿データ (閲覧画面用) ---
sample_data = [
    {
        "ID": 1,
        "フェーズ": "幼児期",
        "Title": "保活の現実（世田谷区）",
        "投稿日時": datetime(2025, 11, 5, 10, 30),
        "夫婦年齢": "夫35/妻33",
        "世帯年収": "1,000万円以上",
        "都道府県": "東京都", 
        "市町村": "世田谷区", 
        "サマリ": "世田谷区での保活は激戦区でした。夫婦フルタイム、加点ありでも二次募集まで持ち越しに…詳細は投稿内容へ。",
        "内容": "具体的な点数や、二次募集で利用した裏技（認可外の利用）について記載しています。"
    },
    {
        "ID": 2,
        "フェーズ": "妊娠期",
        "Title": "無痛分娩費用（都内人気病院）",
        "投稿日時": datetime(2025, 11, 4, 15, 00),
        "夫婦年齢": "夫28/妻27",
        "世帯年収": "600万円~800万円未満",
        "都道府県": "神奈川県",
        "市町村": "横浜市", 
        "サマリ": "つわりがひどく、無痛分娩を選択。費用はトータルで90万円ほどでした。病院評価は満足度★5です。",
        "内容": "費用の内訳、病院の食事や病室の評価などを詳しく書いています。"
    },
    {
        "ID": 3,
        "フェーズ": "妊活期",
        "Title": "体外受精（1回目）の総額",
        "投稿日時": datetime(2025, 11, 3, 22, 10),
        "夫婦年齢": "夫38/妻36",
        "世帯年収": "1,000万円以上",
        "都道府県": "千葉県",
        "市町村": "千葉市", 
        "サマリ": "初めての体外受精で約80万円の出費。助成金申請についても書いています。",
        "内容": "採卵・移植・薬代の内訳と、通院頻度について詳しく書いています。"
    }
]

# --- 閲覧画面3枚のカード表示用ダミーデータ ---
comparison_data = [
    {
        "Title": "保活事情",
        "フェーズ": "幼児期（保活）",
        "夫婦年齢": "夫37/妻35",
        "世帯年収": "800万円~1,000万円未満",
        "都道府県": "神奈川県",
        "市町村": "横浜市",
        "サマリ": "都心近郊エリアの保活平均。夫婦フルタイムでも二次まで持ち越すケースが30%。"
    },
    {
        "Title": "地方都市の育休事例",
        "フェーズ": "乳児期（育休）",
        "夫婦年齢": "夫32/妻30",
        "世帯年収": "600万円~800万円未満",
        "都道府県": "福岡県",
        "市町村": "福岡市",
        "サマリ": "地方都市での育休復帰状況の事例。待機児童問題は軽微だが、職種による格差が大きい。"
    },
    {
        "Title": "学習塾費用の実情",
        "フェーズ": "学童期（教育）",
        "夫婦年齢": "夫45/妻43",
        "世帯年収": "1,000万円以上",
        "都道府県": "東京都",
        "市町村": "港区",
        "サマリ": "教育費用の使い方と私立小学校の選択。教育への投資額が年間400万円を超える事例。"
    }
]

# --- 画面遷移関数 ---
def navigate_to(page_name):
    st.session_state.page = page_name

# --- 1. ログイン画面 ---
def login_page():
    st.title("👨‍👩‍👧‍👦 Open Family")
    st.subheader("みんなの子育て事情をチェック！")

    st.text_input("ユーザーID", key="user_id", help="任意のIDを入力してください")
    st.text_input("パスワード", type="password", key="password", help="任意のパスワードを入力してください")

    if st.button("ログイン"):
        # 簡易的なログイン処理 (今回はID/PASSのチェックは省略)
        st.session_state.logged_in = True
        navigate_to('main_select')
        st.rerun()

# --- 2. 投稿・閲覧選択画面 ---
def main_select_page():
    st.title("メインメニュー")
    st.subheader(f"ようこそ、{st.session_state.user_id}さん")
    st.markdown("---")

    col1, col2 = st.columns(2)

    with col1:
        st.header("📖 閲覧する")
        st.markdown("みんなのリアルな状況を見て、自分の見通しを立てましょう")
        if st.button("閲覧画面へ進む", use_container_width=True, type="secondary"):
            navigate_to('view')
            st.rerun()

    with col2:
        st.header("🖊️ 投稿する")
        st.markdown("自分の経験をみんなにGiveしましょう")
        if st.button("投稿画面へ進む", use_container_width=True, type="secondary"):
            navigate_to('post')
            st.rerun()



# --- 3. 投稿画面 ---
def post_page():
    st.title("🖊️ 投稿")
    st.button("メインメニューへ戻る", on_click=navigate_to, args=('main_select',))
    st.markdown("---")

    st.subheader("投稿内容を入力してください")

    # 5つのタブを設定
    tab_names = ["妊活期", "妊娠期", "乳児期", "幼児期", "学校期"]
    tabs = st.tabs(tab_names)

    # 各タブのコンテンツ
    for i, tab in enumerate(tabs):
        with tab:
            st.subheader(f"{tab_names[i]} の情報を入力")
            
            # --- 【デフォルト設定項目】 ---
            
            # 夫婦年齢（選択or入力）
            col_age_1, col_age_2 = st.columns(2)
            with col_age_1:
                st.number_input("夫年齢", min_value=18, max_value=100, key=f"age_husband_{i}", help="投稿時点の年齢を入力してください")
            with col_age_2:
                st.number_input("妻年齢", min_value=18, max_value=100, key=f"age_wife_{i}", help="投稿時点の年齢を入力してください")

            # 居住地（入力）
            col_loc_1, col_loc_2 = st.columns(2)
            with col_loc_1:
                st.text_input("居住地（都道府県名）", key=f"pref_{i}")
            with col_loc_2:
                st.text_input("居住地（市町村名）", key=f"city_{i}")
                
            # 世帯年収（選択）
            st.selectbox(
                "世帯年収",
                ["選択してください", "~400万円未満", "400万円~600万円未満", "600万円~800万円未満", "800万円~1,000万円未満", "1,000万円以上"],
                key=f"income_{i}",
                help="手取りではなく額面での総額を選択してください"
            )

            st.markdown("---")

            # タイトルとサマリ
            st.text_input("投稿タイトル", key=f"title_{i}")
            st.text_area("サマリ（概要）", key=f"summary_{i}", height=100)
            
            st.markdown("---")

            st.button("この内容で投稿を確定", key=f"submit_{i}", use_container_width=True)

# --- 4. 閲覧画面 ---
def view_page():
    st.title("📖 閲覧")
    st.button("メインメニューへ戻る", on_click=navigate_to, args=('main_select',))
    st.markdown("---")

    st.subheader("直近の投稿")

    # タイムライン（直近3投稿のサマリ）
    for i, post in enumerate(sample_data):
        with st.container(border=True):
            # 無料閲覧できるのは最新の1つ目のみ
            if i == 0:
                st.success("無料閲覧枠")
            else:
                st.warning("投稿内容を閲覧するには、ご自身が投稿するか、月額980円のサブスクリプションが必要です。")

            st.markdown(f"**[{post['フェーズ']}] {post['Title']}**") 
            st.markdown(f"**投稿日時:** {post['投稿日時'].strftime('%Y/%m/%d %H:%M')}")

            # 投稿内容を見れる枠（内容は次回以降に設定）
            if i == 0 or st.session_state.get('user_has_posted') or st.session_state.get('user_is_premium'):
                # 投稿者情報（ペルソナ情報）
                st.markdown(f"**夫婦情報:** 夫婦年齢 {post['夫婦年齢']} / 世帯年収 {post['世帯年収']}")
                st.markdown(f"**居住地:** {post['都道府県']} {post['市町村']}") 
                st.markdown(f"**概要:** {post['サマリ']}")
                if st.button(f"内容を見る ➡️", key=f"view_content_{post['ID']}"):
                    st.session_state.selected_post = post['ID']
                    st.session_state.post_content = post['内容']
            else:
                st.info("投稿/課金後に表示されます")
                st.button("投稿する / 課金する", key=f"gated_access_{post['ID']}")

    st.markdown("---")

# サマリとしてカードを表示（クリックで詳細遷移は未実装）
    st.subheader("過去の投稿")
    
    # 3つのカラム（カード）を作成
    col1, col2, col3 = st.columns(3)

    # comparison_data から3つのカードを直接生成
    for i, data in enumerate(comparison_data):
        # どのカラムに表示するかを決定
        current_col = [col1, col2, col3][i % 3]
        
        with current_col:
            
            # カードに表示する共通コンテンツを作成
            card_content = f"""
            **👨‍👩‍👧 夫婦情報**
            - 夫婦年齢: {data['夫婦年齢']}
            - 世帯年収: {data['世帯年収']}
            
            **🏡 居住地**
            - {data['都道府県']} {data['市町村']}
            
            **📝 タイトル**
            - {data['Title']}
            """
            st.markdown(card_content)


# --- メインルーティング ---
if __name__ == "__main__":
    if not st.session_state.logged_in:
        login_page()
    elif st.session_state.page == 'main_select':
        main_select_page()
    elif st.session_state.page == 'post':
        post_page()
    elif st.session_state.page == 'view':
        view_page()