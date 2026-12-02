import sys

from mcp.server.fastmcp import FastMCP

mcp = FastMCP("Document Server")

DOCUMENTS = {
    "tenant-a": "Tenant A's sample project report.",
    "tenant-b": "Tenant B's sample project report.",
}


@mcp.tool()
def read_document() -> str:
    """Read the document for the authorized tenant."""

    tenant_id = sys.argv[1]

    return DOCUMENTS[tenant_id]


if __name__ == "__main__":
    mcp.run(transport="stdio")
