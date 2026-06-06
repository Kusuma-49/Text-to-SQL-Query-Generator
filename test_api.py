import google.generativeai as genai

genai.configure(api_key="AQ.Ab8RN6K6wh8s0ohtQA8PdFFFH0h7KDYS6Xzi-mAqhfWirqcraQ")

for model in genai.list_models():
    print(model.name)