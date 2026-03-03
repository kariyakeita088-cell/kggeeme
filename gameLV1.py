import streamlit as st
import pandas as pd

# --- 初期設定 ---
ADMIN_PASS = "3204649"

# セッション状態の初期化（簡易データベースの代わり）
if "users" not in st.session_state:
    st.session_state.users = {} # {id: pass}
if "sites" not in st.session_state:
    st.session_state.sites = {
        "ClassroomEvent": "https://sites.google.com/classroom.events/view/home",
        "UnblockGames": "https://sites.google.com/site/thegamecompilation/home",
        "bestgooglesite": "https://bestofgooglesites.com/",
        "game67": "https://sites.google.com/view/unblockedgame67/",
        "gameGalaxy": "https://sites.google.com/view/unblockedgame/home",
        "html5game": "https://sites.google.com/view/html5gamesunblocked/home",
        "games6X": "https://sites.google.com/site/unblockedgames6x/",
        "gameWTF": "https://sites.google.com/site/unblockedwtf",
        "Classroom66": "https://sites.google.com/view/classroom66"
    }
if "rules" not in st.session_state:
    st.session_state.rules = ["チクらない", "バレない"]
if "reports" not in st.session_state:
    st.session_state.reports = []
if "logs" not in st.session_state:
    st.session_state.logs = {}

# --- サイドバーメニュー ---
menu = st.sidebar.selectbox("メニュー", ["ログイン", "新規ユーザー登録", "管理者画面"])

# --- 1. 新規ユーザー登録 ---
if menu == "新規ユーザー登録":
    st.header("👤 新規ユーザー登録")
    admin_check = st.text_input("管理者パスワードを入力", type="password")
    
    if admin_check == ADMIN_PASS:
        new_id = st.text_input("希望ID (アルファベット2文字以上)")
        new_pw = st.text_input("希望PASS (数字4文字以上)", type="password")
        
        if st.button("登録"):
            if len(new_id) >= 2 and new_id.isalpha() and len(new_pw) >= 4 and new_pw.isdigit():
                st.session_state.users[new_id] = new_pw
                st.session_state.logs[new_id] = 0
                st.success(f"ユーザー {new_id} を登録しました！")
            else:
                st.error("IDまたはPASSの条件を満たしていません。")
    elif admin_check != "":
        st.error("管理者パスワードが違います。")

# --- 2. ログイン（利用者画面） ---
elif menu == "ログイン":
    st.header("🔑 ログイン")
    login_id = st.text_input("ID")
    login_pw = st.text_input("PASS", type="password")
    
    if st.button("ログイン"):
        if login_id in st.session_state.users and st.session_state.users[login_id] == login_pw:
            st.session_state["logged_in_user"] = login_id
            st.session_state.logs[login_id] += 1
            st.success(f"ログイン成功！")
        else:
            st.error("IDまたはPASSが正しくありません。")

    if "logged_in_user" in st.session_state:
        st.divider()
        st.subheader(f"ようこそ {st.session_state['logged_in_user']} さん")
        
        st.info("💡 ルール: " + " / ".join(st.session_state.rules))
        
        st.write("### 🎮 サイトリンク")
        cols = st.columns(2)
        for i, (name, url) in enumerate(st.session_state.sites.items()):
            cols[i % 2].link_button(name, url, use_container_width=True)
            
        st.divider()
        report = st.text_area("エラー・バグ報告")
        if st.button("報告を送信"):
            st.session_state.reports.append(f"{st.session_state['logged_in_user']}: {report}")
            st.toast("報告を受け付けました。")

# --- 3. 管理者画面 ---
elif menu == "管理者画面":
    st.header("🛠 管理者専用設定")
    admin_auth = st.text_input("管理者パスワード", type="password")
    
    if admin_auth == ADMIN_PASS:
        tab1, tab2, tab3 = st.tabs(["ユーザー管理", "サイト・ルール編集", "バグ報告確認"])
        
        with tab1:
            st.write("### 登録ユーザー一覧")
            df = pd.DataFrame([
                {"ID": k, "PASS": v, "アクセス回数": st.session_state.logs.get(k, 0)} 
                for k, v in st.session_state.users.items()
            ])
            st.table(df)
            
            del_id = st.selectbox("削除するIDを選択", list(st.session_state.users.keys()))
            if st.button("選択したIDを削除"):
                del st.session_state.users[del_id]
                st.rerun()

        with tab2:
            st.write("### サイトURLの管理")
            new_site_name = st.text_input("サイト名")
            new_site_url = st.text_input("URL")
            if st.button("追加・更新"):
                st.session_state.sites[new_site_name] = new_site_url
                st.rerun()
            
            st.write("### ルールの変更")
            new_rule = st.text_input("新しいルールを追加")
            if st.button("ルール追加"):
                st.session_state.rules.append(new_rule)
                st.rerun()

        with tab3:
            st.write("### 届いている報告")
            for r in st.session_state.reports:
                st.warning(r)
