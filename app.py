import streamlit as st
from agents.react_agent import get_agent_executor
from langchain_core.callbacks import BaseCallbackHandler

# ─────────────────────────────────────────────────────────────────────────────
# Page Config
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="ReAct Agent",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────────────────────────────────────
# Custom CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Base ── */
.stApp {
    background: #08080F;
    font-family: 'Inter', sans-serif;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: #0D0D18 !important;
    border-right: 1px solid #1A1A2E !important;
}
[data-testid="stSidebar"] > div:first-child {
    padding-top: 1.5rem;
}

/* ── Sidebar label ── */
.sidebar-label {
    font-size: 0.65rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #44445A;
    padding-bottom: 10px;
    border-bottom: 1px solid #1A1A2E;
    margin-bottom: 12px;
    font-family: 'Inter', sans-serif;
}

/* ── Tool card ── */
.tool-card {
    display: flex;
    align-items: center;
    gap: 10px;
    background: #11111C;
    border: 1px solid #1E1E32;
    border-radius: 10px;
    padding: 10px 13px;
    margin-bottom: 7px;
    cursor: default;
}
.tool-icon { font-size: 1.05rem; line-height: 1; }
.tool-name  { font-size: 0.8rem; font-weight: 500; color: #C0C0D8; font-family: 'Inter', sans-serif; }
.tool-desc  { font-size: 0.7rem; color: #44445A; font-family: 'Inter', sans-serif; margin-top: 1px; }

/* ── Status pill ── */
.status-pill {
    display: inline-flex;
    align-items: center;
    gap: 7px;
    background: #0C1A15;
    border: 1px solid #163325;
    border-radius: 20px;
    padding: 5px 12px;
    font-size: 0.72rem;
    color: #34D399;
    font-family: 'Inter', sans-serif;
    margin-top: 14px;
    margin-bottom: 4px;
}
.status-dot {
    width: 7px; height: 7px;
    border-radius: 50%;
    background: #34D399;
    animation: pulse 2.2s ease-in-out infinite;
}
@keyframes pulse {
    0%, 100% { opacity: 1; box-shadow: 0 0 5px #34D399; }
    50%       { opacity: 0.3; box-shadow: none; }
}

/* ── Stat cards ── */
.stat-row  { display: flex; gap: 8px; margin-top: 16px; }
.stat-card {
    flex: 1;
    background: #11111C;
    border: 1px solid #1E1E32;
    border-radius: 9px;
    padding: 10px 8px;
    text-align: center;
}
.stat-value {
    font-size: 1.5rem; font-weight: 600;
    color: #7C6CFF; font-family: 'Inter', sans-serif;
}
.stat-label {
    font-size: 0.62rem; color: #44445A;
    text-transform: uppercase; letter-spacing: 0.1em;
    font-family: 'Inter', sans-serif; margin-top: 2px;
}

/* ── Main header ── */
.agent-header {
    display: flex; align-items: center; gap: 14px; margin-bottom: 4px;
}
.agent-header-text h1 {
    margin: 0; font-size: 1.45rem;
    color: #E0E0F0; font-family: 'Inter', sans-serif !important;
    font-weight: 600 !important; letter-spacing: -0.3px;
}
.agent-header-text p {
    margin: 0; font-size: 0.75rem; color: #44445A; font-family: 'Inter', sans-serif;
}
.divider { border: none; border-top: 1px solid #1A1A2E; margin: 14px 0 20px 0; }

/* ── Welcome screen ── */
.welcome-wrap {
    text-align: center; padding: 50px 20px 30px; color: #44445A;
}
.welcome-emoji { font-size: 2.8rem; margin-bottom: 10px; }
.welcome-title { font-size: 0.95rem; color: #7070A0; margin-bottom: 6px; font-family: 'Inter', sans-serif; }
.welcome-sub   { font-size: 0.8rem; color: #44445A; font-family: 'Inter', sans-serif; }

/* ── Chat messages ── */
[data-testid="stChatMessageContent"] p {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    line-height: 1.65 !important;
    color: #D4D4E8 !important;
}

/* ── Reasoning expander ── */
[data-testid="stExpanderHeader"] {
    background: #0D0D18 !important;
    border: 1px solid #1A1A2E !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.83rem !important;
    color: #8080A8 !important;
}
[data-testid="stExpanderDetails"] {
    background: #0A0A14 !important;
    border: 1px solid #1A1A2E !important;
    border-top: none !important;
    border-radius: 0 0 10px 10px !important;
    padding: 12px !important;
}
[data-testid="stExpanderDetails"] pre {
    background: #07070F !important;
    border: 1px solid #1A1A2E !important;
    border-radius: 6px !important;
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.76rem !important;
    padding: 10px 12px !important;
}
[data-testid="stExpanderDetails"] code {
    font-family: 'JetBrains Mono', monospace !important;
    font-size: 0.76rem !important;
}

/* ── Step badge inside reasoning ── */
.step-badge {
    display: inline-block;
    background: #14142A;
    border: 1px solid #2A2A60;
    border-radius: 5px;
    padding: 2px 8px;
    font-size: 0.68rem;
    color: #6868C0;
    font-family: 'JetBrains Mono', monospace;
    letter-spacing: 0.06em;
    margin-bottom: 4px;
}

/* ── Chat input ── */
[data-testid="stChatInput"] {
    border-color: #1E1E32 !important;
    border-radius: 12px !important;
    background: #0D0D18 !important;
}
[data-testid="stChatInput"] textarea {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important;
    color: #D4D4E8 !important;
    background: transparent !important;
}

/* ── Sidebar buttons ── */
[data-testid="stSidebar"] .stButton button {
    background: transparent !important;
    border: 1px solid #1E1E32 !important;
    color: #66668A !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.78rem !important;
    transition: border-color 0.2s, color 0.2s !important;
}
[data-testid="stSidebar"] .stButton button:hover {
    border-color: #4444A0 !important;
    color: #A0A0D0 !important;
    background: #11111C !important;
}

/* ── Success box ── */
.stAlert[data-baseweb="notification"] {
    font-family: 'Inter', sans-serif !important;
    font-size: 0.8rem !important;
    border-radius: 8px !important;
}

/* ── Processing banner ── */
.processing-banner {
    display: flex; align-items: center; gap: 8px;
    background: #0E0E1E; border: 1px solid #2A2A50;
    border-radius: 10px; padding: 10px 14px;
    font-size: 0.82rem; color: #8080C0;
    font-family: 'Inter', sans-serif; margin-top: 8px;
}
.spinner-dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: #7C6CFF; display: inline-block;
    animation: spin-fade 1.2s ease-in-out infinite;
}
@keyframes spin-fade {
    0%, 100% { opacity: 0.2; transform: scale(0.8); }
    50%       { opacity: 1;   transform: scale(1.1); }
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# Session State — initialise once
# ─────────────────────────────────────────────────────────────────────────────
if "agent_executor" not in st.session_state:
    st.session_state.agent_executor = get_agent_executor()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "is_processing" not in st.session_state:
    st.session_state.is_processing = False

if "turn_count" not in st.session_state:
    st.session_state.turn_count = 0

if "tool_calls_total" not in st.session_state:
    st.session_state.tool_calls_total = 0

# ─────────────────────────────────────────────────────────────────────────────
# Callback — streams reasoning into expander live
# ─────────────────────────────────────────────────────────────────────────────
class StreamlitAgentCallbackHandler(BaseCallbackHandler):
    def __init__(self, container):
        self.container = container
        self.logs = ""
        self.step = 0

    def on_agent_action(self, action, **kwargs):
        self.step += 1
        self.logs += (
            f'<div class="step-badge">STEP {self.step}</div>\n\n'
            f"**🤔 Thought & Action**\n```\n{action.log.strip()}\n```\n\n"
        )
        self.container.markdown(self.logs, unsafe_allow_html=True)

    def on_tool_end(self, output, **kwargs):
        st.session_state.tool_calls_total += 1
        preview = str(output)[:600] + ("…" if len(str(output)) > 600 else "")
        self.logs += f"**🔧 Observation**\n```text\n{preview}\n```\n\n---\n\n"
        self.container.markdown(self.logs, unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────────────────────
TOOLS = [
    ("🧮", "Calculator",  "Math expressions & equations"),
    ("📖", "Dictionary",  "Word definitions & synonyms"),
    ("📚", "Wikipedia",   "General knowledge lookup"),
    ("📄", "Arxiv",       "Research papers & preprints"),
    ("📅", "Date & Time", "Current date and time"),
]

with st.sidebar:

    # Tools list
    st.markdown('<div class="sidebar-label">Available Tools</div>', unsafe_allow_html=True)
    for icon, name, desc in TOOLS:
        st.markdown(f"""
        <div class="tool-card">
            <div class="tool-icon">{icon}</div>
            <div>
                <div class="tool-name">{name}</div>
                <div class="tool-desc">{desc}</div>
            </div>
        </div>""", unsafe_allow_html=True)

    # Agent status
    status_text = "Processing…" if st.session_state.is_processing else "Agent Online"
    status_color = "#F59E0B" if st.session_state.is_processing else "#34D399"
    dot_bg = status_color
    st.markdown(f"""
    <div class="status-pill" style="color:{status_color};border-color:{dot_bg}22;background:{dot_bg}10;">
        <div class="status-dot" style="background:{dot_bg};"></div>
        {status_text}
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Session stats
    st.markdown('<div class="sidebar-label">Session</div>', unsafe_allow_html=True)
    st.markdown(f"""
    <div class="stat-row">
        <div class="stat-card">
            <div class="stat-value">{st.session_state.turn_count}</div>
            <div class="stat-label">Turns</div>
        </div>
        <div class="stat-card">
            <div class="stat-value">{st.session_state.tool_calls_total}</div>
            <div class="stat-label">Tool Calls</div>
        </div>
    </div>""", unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # Clear chat
    if st.button("🗑  Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.turn_count = 0
        st.session_state.tool_calls_total = 0
        st.session_state.is_processing = False
        st.rerun()

# ─────────────────────────────────────────────────────────────────────────────
# Main — Header
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="agent-header">
    <span style="font-size:2rem;">🤖</span>
    <div class="agent-header-text">
        <h1>ReAct Agent</h1>
        <p>Groq LLaMA 3.1 · LangChain · Multi-Tool</p>
    </div>
</div>
<hr class="divider">
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────────────────────────────────────
# Main — Message history
# ─────────────────────────────────────────────────────────────────────────────
if not st.session_state.messages:
    st.markdown("""
    <div class="welcome-wrap">
        <div class="welcome-emoji">🤖</div>
        <div class="welcome-title">Ready to reason</div>
        <div class="welcome-sub">
            Ask anything — I'll choose the right tool, show every reasoning step,<br>
            and give you a clean final answer.
        </div>
    </div>""", unsafe_allow_html=True)
else:
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

# ─────────────────────────────────────────────────────────────────────────────
# Main — Chat input + Agent invocation
#
# "Stops itself" fix:
#   • is_processing = True  → disables input during inference
#   • is_processing = False in finally → always released, even on error
#   • st.rerun() at the end → re-renders cleanly; chat_input returns
#     None on rerun so the agent block never fires a second time
# ─────────────────────────────────────────────────────────────────────────────
user_input = st.chat_input(
    placeholder="Ask anything…",
    disabled=st.session_state.is_processing,
)

if st.session_state.is_processing:
    st.markdown("""
    <div class="processing-banner">
        <div class="spinner-dot"></div>
        Agent is thinking — please wait…
    </div>""", unsafe_allow_html=True)

if user_input and not st.session_state.is_processing:

    # 1. Lock further input immediately
    st.session_state.is_processing = True

    # 2. Persist + render user message
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    # 3. Run agent inside assistant bubble
    with st.chat_message("assistant"):
        reasoning  = st.expander("🧠 Agent Reasoning", expanded=True)
        callback   = StreamlitAgentCallbackHandler(reasoning)
        answer_box = st.empty()

        try:
            response = st.session_state.agent_executor.invoke(
                {"input": user_input},
                {"callbacks": [callback]}
            )

            final_answer = response["output"]
            st.session_state.turn_count += 1

            # Close reasoning panel with success indicator
            reasoning.success("✅ Reasoning complete")

            # Render final answer
            answer_box.markdown(final_answer)

            # Persist assistant message
            st.session_state.messages.append({
                "role": "assistant",
                "content": final_answer
            })

        except Exception as e:
            reasoning.error(f"⚠️ Agent error: {e}")
            st.error(f"❌ {str(e)}")

        finally:
            # 4. Always unlock — even if the agent errored out
            st.session_state.is_processing = False

    # 5. Single rerun → cleans up the input bar, refreshes sidebar stats
    #    chat_input will return None here so agent block won't fire again
    st.rerun()