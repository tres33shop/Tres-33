#!/usr/bin/env python3
"""Core functionality for UI/UX Pro Max skill."""

import csv
import json
from pathlib import Path
from typing import List, Dict, Any


class UIUXDataLoader:
    """Load and manage UI/UX data from CSV files."""
    
    def __init__(self, data_dir: Path = None):
        if data_dir is None:
            data_dir = Path(__file__).parent.parent / "data"
        self.data_dir = data_dir
        self._cache = {}
    
    def load_csv(self, filename: str) -> List[Dict[str, str]]:
        """Load a CSV file and return as list of dicts."""
        if filename in self._cache:
            return self._cache[filename]
        
        filepath = self.data_dir / filename
        if not filepath.exists():
            raise FileNotFoundError(f"Data file not found: {filepath}")
        
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            data = list(reader)
        
        self._cache[filename] = data
        return data
    
    def search_data(self, filename: str, query: str, fields: List[str] = None) -> List[Dict[str, str]]:
        """Search data in a CSV file."""
        data = self.load_csv(filename)
        query_lower = query.lower()
        
        results = []
        for row in data:
            if fields is None:
                fields = list(row.keys())
            
            for field in fields:
                if query_lower in row.get(field, '').lower():
                    results.append(row)
                    break
        
        return results
    
    def get_framework_data(self, framework: str) -> Dict[str, Any]:
        """Get UI component data for a specific framework."""
        stack_dir = self.data_dir / "stacks"
        csv_file = f"{framework.lower()}.csv"
        
        try:
            data = self.load_csv(f"stacks/{csv_file}")
            return {
                "framework": framework,
                "components": data
            }
        except FileNotFoundError:
            return {
                "framework": framework,
                "error": f"No data for framework: {framework}"
            }
    
    def list_available_frameworks(self) -> List[str]:
        """List all available framework stack files."""
        stack_dir = self.data_dir / "stacks"
        frameworks = []
        
        if stack_dir.exists():
            for csv_file in stack_dir.glob("*.csv"):
                frameworks.append(csv_file.stem)
        
        return sorted(frameworks)


def format_csv_as_table(data: List[Dict[str, str]]) -> str:
    """Format CSV data as markdown table."""
    if not data:
        return "No data found."
    
    keys = list(data[0].keys())
    lines = []
    
    # Header
    lines.append("| " + " | ".join(keys) + " |")
    lines.append("|" + "---|" * len(keys))
    
    # Rows
    for row in data:
        values = [row.get(k, "") for k in keys]
        lines.append("| " + " | ".join(values) + " |")
    
    return "\n".join(lines)


if __name__ == "__main__":
    loader = UIUXDataLoader()
    print("Available frameworks:")
    for fw in loader.list_available_frameworks():
        print(f"  - {fw}")
