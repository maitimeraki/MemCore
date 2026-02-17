from openai import OpenAI
from neo4j import GraphDatabase
from neo4j.exceptions import AuthError, ServiceUnavailable
from dotenv import load_dotenv
import os
load_dotenv()
class Config:
    def __init__(self):
        print("🔧 Initializing Config...")
        print(f"🔑 BASE_URL: {os.getenv('BASE_URL', 'Not Set')}")
        print(f"🔑 DRIVER_ENDPOINT: {os.getenv('DRIVER_ENDPOINT', 'Not Set')}")
        print(f"🔑 USERNAME: {os.getenv('NEO4J_USERNAME', 'Not Set')}")
        try:
            self.client =  OpenAI(
                            base_url=os.getenv("BASE_URL", ""),
                            api_key='ollama',  # required, but unused
                        )
            
            self.driver =  GraphDatabase.driver(os.getenv("DRIVER_ENDPOINT", ""), auth = (os.getenv("NEO4J_USERNAME", "") or "", os.getenv("PASSWORD", "") ))
        except AuthError:
            print("❌ Authentication failed. Check your username/password")
            raise
        except ServiceUnavailable:
            print("❌ Service unavailable. Check if Neo4j is running and the endpoint is correct.")
            raise
        except Exception as e:
            print(f"❌ An error occurred while initializing Config: {e}")
            raise