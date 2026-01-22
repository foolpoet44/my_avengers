import os
import glob
import re
import subprocess
import sys

def search_obsidian_notes(vault_path, keyword):
    """
    Searches for a keyword in all Markdown files within the specified Obsidian vault path.
    Returns a list of dictionaries containing the file path and a snippet of the content.
    """
    
    results = []
    
    # Expand user path just in case
    search_path = os.path.expanduser(vault_path)
    
    print(f"🔍 Searching '{keyword}' in {vault_path} using grep...")
    
    # Use grep for speed
    command = ["grep", "-r", "-i", "-C", "2", keyword, vault_path]
    try:
        # Run grep with a timeout to prevent hanging on massive directories
        result = subprocess.run(command, capture_output=True, text=True, timeout=5)
    except subprocess.TimeoutExpired:
        print("⚠️ Search timed out! Try a more specific directory.")
        return []
    except Exception as e:
        print(f"❌ Error running grep: {e}")
        return []

    lines = result.stdout.split('\n')
    
    # Parse grep output (format: filename-context)
    # This is a simple parser, might need adjustment based on system grep output
    current_file = None
    snippet_buffer = []
    
    for line in lines:
        if not line.strip(): 
            continue
        
        # Heuristic to detect filename in grep output (e.g. /path/to/file: content)
        # Grep -r outputs: file_path:content
        if line.startswith(vault_path):
            parts = line.split(':', 1)
            if len(parts) == 2:
                fpath, content = parts
                if fpath != current_file:
                    if current_file and snippet_buffer:
                         results.append({
                            'file': os.path.basename(current_file),
                            'path': current_file,
                            'snippet': "\n".join(snippet_buffer[:5]) # Limit snippet length
                        })
                         snippet_buffer = []
                    current_file = fpath
                snippet_buffer.append(content.strip())
    
    # Append the last result
    if current_file and snippet_buffer:
        results.append({
            'file': os.path.basename(current_file),
            'path': current_file,
            'snippet': "\n".join(snippet_buffer[:5])
        })
            
    return results

if __name__ == "__main__":
    import sys
    
    # Default to the likely 2nd_brain path if no argument provided
    default_vault = "/Users/dkmac/Library/CloudStorage/GoogleDrive-foolpoet44@gmail.com/내 드라이브/26년/2nd_brain"
    
    if len(sys.argv) > 1:
        # If user provides a path, use it
        if os.path.isdir(sys.argv[1]):
            target_vault = sys.argv[1]
            keyword_arg_index = 2
        else:
            # Assume first arg is keyword if it's not a directory
            target_vault = default_vault
            keyword_arg_index = 1
    else:
        target_vault = default_vault
        keyword_arg_index = 1

    # Get keyword from args or input
    if len(sys.argv) > keyword_arg_index:
        search_query = " ".join(sys.argv[keyword_arg_index:])
    else:
        # If running interactively without args
        print(f"📂 Target Vault: {target_vault}")
        search_query = input("Enter keyword to search in Obsidian: ")
    
    if not search_query:
        print("❌ Please provide a search keyword.")
        sys.exit(1)

    hits = search_obsidian_notes(target_vault, search_query)
    
    print(f"\n✅ Found {len(hits)} matches locally in [{target_vault}]:\n")
    for hit in hits:
        print(f"📄 [{hit['file']}]")
        print(f"   {hit['snippet']}\n")
