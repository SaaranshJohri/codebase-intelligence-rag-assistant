
from tree_sitter import Language, Parser
import tree_sitter_python


# Initialize Python grammar
PYTHON_LANGUAGE = Language(
    tree_sitter_python.language()
)

parser = Parser(PYTHON_LANGUAGE)


def parse_python_code(source_code: str):

    source_bytes = source_code.encode("utf-8")

    tree = parser.parse(source_bytes)

    return tree, source_bytes
