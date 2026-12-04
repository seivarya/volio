import os
import dotenv
import openai 

dotenv.load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")


def main() -> None: 
        if not api_key:
                raise RuntimeError("error: key doesn't exist")

        client =  openai.OpenAI(
        	base_url = "https://openrouter.ai/api/v1", 
         	api_key=api_key
        )
        
        response = client.chat.completions.create(
        	model = "openrouter/free",
        	messages = [
            	{
                	"role": "user",
                	"content": "Why is Boot.dev such a great place to learn backend development? Use one paragraph maximum.",
                }
            ],
        )

        user = response.choices[0].message.content
        response = response.choices[0].message.content

        promptTokens = response.usage.prompt_tokens
        responseTokens = response.usage.completion_tokens

        print(f"User Prompt: {response.choices[0].message.content}")
        print(f"Prompt tokens: {promptTokens}")
        print(f"Response tokens: {responseTokens}")
        print(f"Response: {response.choices[0].message.content}")
        

if __name__ == "__main__":
    main()
