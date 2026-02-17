from storage.graph_store import GraphStore
from extraction.triple_extractor import TripleExtractor


if __name__ == "__main__":
    graph_store = GraphStore()
    graph_store.save_to_memory("""or Claude (Desktop App)
    The most seamless way to give Claude a "real" memory on your laptop is via the Model Context Protocol (MCP).
    What it is: A new open standard by Anthropic that allows Claude to connect to external data sources.
    How to do it: 1. Install Claude for Desktop. 2. Set up an MCP Neo4j Server. You can use the official mcp-neo4j-cypher server. 3. Configure your claude_desktop_config.json to point to your local Neo4j instance. 4. The Result: Claude will literally see "Neo4j" as a tool in the chat. You can tell it, "Remember that I'm working on the budget," and it will execute a Cypher write command to your graph.
    2. For ChatGPT (Custom GPTs)
    If you use the ChatGPT web interface, you can use GPT Actions.
    How to do it:
    Create a Custom GPT in the ChatGPT interface.
    Go to Actions and create a new one.
    Provide an OpenAPI Schema that points to your Python API (the FastAPI server we discussed earlier).
    You will need to host your FastAPI server online (using a tool like ngrok for testing or Railway for production) so ChatGPT can send POST requests to it.
    The Result: Every time you chat with that specific GPT, it can "fetch" from your graph or "save" to it via your API.""")
    triple_extractor = TripleExtractor()
    extracted_triples = triple_extractor.extract_graph_data("""or Claude (Desktop App)
    The most seamless way to give Claude a "real" memory on your laptop is via the Model Context Protocol (MCP).
    What it is: A new open standard by Anthropic that allows Claude to connect to external data sources.
    How to do it: 1. Install Claude for Desktop. 2. Set up an MCP Neo4j Server. You can use the official mcp-neo4j-cypher server. 3. Configure your claude_desktop_config.json to point to your local Neo4j instance. 4. The Result: Claude will literally see "Neo4j" as a tool in the chat. You can tell it, "Remember that I'm working on the budget," and it will execute a Cypher write command to your graph.
    2. For ChatGPT (Custom GPTs)
    If you use the ChatGPT web interface, you can use GPT Actions.
    How to do it:
    Create a Custom GPT in the ChatGPT interface.
    Go to Actions and create a new one.
    Provide an OpenAPI Schema that points to your Python API (the FastAPI server we discussed earlier).
    You will need to host your FastAPI server online (using a tool like ngrok for testing or Railway for production) so ChatGPT can send POST requests to it.
    The Result: Every time you chat with that specific GPT, it can "fetch" from your graph or "save" to it via your API.""")
    print("Extracted Triples:", extracted_triples)