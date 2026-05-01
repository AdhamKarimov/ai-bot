import google.generativeai as genai

genai.configure(api_key="AIzaSyDl5F2Cs4tbIfMz9IpJ9liH6NYE98h_yZA")

for m in genai.list_models():
    if 'generateContent' in m.supported_generation_methods:
        print(m.name)