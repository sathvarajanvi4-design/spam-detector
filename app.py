if st.button("Check"):
    words = vectorizer.transform([msg])
    if not msg.strip():
        st.warning("Please type a message first.")
    elif words.nnz == 0:  # no known words or numbers
        st.info("I don't recognise this, so I can't judge it.")
    elif model.predict(words)[0] == "spam":
        st.error("This looks like SPAM")
    else:
        st.success("This looks NOT SPAM")

