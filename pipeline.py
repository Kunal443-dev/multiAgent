import os
import sys
from dotenv import load_dotenv

load_dotenv(override=True)

# Verify API keys before importing agents to prevent crash tracebacks
llm_provider = os.getenv("LLM_PROVIDER", "openai").lower()
tavily_key = os.getenv("TAVILY_API_KEY")

provider_key_mapping = {
    "openai": ("OPENAI_API_KEY", "OpenAI"),
    "google_genai": ("GEMINI_API_KEY", "Google Gemini"),
    "anthropic": ("ANTHROPIC_API_KEY", "Anthropic Claude"),
}

required_key_name, provider_name = provider_key_mapping.get(llm_provider, (f"{llm_provider.upper()}_API_KEY", llm_provider.capitalize()))
model_key_value = os.getenv(required_key_name)

if llm_provider == "google_genai" and not model_key_value:
    model_key_value = os.getenv("GOOGLE_API_KEY")
    if model_key_value:
        required_key_name = "GOOGLE_API_KEY"

if not model_key_value or not tavily_key:
    print(f"\n[ERROR] Required configuration missing for provider: {provider_name}")
    print(f"Please make sure {required_key_name} and TAVILY_API_KEY are configured in your .env file or environment.")
    print("See .env.example for guidance.\n")
    sys.exit(1)

from agents import build_reader_agent , build_search_agent , writer_chain , critic_chain

def run_research_pipeline(topic : str) -> dict:
    state = {}

    #search agent working 
    print("\n"+" ="*50)
    print("step 1 - search agent is working ...")
    print("="*50)

    search_agent = build_search_agent()
    search_result = search_agent.invoke({
        "messages" : [("user", f"Find recent, reliable and detailed information about: {topic}")]
    })
    state["search_results"] = search_result['messages'][-1].content

    print("\n search result ",state['search_results'])

    #step 2 - reader agent 
    print("\n"+" ="*50)
    print("step 2 - Reader agent is scraping top resources ...")
    print("="*50)

    reader_agent = build_reader_agent()
    reader_result = reader_agent.invoke({
        "messages": [("user",
            f"Based on the following search results about '{topic}', "
            f"pick the most relevant URL and scrape it for deeper content.\n\n"
            f"Search Results:\n{state['search_results'][:800]}"
        )]
    })

    state['scraped_content'] = reader_result['messages'][-1].content

    print("\nscraped content: \n", state['scraped_content'])

    #step 3 - writer chain 

    print("\n"+" ="*50)
    print("step 3 - Writer is drafting the report ...")
    print("="*50)

    research_combined = (
        f"SEARCH RESULTS : \n {state['search_results']} \n\n"
        f"DETAILED SCRAPED CONTENT : \n {state['scraped_content']}"
    )

    state["report"] = writer_chain.invoke({
        "topic" : topic,
        "research" : research_combined
    })

    print("\n Final Report\n",state['report'])

    #critic report 

    print("\n"+" ="*50)
    print("step 4 - critic is reviewing the report ")
    print("="*50)

    state["feedback"] = critic_chain.invoke({
        "report":state['report']
    })

    print("\n critic report \n", state['feedback'])

    return state



if __name__ == "__main__":
    topic = input("\n Enter a research topic : ")
    run_research_pipeline(topic)

