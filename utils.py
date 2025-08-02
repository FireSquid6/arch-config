import os
from pathlib import Path

def get_packages_by_category(category: str) -> dict[str, list[str]]:
    """
    Read packages from a category file and return as a dictionary grouped by source.
    
    Args:
        category: The category name (e.g., 'system', 'desktop', 'development', 'applications')
    
    Returns:
        Dictionary mapping source tags to lists of package names
        Example: {'official': ['git', 'vim'], 'aur': ['yay', 'paru']}
    
    Raises:
        FileNotFoundError: If the category file doesn't exist
        ValueError: If category is invalid
    """
    valid_categories = ['system', 'desktop', 'development', 'applications']
    
    if category not in valid_categories:
        raise ValueError(f"Invalid category '{category}'. Valid categories: {valid_categories}")
    
    # Get the directory containing this script
    script_dir = Path(__file__).parent
    pkglists_dir = script_dir / 'pkglists'
    category_file = pkglists_dir / f'{category}.txt'
    
    if not category_file.exists():
        raise FileNotFoundError(f"Category file not found: {category_file}")
    
    packages_by_source = {}
    with open(category_file, 'r') as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith('#'):  # Skip empty lines and comments
                if ':' in line:
                    source, package = line.split(':', 1)
                else:
                    source = 'official'
                    package = line
                
                if source not in packages_by_source:
                    packages_by_source[source] = []
                packages_by_source[source].append(package)
    
    return packages_by_source