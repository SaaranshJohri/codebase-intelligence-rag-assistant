
import json
from pathlib import Path
from collections import Counter

# Phase 1 imports
from app.ingestion.github_loader import clone_repository
from app.ingestion.file_scanner import scan_repository
from app.ingestion.code_extractor import extract_code

# Phase 2 imports
from app.analysis.code_chunker import build_repository_structure

# Phase 3 imports
from app.embeddings.chunk_builder import build_embedding_chunks
from app.embeddings.vector_store import (
    store_code_chunks,
    close_vector_store
)

# Phase 4 imports
from app.rag.chatbot import generate_answer


def run_ingestion():

    try:

        url = input("Enter GitHub repository URL: ").strip()

        # ==================================
        # PHASE 1: REPOSITORY INGESTION
        # ==================================

        print("\nStarting Repository Ingestion...")

        repo_path = clone_repository(url)

        files = scan_repository(repo_path)

        extracted_data = extract_code(
            files, repo_path
        )

        extension_counts = Counter(
            item["extension"]
            for item in extracted_data
        )

        total_lines = sum(
            item["line_count"]
            for item in extracted_data
        )

        metadata = {
            "repository_path": str(repo_path),
            "total_files": len(extracted_data),
            "total_lines": total_lines,
            "file_types": dict(extension_counts),
            "files": extracted_data
        }

        output_dir = Path("data/repositories")
        output_dir.mkdir(parents=True, exist_ok=True)

        metadata_path = (
            output_dir / f"{repo_path.name}_metadata.json"
        )

        metadata_path.write_text(
            json.dumps(metadata, indent=4),
            encoding="utf-8"
        )

        print("\nPHASE 1 COMPLETED!")
        print("Total files:", len(extracted_data))
        print("Total lines:", total_lines)


        # ==================================
        # PHASE 2: AST ANALYSIS
        # ==================================

        print("\nStarting AST Analysis...")

        repository_structure = build_repository_structure(
            extracted_data
        )

        structure_path = (
            output_dir / f"{repo_path.name}_structure.json"
        )

        structure_path.write_text(
            json.dumps(
                repository_structure,
                indent=4
            ),
            encoding="utf-8"
        )

        print("\nPHASE 2 COMPLETED!")

        for key, value in repository_structure["summary"].items():
            print(f"{key}: {value}")

        print("Structure saved at:", structure_path)


        # ==================================
        # PHASE 3: EMBEDDINGS AND QDRANT
        # ==================================

        print("\nStarting Embedding Generation...")

        chunks = build_embedding_chunks(
            repository_structure
        )

        store_code_chunks(chunks)

        print("\nPHASE 3 COMPLETED!")

        print("Total indexed chunks:", len(chunks))


        # ==================================
        # PHASE 4: RAG CHATBOT
        # ==================================

        print("\n================================")
        print(" CODEBASE INTELLIGENCE ASSISTANT")
        print("================================")

        print("Repository indexed successfully!")
        print("You can now ask questions about your codebase.")
        print("Type 'exit' or 'quit' to end the chat.")

        while True:

            question = input("\nYou: ").strip()

            if question.lower() in ["exit", "quit"]:
                print("\nChat session ended.")
                break

            if not question:
                continue

            try:

                print("\nAI Assistant: Thinking...")

                answer = generate_answer(question)

                print("\nAI Assistant:")
                print(answer)

            except Exception as error:

                print("\nError generating answer:", error)


    except Exception as error:

        print("\nProcessing failed:", error)

    finally:

        # Close Qdrant connection
        close_vector_store()

        print("\nApplication closed.")


if __name__ == "__main__":
    run_ingestion()
