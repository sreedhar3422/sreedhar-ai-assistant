import streamlit as st
st.title('Sreedhar AI Assistant')
question=st.text_input('Ask me anything:')
if st.button('ask'):
  if 'Sreedhar' in question:
    st.write('Sreedhar is learning Genai at innomatics.He is from AP and studied btech in Yelhanka.')
  else:
    st.write('Ask about Sreedhar.')
