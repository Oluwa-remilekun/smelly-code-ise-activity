import streamlit as st

SESSION_KEY_LOGGED_IN = "logged_in"   
COMPANY_NAME = "Fake Company LLC Inc."   

# set_page_config must be the very first Streamlit call
st.set_page_config(page_title="About")   

# Use setdefault — cleaner than checking == None
st.session_state.setdefault(SESSION_KEY_LOGGED_IN, False)


def set_logged_in(state: bool) -> None:
    # Single function replaces login() and logout(); consistent attribute access
    st.session_state[SESSION_KEY_LOGGED_IN] = state


st.markdown("# About")
st.sidebar.header("About")

if st.session_state[SESSION_KEY_LOGGED_IN]:  
    st.sidebar.success("Logged in")
    st.sidebar.button(
        "Log out",
        key="logout",
        on_click=set_logged_in,
        args=(False,),
    )
else:
    st.sidebar.warning("Not logged in")
    st.sidebar.button(
        "Log in",
        key="login",
        on_click=set_logged_in,
        args=(True,),
    )

st.sidebar.write(f"This site is copyright {COMPANY_NAME}, 2024")

st.markdown(
    f""" {COMPANY_NAME} is a fake company created in 2024 for the purposes of
    making a website with a lot of redundant code.

    It produces nothing and has $0 a year in revenue.

    Usually, companies are not called both "LLC" and "Inc." and must choose
    one, but this is a fake company so it has both just to be funny.

    Here is a logo that I created with Gemini. It has too many "L"s.
    """ 
)

st.image("./assets/fake_company.png")

with st.expander("Company Info"):
    st.write(
        f"""{COMPANY_NAME} is located at
        1600 Amphitheatre Parkway Mountain View, CA 94043
        """
    )

with st.expander("Links"):
    st.markdown(
        """
        [Google](https://google.com)

        [Gemini](https://gemini.google.com)

        [Streamlit Docs](https://docs.streamlit.io/)
        """
    )