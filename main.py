import streamlit as st
from few_shot import FewShotPosts
from post_generator import generate_post



length_options = ["Short", "Medium", "Long"]
language_options = ["English", "Hindi", "Hinglish"]


def main():
    st.title("LinkedIn Post Generator")
    col1, col2, col3 = st.columns(3)
    fs= FewShotPosts(r"C:\Users\diyap\OneDrive\Desktop\ProjectsVsCode\Linkedin-post-Generator\data\processed_posts.json")
    with col1:
        selected_tag = st.selectbox("Title", options = fs.get_tags()) 
   
    with col2:
        selected_length = st.selectbox("Length", options = length_options)
        
    with col3:
        selected_lang = st.selectbox("Language", options = language_options)
    
    if st.button("Generate Post"):
        post = generate_post(selected_tag, selected_length, selected_lang)
        st.write(post)
    
    

if __name__ == "__main__":
    main()
    