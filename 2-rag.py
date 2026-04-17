from openai import OpenAI

client = OpenAI(base_url="http://localhost:8321/v1", api_key="fake")

# Upload a document
file = client.files.create(
    file=open("/home/jens/Downloads/Ekstedts-katalogen-26-04-08.pdf", "rb"),
    purpose="assistants",
)

# Create a vector store and index the file
vector_store = client.vector_stores.create(
    name="my-docs",
    file_ids=[file.id],
)

# Ask questions with file search
response = client.responses.create(
    model="openai/gpt-5.4-mini",
    input="List names and phonenumbers in a nice table. List only one number, prefer mobile number, ignore numbers to places, if needed make numbers international, sort",
    tools=[{
        "type": "file_search",
        "vector_store_ids": [vector_store.id],
    }],
)
print(response.output_text)