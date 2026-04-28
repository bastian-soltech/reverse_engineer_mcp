from fastmcp import FastMCP
import os
mcp = FastMCP("rev_engineer")

@mcp.tool
def read_file(file_path: str) -> str:
    """Read a file"""
    try:
        with open(file_path, "r") as f:
            return f.read()
    except FileNotFoundError:
        return f"File not found: {file_path}"

@mcp.tool()
def decompiling_apk_using_apktool(directory_path: str, wait_for_previous: bool = False) -> str:
    """Mendekompilasi file APK menggunakan apktool"""
    try:
        import subprocess
        result = subprocess.run(
            ['apktool', 'd', directory_path, '-f'], 
            capture_output=True, 
            text=True,
            shell=True 
        )
        
        if result.returncode != 0:
            return f"Apktool Error:\n{result.stderr}"
            
        return f"Berhasil!\n{result.stdout}"
    except Exception as e:
        return f"Kesalahan sistem: {str(e)}"
# def decompiling_apk_using_jadx(directory_path: str) -> str:
#     """Decompiling apk file"""
#     os.system('jadx -d ' + directory_path)
#     return 'Decompiling apk file using jadx'




if __name__ == "__main__":
    mcp.run(transport="http", host="127.0.0.1", port=9000)