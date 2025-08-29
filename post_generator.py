from llm_helper import llm
from few_shot import FewShotPosts

few_shot = FewShotPosts(r"C:\Users\diyap\OneDrive\Desktop\ProjectsVsCode\Linkedin-post-Generator\data\processed_posts.json")

def get_length_str(length):
    if length == "Short":
        return "1 to 7 lines"
    if length == "Medium":
        return "7 to 15 lines"
    if length == "Long":
        return"12 to 19 lines"

def get_prompt(tag, length, language):
    length_str = get_length_str(length)
    prompt = f'''
        Generate a LinkedIn post using the below information. No preamble.

        1) Topic: {tag}
        2) Length: {length}
        3) Language: {language}
        If Language is Hinglish then it means it is a mix of Hindi and English. 
        The script for the generated post should always be English.
        '''
    examples = few_shot.get_filtered_posts( tag, length, language)
    
    if len(examples) > 0:
        prompt += "4) Use the writing style as per the following examples."
        for i, post in enumerate(examples):
            post_text = post["text"]
            prompt += f'''\n\n Example {i+1} \n\n {post_text}'''
            if i == 1:
                break
    
    return prompt    
    

def generate_post(tag, length, language):
    prompt = get_prompt(tag, length, language)
    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    post = generate_post("Job Search", "Short", "English" )
    print(post)