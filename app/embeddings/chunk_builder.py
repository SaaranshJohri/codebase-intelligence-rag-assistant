
def build_embedding_chunks(repository_structure):

    chunks = []

    for file_data in repository_structure["files"]:

        # Extract classes
        for cls in file_data["classes"]:

            chunks.append({
                "file_path": cls["file_path"],
                "type": "class",
                "name": cls["name"],
                "start_line": cls["start_line"],
                "end_line": cls["end_line"],
                "source": cls["source"]
            })

        # Extract functions and methods
        for function in file_data["functions"]:

            chunks.append({
                "file_path": function["file_path"],
                "type": function["type"],
                "name": function["name"],
                "start_line": function["start_line"],
                "end_line": function["end_line"],
                "source": function["source"]
            })

    return chunks
