import streamlit as st
import preprocesing, helper
import matplotlib.pyplot as plt


st.sidebar.title("WhatsApp Chat Analysis")

# Upload WhatsApp exported chat (.txt)
uploaded_file = st.sidebar.file_uploader("Choose a WhatsApp chat file", type=["txt"])

if uploaded_file is not None:
    # Read file as string (UTF-8 decoding)
    bytes_data = uploaded_file.getvalue()
    data = bytes_data.decode("utf-8")
    df = preprocesing.preprocess(data)

    st.dataframe(df)

    # --- User list banani hai ---
    user_list = df["user"].unique().tolist()
    user_list.sort()
    user_list.insert(0, "All Users")

    st.sidebar.title("Select User")
    selected_user = st.sidebar.selectbox("User", user_list)

    if st.sidebar.button("Show Analysis"):
        total_msg, total_words,total_media,links = helper.fetch_stats(selected_user, df)

        st.subheader("📊 Chat Statistics")
        st.write("**Total Messages:**", total_msg)
        st.write("**Total Words:**", total_words)
        st.write("**Total Media Messages:**", total_media)

        if(selected_user == "All Users"):
            st.subheader("📊 Most Busy Users")
            busy_users,percent = helper.most_busy_users(df)
            st.bar_chart(busy_users)
            st.write("**Percentage of Messages:**")
            st.dataframe(percent)

    img=helper.create_wordcloud(selected_user,df)
    fig,ax=plt.subplots()
    ax.imshow(img)
    st.subheader("📊 Word Cloud")
    st.pyplot(fig)

    st.subheader("📊 Most Common Words")
    most_common_words = helper.most_common_words(selected_user, df)
    st.write(most_common_words)
