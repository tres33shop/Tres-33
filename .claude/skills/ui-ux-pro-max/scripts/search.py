#!/usr/bin/env python3
"""Search utilities for UI/UX Pro Max skill."""

import json
from typing import List, Dict, Tuple
from core import UIUXDataLoader, format_csv_as_table


class UIUXSearch:
    """Search and filter UI/UX data."""
    
    def __init__(self):
        self.loader = UIUXDataLoader()
    
    def search_components(self, query: str, framework: str = None) -> Dict[str, any]:
        results = {}
        if framework:
            try:
                data = self.loader.search_data(f"stacks/{framework.lower()}.csv", query)
                results[framework] = data
            except FileNotFoundError:
                results["error"] = f"Framework not found: {framework}"
        else:
            frameworks = self.loader.list_available_frameworks()
            for fw in frameworks:
                try:
                    data = self.loader.search_data(f"stacks/{fw}.csv", query)
                    if data:
                        results[fw] = data
                except:
                    pass
        return results
    
    def search_colors(self, query: str) -> List[Dict[str, str]]:
        return self.loader.search_data("colors.csv", query, ["color_type", "mood"])
    
    def search_typography(self, query: str) -> List[Dict[str, str]]:
        return self.loader.search_data("typography.csv", query, ["font_category", "use_case"])
    
    def search_patterns(self, query: str) -> Dict[str, List[Dict[str, str]]]:
        results = {}
        pattern_files = ["landing.csv", "products.csv", "charts.csv", "web-interface.csv", "ux-guidelines.csv"]
        for filename in pattern_files:
            try:
                data = self.loader.search_data(filename, query)
                if data:
                    results[filename.replace(".csv", "")] = data
            except:
                pass
        return results
    
    def get_design_guidelines(self, topic: str) -> List[Dict[str, str]]:
        data = self.loader.load_csv("ux-guidelines.csv")
        return [row for row in data if topic.lower() in row.get("guideline", "").lower()]
    
    def format_search_results(self, results: Dict[str, any]) -> str:
        output = []
        for key, data in results.items():
            if isinstance(data, list) and data:
                output.append(f"\n### {key}")
                output.append(format_csv_as_table(data))
            elif isinstance(data, dict):
                for subkey, subdata in data.items():
                    if isinstance(subdata, list) and subdata:
                        output.append(f"\n### {subkey}")
                        output.append(format_csv_as_table(subdata))
        return "\n".join(output) if output else "No results found."
