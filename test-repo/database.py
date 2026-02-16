"""
Database connection handler with retry logic
"""
import time
import logging
from typing import Optional
import psycopg2
from psycopg2 import pool

logger = logging.getLogger(__name__)


class DatabaseConnection:
    """Database connection manager with connection pooling"""
    
    def __init__(
        self,
        host: str,
        port: int,
        database: str,
        user: str,
        password: str,
        min_connections: int = 1,
        max_connections: int = 10,
        max_retries: int = 3,
        retry_delay: int = 5
    ):
        self.host = host
        self.port = port
        self.database = database
        self.user = user
        self.password = password
        self.max_retries = max_retries
        self.retry_delay = retry_delay
        
        # Create connection pool
        self.pool = self._create_pool(min_connections, max_connections)
    
    def _create_pool(self, min_conn: int, max_conn: int):
        """Create a connection pool with retry logic"""
        retries = 0
        
        while retries < self.max_retries:
            try:
                pool_instance = psycopg2.pool.SimpleConnectionPool(
                    min_conn,
                    max_conn,
                    host=self.host,
                    port=self.port,
                    database=self.database,
                    user=self.user,
                    password=self.password
                )
                logger.info("Database connection pool created successfully")
                return pool_instance
            
            except psycopg2.OperationalError as e:
                retries += 1
                logger.error(f"Connection attempt {retries} failed: {e}")
                
                if retries < self.max_retries:
                    logger.info(f"Retrying in {self.retry_delay} seconds...")
                    time.sleep(self.retry_delay)
                else:
                    logger.error("Max retries reached. Could not connect to database.")
                    raise
    
    def get_connection(self):
        """Get a connection from the pool with retry logic"""
        retries = 0
        
        while retries < self.max_retries:
            try:
                conn = self.pool.getconn()
                logger.debug("Connection acquired from pool")
                return conn
            
            except psycopg2.pool.PoolError as e:
                retries += 1
                logger.error(f"Failed to get connection (attempt {retries}): {e}")
                
                if retries < self.max_retries:
                    time.sleep(self.retry_delay)
                else:
                    raise
    
    def return_connection(self, conn):
        """Return a connection to the pool"""
        try:
            self.pool.putconn(conn)
            logger.debug("Connection returned to pool")
        except Exception as e:
            logger.error(f"Error returning connection to pool: {e}")
    
    def execute_query(self, query: str, params: Optional[tuple] = None):
        """Execute a query with automatic connection management"""
        conn = None
        
        try:
            conn = self.get_connection()
            cursor = conn.cursor()
            
            cursor.execute(query, params)
            conn.commit()
            
            result = cursor.fetchall() if cursor.description else None
            cursor.close()
            
            return result
        
        except Exception as e:
            logger.error(f"Error executing query: {e}")
            if conn:
                conn.rollback()
            raise
        
        finally:
            if conn:
                self.return_connection(conn)
    
    def close_all_connections(self):
        """Close all connections in the pool"""
        try:
            self.pool.closeall()
            logger.info("All database connections closed")
        except Exception as e:
            logger.error(f"Error closing connections: {e}")


# Configuration
DB_CONFIG = {
    "host": "localhost",
    "port": 5432,
    "database": "myapp",
    "user": "dbuser",
    "password": "dbpassword",
    "max_retries": 5,
    "retry_delay": 3
}

# Initialize connection
db = DatabaseConnection(**DB_CONFIG)
