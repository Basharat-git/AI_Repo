"""Run as a separate MCP server over standard input/output."""
from fastmcp import FastMCP
from catalogue import lookup

mcp = FastMCP('Riverside Library Catalogue')


@mcp.tool
def lookup_book(title: str) -> dict:
    """Look up a book by its title to find available copies and shelf location."""
    return lookup(title)


if __name__ == '__main__':
    mcp.run(transport='stdio')
