"""
OpenAI LLM service for embeddings and text generation
"""
import logging
import json
from typing import List, Dict
import numpy as np
from openai import AsyncOpenAI

from app.core.config import settings
from app.models.schemas import CodeSource

logger = logging.getLogger(__name__)

# Initialize OpenAI client
client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)


async def create_embedding(text: str) -> np.ndarray:
    """
    Create embedding for text using OpenAI API
    
    Args:
        text: input text
        
    Returns:
        numpy array of embedding vector
    """
    try:
        response = await client.embeddings.create(
            model=settings.EMBEDDING_MODEL,
            input=text
        )
        embedding = np.array(response.data[0].embedding)
        return embedding
    
    except Exception as e:
        logger.error(f"Error creating embedding: {e}")
        raise


async def create_embeddings_batch(texts: List[str]) -> np.ndarray:
    """
    Create embeddings for multiple texts
    
    Args:
        texts: list of input texts
        
    Returns:
        numpy array of shape (n, dimension)
    """
    try:
        # Process in batches to avoid rate limits
        batch_size = 100
        all_embeddings = []
        
        for i in range(0, len(texts), batch_size):
            batch = texts[i:i + batch_size]
            
            response = await client.embeddings.create(
                model=settings.EMBEDDING_MODEL,
                input=batch
            )
            
            batch_embeddings = [data.embedding for data in response.data]
            all_embeddings.extend(batch_embeddings)
            
            logger.info(f"Created embeddings for batch {i // batch_size + 1}")
        
        return np.array(all_embeddings)
    
    except Exception as e:
        logger.error(f"Error creating embeddings batch: {e}")
        raise


async def answer_question(
    question: str,
    code_snippets: List[Dict]
) -> Dict:
    """
    Answer question using provided code snippets
    
    Args:
        question: user's question
        code_snippets: list of relevant code snippet dicts
        
    Returns:
        dict with 'answer' and 'sources' keys
    """
    # Prepare context from snippets
    context_parts = []
    for idx, snippet in enumerate(code_snippets, 1):
        context_parts.append(
            f"[Source {idx}]\n"
            f"File: {snippet['file_path']}\n"
            f"Lines: {snippet['start_line']}-{snippet['end_line']}\n"
            f"```\n{snippet['content']}\n```\n"
        )
    
    context = "\n".join(context_parts)
    
    # Create prompt with strict instructions
    system_prompt = """You are a code analysis assistant. Your task is to answer questions about code using ONLY the provided code snippets.

CRITICAL RULES:
1. Answer ONLY using information from the provided snippets
2. If the answer is not in the snippets, respond with: "Not found in provided code."
3. Always cite specific files and line numbers in your answer
4. Do NOT make assumptions or invent information
5. Do NOT reference files that are not in the provided snippets

When you find relevant information:
- Clearly state which file(s) contain the answer
- Mention the approximate line ranges
- Quote or describe the relevant code

Your response must be in JSON format:
{
  "answer": "your detailed answer here",
  "sources": [
    {
      "file_path": "path/to/file.js",
      "start_line": 10,
      "end_line": 45,
      "snippet": "relevant code excerpt"
    }
  ]
}

If not found, return:
{
  "answer": "Not found in provided code.",
  "sources": []
}"""

    user_prompt = f"""Question: {question}

Available Code Snippets:
{context}

Analyze the code snippets and answer the question. Remember to follow the rules strictly."""

    try:
        response = await client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt}
            ],
            temperature=0.3,
            response_format={"type": "json_object"}
        )
        
        result_text = response.completion.choices[0].message.content
        result = json.loads(result_text)
        
        # Validate response format
        if "answer" not in result:
            result["answer"] = "Error: Invalid response format"
        if "sources" not in result:
            result["sources"] = []
        
        # Ensure sources match our schema
        validated_sources = []
        for source in result.get("sources", []):
            if all(k in source for k in ["file_path", "start_line", "end_line", "snippet"]):
                validated_sources.append(source)
        
        result["sources"] = validated_sources
        
        logger.info(f"Generated answer with {len(validated_sources)} sources")
        return result
    
    except json.JSONDecodeError as e:
        logger.error(f"Error parsing LLM response as JSON: {e}")
        return {
            "answer": "Error: Failed to parse response",
            "sources": []
        }
    
    except Exception as e:
        logger.error(f"Error calling LLM: {e}")
        raise


async def test_llm_connection() -> bool:
    """Test LLM connection"""
    try:
        response = await client.chat.completions.create(
            model=settings.OPENAI_MODEL,
            messages=[{"role": "user", "content": "Hello"}],
            max_tokens=5
        )
        return True
    except Exception as e:
        logger.error(f"LLM connection test failed: {e}")
        return False
