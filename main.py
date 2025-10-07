import os
import subprocess
import argparse
from llm_integration import get_llm_summary
from vector_db import VectorDB

def embed_code(directory, db):
    
    print(f"Scanning and embedding code from '{directory}'...")
    
    go_executable = "./code_extractor"
    
    if not os.path.exists(go_executable):
        print("Go executable not found. Please build it first using 'go build .'")
        return

    try:
        result = subprocess.run(
            [go_executable, directory],
            capture_output=True,

            text=True,
            check=True
        )
        
        snippets = result.stdout.strip().split("\n\n")
        
        for snippet in snippets:
            db.add_embedding(snippet)
        
        print(f"Successfully embedded {len(snippets)} code snippets.")
    except subprocess.CalledProcessError as e:
        print(f"An error occurred while running the Go code extractor: {e}")
    except Exception as e:
        print(f"An error occurred: {e}")

def search_code(query, db, summarize=False):

    print(f"Searching for: '{query}'")
    results = db.search(query)
    
    if not results:
        print("No results found.")
        return
        
    for i, (snippet, score) in enumerate(results, 1):
        print(f"Result {i} (Score: {score:.4f}):\n{snippet}\n")
        
    if summarize:
        print("Summarizing results with LLM...")
        summary = get_llm_summary(query, [r[0] for r in results])
        print(f"\nSummary:\n{summary}")

def main():

    parser = argparse.ArgumentParser(description="RAGger: Codebase Embedding and Search Tool")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    embed_parser = subparsers.add_parser("embed", help="Embed a codebase.")
    embed_parser.add_argument("directory", help="The directory to embed.")
    
    search_parser = subparsers.add_parser("search", help="Search the codebase.")
    search_parser.add_argument("query", help="The search query.")
    search_parser.add_argument(
        "--summarize",
        action="store_true",
        help="Summarize search results with an LLM."
    )
    
    args = parser.parse_args()
    db = VectorDB("code_embeddings.pkl")
    
    if args.command == "embed":
        embed_code(args.directory, db)
    elif args.command == "search":
        search_code(args.query, db, args.summarize)

if __name__ == "__main__":
    main()
