"""
Skill Extractor Module
Uses NLP techniques to find skills in text
"""

import json
import re
from fuzzywuzzy import fuzz, process


class SkillExtractor:
    """Extract skills using keyword matching and pattern recognition."""
    
    def __init__(self, skills_db_path="data\\skills_database.json"):
        """
        Load the skills database.
        
        The database is a JSON file with skills organized by category.
        """
        # Load skills from JSON file
        with open(skills_db_path, 'r') as f:
            self.skills_db = json.load(f)
        
        # Create a flat list of ALL skills for matching
        self.all_skills = []
        for category, skills in self.skills_db.items():
            self.all_skills.extend(skills)
        
        print(f"Loaded {len(self.all_skills)} skills from {len(self.skills_db)} categories")
    
    def extract_skills(self, text):
        """
        Main extraction method - finds skills in text.
        
        How it works:
        1. Convert text to lowercase for matching
        2. Use regex to find each skill
        3. Remove duplicates
        4. Categorize skills
        
        Args:
            text: Resume or job description text
        
        Returns:
            Dictionary with matched_skills and skill_categories
        """
        # Method 1: Keyword matching (most reliable)
        matched_skills = self._keyword_matching(text)
        
        # Remove duplicates (case-insensitive)
        matched_skills = list(set([s.lower() for s in matched_skills]))
        
        # Organize by category
        skill_categories = self._categorize_skills(matched_skills)
        
        return {
            'matched_skills': matched_skills,
            'skill_categories': skill_categories
        }
    
    def _keyword_matching(self, text):
        """
        Find skills using exact keyword matching.
        
        This uses REGEX (Regular Expressions) to find skills.
        
        Example:
            Text: "I know Python and Machine Learning"
            Pattern: \bpython\b (word boundary + python + word boundary)
            Match: "Python" found!
        """
        text_lower = text.lower()
        matched = []
        
        for skill in self.all_skills:
            # Create regex pattern with word boundaries
            # \b means "word boundary" - prevents partial matches
            # Example: \bmachine learning\b matches "Machine Learning"
            # but not "submachine learning" or "machine learnings"
            pattern = r'\b' + re.escape(skill.lower()) + r'\b'
            
            if re.search(pattern, text_lower):
                matched.append(skill)
        
        return matched
    
    def _categorize_skills(self, skills):
        """
        Organize skills by category (AI_ML, Programming, etc.)
        
        Returns:
            Dictionary mapping categories to lists of skills
        """
        categorized = {}
        
        for skill in skills:
            # Check which category this skill belongs to
            for category, category_skills in self.skills_db.items():
                category_skills_lower = [s.lower() for s in category_skills]
                
                if skill.lower() in category_skills_lower:
                    # Add to this category
                    if category not in categorized:
                        categorized[category] = []
                    categorized[category].append(skill)
        
        return categorized


# Test code
if __name__ == "__main__":
    print("\n=== Testing Skill Extractor ===\n")
    
    # Create extractor
    extractor = SkillExtractor()
    
    # Test with sample text
    sample_text = """
    Experienced Python developer with expertise in Machine Learning 
    and Deep Learning. Proficient in TensorFlow, PyTorch, and Scikit-learn.
    Strong background in data analysis using Pandas and NumPy.
    Built web applications using Django and React.
    """
    
    # Extract skills
    result = extractor.extract_skills(sample_text)
    
    # Print results
    print(f"\n Found {len(result['matched_skills'])} skills:\n")
    for skill in result['matched_skills']:
        print(f"  • {skill}")
    
    print("\n Organized by category:\n")
    for category, skills in result['skill_categories'].items():
        print(f"  {category}: {', '.join(skills)}")
    
    print("\n=== Test Complete ===\n")