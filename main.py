import os

from dotenv import load_dotenv

load_dotenv()

openai_api_key = os.getenv("OPENAI_API_KEY")
google_api_key = os.getenv("GOOGLE_API_KEY")

print(openai_api_key)
print(google_api_key)


def main():
    print("Hello from langchain-course!")


if __name__ == "__main__":
    main()
