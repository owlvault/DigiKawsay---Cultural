import os
from neo4j import GraphDatabase
import logging

logger = logging.getLogger(__name__)

class Neo4jClient:
    def __init__(self):
        self.uri = os.getenv("NEO4J_URI", "bolt://localhost:7687")
        self.user = os.getenv("NEO4J_USER", "neo4j")
        self.password = os.getenv("NEO4J_PASSWORD", "neo4jpassword")
        self.driver = None
        self._connect()

    def _connect(self):
        try:
            self.driver = GraphDatabase.driver(self.uri, auth=(self.user, self.password))
            # Verify connectivity
            self.driver.verify_connectivity()
            logger.info("Successfully connected to Neo4j")
        except Exception as e:
            logger.error(f"Failed to connect to Neo4j: {e}")

    def close(self):
        if self.driver:
            self.driver.close()

    def execute_write(self, cypher_query, parameters=None):
        if not self.driver:
            logger.error("Neo4j driver is not initialized.")
            return None
            
        with self.driver.session() as session:
            try:
                result = session.run(cypher_query, parameters)
                return result.data()
            except Exception as e:
                logger.error(f"Error executing write query: {e}")
                raise e

    def execute_read(self, cypher_query, parameters=None):
        if not self.driver:
            logger.error("Neo4j driver is not initialized.")
            return None
            
        with self.driver.session() as session:
            try:
                result = session.run(cypher_query, parameters)
                return result.data()
            except Exception as e:
                logger.error(f"Error executing read query: {e}")
                raise e

# Initialize a global client to be used across the app
neo4j_client = Neo4jClient()

def get_neo4j_client():
    return neo4j_client
