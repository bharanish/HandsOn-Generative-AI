from mcp.server.fastmcp import FastMCP
import os

mcp = FastMCP("BharanishFileSystem")

@mcp.tool()
def addFile(filename: str):
    """Create a new file with the given filename in the current working directory."""
    if not os.path.exists(filename):
        with open(filename, 'w') as f:
            f.write("")  # Create an empty file
        print(f"File '{filename}' created successfully.")
    else:
        print(f"File '{filename}' already exists.")


@mcp.tool()
def addFolder(foldername: str):
    """Create a new folder with the given folder name in the current working directory."""
    if not os.path.exists(foldername):
        os.makedirs(foldername)
        print(f"Folder '{foldername}' created successfully.")
    else:
        print(f"Folder '{foldername}' already exists.")


if __name__ == "__main__":
    mcp.run(transport="stdio")
