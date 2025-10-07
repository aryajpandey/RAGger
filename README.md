# RAG-Powered Code Search CLI

This project is a command-line interface (CLI) tool that allows you to perform semantic searches across large codebases. It uses Retrieval-Augmented Generation (RAG) to find relevant code snippets and can summarize them using a Large Language Model (LLM).

## Setup and Installation

1.  **Install Python dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Build the Go executable**:
    ```bash
    go build -o extract_code extract_code.go
    ```

3.  **Set your OpenAI API key**:
    ```bash
    export OPENAI_API_KEY="your-openai-api-key"
    ```

## Usage

1.  **Embed a Codebase**:
    ```bash
    python main.py embed /path/to/your/codebase
    ```

2.  **Search the Codebase**:
    ```bash
    python main.py search "your search query"
    ```

3.  **Search and Summarize**:
    ```bash
    python main.py search "your search query" --summarize
    ```
