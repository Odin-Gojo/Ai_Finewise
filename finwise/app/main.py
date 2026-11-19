"""FinWise AI Streamlit application entry point."""

from pathlib import Path

import streamlit as st

from finwise.app.runtime import ensure_synthetic_profiles, get_repository


def main() -> None:
    st.set_page_config(
        page_title="FinWise AI",
        page_icon="₹",
        layout="wide",
    )
    repository = get_repository()
    ensure_synthetic_profiles(repository)
    profiles = repository.list_profiles()
    profile_ids = [profile.id for profile in profiles]
    profile_names = {profile.id: profile.display_name for profile in profiles}

    pending_profile_id = st.session_state.pop("pending_profile_id", None)
    if pending_profile_id in profile_ids:
        st.session_state["active_profile_id"] = pending_profile_id
    if st.session_state.get("active_profile_id") not in profile_ids:
        st.session_state["active_profile_id"] = profile_ids[0] if profile_ids else None

    st.sidebar.selectbox(
        "Active profile",
        options=profile_ids,
        format_func=lambda profile_id: profile_names[profile_id],
        key="active_profile_id",
    )
    st.sidebar.caption("Demo profiles and history are synthetic.")
    pages_directory = Path(__file__).parent / "pages"
    page = st.navigation(
        [
            st.Page(pages_directory / "profile.py", title="Profile", icon="👤"),
            st.Page(pages_directory / "dashboard.py", title="Dashboard", icon="📊"),
            st.Page(pages_directory / "simulator.py", title="Simulator", icon="🧪"),
            st.Page(pages_directory / "comparison.py", title="Compare", icon="⚖️"),
            st.Page(pages_directory / "learn.py", title="Learn", icon="📚"),
        ]
    )
    page.run()


if __name__ == "__main__":
    main()
