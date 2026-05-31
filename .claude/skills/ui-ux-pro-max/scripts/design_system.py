#!/usr/bin/env python3
"""Design system utilities for UI/UX Pro Max skill."""

import json
from pathlib import Path
from typing import Dict, List, Tuple
from core import UIUXDataLoader


class DesignSystemAnalyzer:
    """Analyze and provide design system recommendations."""
    
    def __init__(self):
        self.loader = UIUXDataLoader()
        self.colors = self.loader.load_csv("colors.csv")
        self.typography = self.loader.load_csv("typography.csv")
        self.styles = self.loader.load_csv("styles.csv")
    
    def recommend_color_palette(self, mood: str) -> List[Dict[str, str]]:
        mood_lower = mood.lower()
        recommendations = []
        for color in self.colors:
            if mood_lower in color.get("mood", "").lower():
                recommendations.append(color)
        return recommendations if recommendations else self.colors[:3]
    
    def recommend_typography(self, use_case: str) -> List[Dict[str, str]]:
        use_case_lower = use_case.lower()
        recommendations = []
        for font in self.typography:
            if use_case_lower in font.get("use_case", "").lower():
                recommendations.append(font)
        return recommendations if recommendations else self.typography[:2]
    
    def recommend_style_approach(self, context: str) -> List[Dict[str, str]]:
        context_lower = context.lower()
        recommendations = []
        for style in self.styles:
            if context_lower in style.get("use_case", "").lower():
                recommendations.append(style)
        return recommendations if recommendations else self.styles[:2]
    
    def get_wcag_compliance_tips(self) -> Dict[str, List[str]]:
        return {
            "color_contrast": [
                "Use minimum 4.5:1 ratio for normal text",
                "Use minimum 3:1 ratio for large text (18pt+)",
                "Test with contrast checker tools",
                "Don't rely on color alone to convey meaning"
            ],
            "keyboard_navigation": [
                "Ensure all interactive elements are keyboard accessible",
                "Use logical tab order",
                "Provide visible focus indicators",
                "Support standard keyboard shortcuts"
            ],
            "screen_readers": [
                "Use semantic HTML elements",
                "Provide descriptive ARIA labels",
                "Use headings for structure",
                "Describe images with alt text"
            ],
            "responsive_design": [
                "Test at all breakpoints",
                "Ensure touch targets are 44x44px minimum",
                "Use relative units for typography",
                "Support zoom up to 200%"
            ]
        }
