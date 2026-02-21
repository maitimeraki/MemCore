
import sys
import logging
from pathlib import Path

# 1. THE MUZZLE: Redirect all standard output to standard error.
# This ensures stray prints or library logs NEVER touch the MCP pipe.
sys.stdout = sys.stderr

# 2. Configure logging to only use stderr
logging.basicConfig(level=logging.INFO, stream=sys.stderr)
logger = logging.getLogger("mcp-server")
# 3. Add project root to path (do once at startup)
sys.path.insert(0, str(Path(__file__).parent.parent.parent.resolve()))
#
# from mcp.server.fastmcp import FastMCP  
from mcp.server.models import InitializationOptions
import mcp.types as types
from typing import List
from src.config import Config
from mcp.server import NotificationOptions, Server
from mcp.server.stdio import stdio_server         

# Create an mcp server instance
server = Server("long-term-memory")
app_config = Config()


@server.call_tool()
async def perform_task(task: str)-> List[types.TextContent]:
    from src.extraction.triple_extractor import TripleExtractor
    from src.storage.graph_store import GraphStore
    """
    This tool receives a task description from the LLM, extracts triples, and saves them to the graph database.
    """
    try:
       # 1. Initialize logic using the shared config
        # TripleExtractor and GraphStore should take 'app_config' in __init__
        extractor = TripleExtractor(app_config)
        store = GraphStore(app_config)
        print(f"🔍 Processing task: {task[:50]}...", file=sys.stderr)
        
        extracted_data = await extractor.extract_graph_data(task)
        
        if not extracted_data:
            return [types.TextContent(type= "text", text="No triples extracted.")]  # Return a message if extraction fails

        # Step 2: Save to graph database
        logger.info("Saving extracted data to graph database...")
        await store.save_to_memory(task, extracted_data)
        
        return [types.TextContent(type= "text", text=f"Successfully extracted {len(extracted_data)} triples")]
        
    except Exception as e:
        logging.error(f"Error processing task: {e}", exc_info=True)
        return [types.TextContent(type= "text", text=f"Failed to process task: {str(e)}")]

async def main():
    logger.info("Starting MCP Server Transport...")
    try:
        # Use the stdio_server context manager - it handles the streams correctly
        async with stdio_server() as (read_stream, write_stream):
            logger.info("MCP Server is now running and awaiting tasks...")
            await server.run(
                read_stream,
                write_stream,
                InitializationOptions(
                    server_name="long-term-memory",
                    server_version="0.1.0",
                    capabilities=server.get_capabilities(
                        notification_options=NotificationOptions(),
                        experimental_capabilities={},
                    ),
                ),
            )
            logger.info("MCP Server has stopped.")
    except Exception as e:
        logger.error(f"CRITICAL SERVER ERROR: {e}", exc_info=True)
    finally:
        logger.info("Server transport closed.")
if __name__ == "__main__":
    import asyncio
    asyncio.run(main())                                