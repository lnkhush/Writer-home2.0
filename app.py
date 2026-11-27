import streamlit as st
import json
import os

st.set_page_config(page_title="文案灵感管理器", layout="wide")
st.title("文案灵感管理器")

# 保存文件路径
SAVE_FILE = "ideas.json"

# 读取本地保存的灵感
def load_ideas():
    if os.path.exists(SAVE_FILE):
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return []

# 保存灵感到文件
def save_ideas(data):
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# 初始化
if "ideas" not in st.session_state:
    st.session_state.ideas = load_ideas()

# 新增灵感
with st.form("add_idea"):
    content = st.text_area("写下你的灵感句子：")
    tag = st.text_input("标签（多个标签用逗号隔开）")
    submit = st.form_submit_button("保存灵感✨")
    if submit and content.strip():
        st.session_state.ideas.append({"text": content, "tag": tag})
        save_ideas(st.session_state.ideas)
        st.success("灵感已存入库！")

# 搜索筛选
search_key = st.text_input("按标签/内容搜索灵感：")
st.subheader("我的灵感库")

show_list = []
for item in st.session_state.ideas:
    if search_key.lower() in item["text"].lower() or search_key.lower() in item["tag"].lower():
        show_list.append(item)

if show_list:
    for idx, item in enumerate(show_list):
        st.markdown(f"**{idx+1}.** {item['text']}")
        st.caption(f"标签：{item['tag']}")
        # 删除按钮
        if st.button(f"删除 {idx+1}", key=f"del_{idx}"):
            st.session_state.ideas.remove(item)
            save_ideas(st.session_state.ideas)
            st.rerun()
        st.divider()
else:
    st.info("暂无匹配灵感，去写下新句子吧")

# 导出全部灵感
if st.session_state.ideas:
    json_str = json.dumps(st.session_state.ideas, ensure_ascii=False, indent=2)
    st.download_button("导出全部灵感（JSON备份）", data=json_str, file_name="my_inspiration.json")
