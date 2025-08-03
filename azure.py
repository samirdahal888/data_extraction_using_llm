import os

from dotenv import load_dotenv
from openai import AzureOpenAI

from schema import llmoutput

load_dotenv()


def extract_data_from_llm(data: str) -> dict:
    endpoint = os.getenv("AZURE_OPENAI_ENDPOINT")
    deployment = os.getenv("AZURE_OPENAI_DEPLOYMENT")
    subscription_key = os.getenv("AZURE_OPENAI_API_KEY")
    api_version = os.getenv("AZURE_OPENAI_API_VERSION")

    if not all([endpoint, deployment, subscription_key, api_version]):
        raise ValueError(
            "Missing required environment variables. Please check your .env file."
        )

    client = AzureOpenAI(
        api_version=api_version,
        azure_endpoint=endpoint,
        api_key=subscription_key,
    )

    response = client.chat.completions.parse(
        messages=[
            {
                "role": "system",
                "content": "You are a data extraction assistant. Extract the required fields from the provided data and return only a valid JSON object that matches the expected schema. dont return random text or any other information.",
            },
            {
                "role": "user",
                "content": f"Extract the necessary fields from this data: {data}",
            },
        ],
        response_format=llmoutput,
        max_completion_tokens=1000,
        temperature=0.0,
        top_p=1.0,
        frequency_penalty=0.0,
        presence_penalty=0.0,
        model=deployment,
    )

    extracted_content = response.choices[0].message.content
    # Return output in valid JSON format
    # The .parse() method with response_format should already return structured data
    # but we can ensure it's properly formatted JSON
    if (
        hasattr(response.choices[0].message, "parsed")
        and response.choices[0].message.parsed
    ):
        # If parsed object is available, convert to dict and return as JSON
        return response.choices[0].message.parsed.model_dump()
    else:
        # Fallback to content if parsed is not available
        import json

        try:
            # Try to parse and re-format to ensure valid JSON
            parsed_json = json.loads(extracted_content)
            return parsed_json
        except json.JSONDecodeError:
            # If content is not valid JSON, return as is and let caller handle
            return extracted_content
