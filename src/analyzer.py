"""
Gap Analyzer Module
Orchestrates the complete skill gap analysis workflow
"""

from src.parser import ResumeParser
from src.skill_extractor import SkillExtractor
from src.matcher import SkillMatcher


class GapAnalyzer:
    """Main analyzer that runs the complete pipeline."""
    
    def __init__(self):
        """Initialize all components."""
        self.skill_extractor = SkillExtractor()
        self.matcher = SkillMatcher()
    
    def analyze(self, resume_path, job_description_text):
        """
        Run complete skill gap analysis.
        
        Args:
            resume_path: Path to resume file (PDF or DOCX)
            job_description_text: Job description as string
        
        Returns:
            Complete analysis report dictionary
        """
        # Step 1: Parse resume
        parser = ResumeParser(resume_path)
        resume_text = parser.parse()
        
        # Step 2: Extract skills from resume
        resume_skills = self.skill_extractor.extract_skills(resume_text)
        
        # Step 3: Extract skills from job description
        job_skills = self.skill_extractor.extract_skills(job_description_text)
        
        # Step 4: Match and calculate scores
        match_results = self.matcher.calculate_match_score(resume_skills, job_skills)
        
        # Return complete analysis
        return {
            'resume_skills': resume_skills,
            'job_skills': job_skills,
            'match_results': match_results
        }
    
    def print_report(self, analysis):
        """
        Print a formatted analysis report.
        
        Args:
            analysis: Dictionary returned from analyze()
        """
        print("\n" + "="*60)
        print("  📊 SKILL GAP ANALYSIS REPORT")
        print("="*60 + "\n")
        
        results = analysis['match_results']
        resume_skills = analysis['resume_skills']
        job_skills = analysis['job_skills']
        
        # Overall Score
        score = results['overall_score']
        print(f"🎯 Overall Match Score: {score}%")
        
        # Score interpretation
        if score >= 80:
            print("   ✨ Excellent match! You're well-qualified.\n")
        elif score >= 60:
            print("   👍 Good match! Focus on missing skills to improve.\n")
        elif score >= 40:
            print("   📚 Moderate match. Upskilling recommended.\n")
        else:
            print("   ⚠️  Significant skill gap. Consider gaining more experience.\n")
        
        # Detailed Scores
        print("📈 Similarity Metrics:")
        print(f"   Jaccard Similarity:  {results['similarity_scores']['jaccard']}%")
        print(f"   TF-IDF Cosine:       {results['similarity_scores']['tfidf_cosine']}%\n")
        
        # Skills Summary
        print(f"📊 Skills Summary:")
        print(f"   Resume Skills:    {len(resume_skills['matched_skills'])}")
        print(f"   Required Skills:  {len(job_skills['matched_skills'])}")
        print(f"   ✓ Matched:        {len(results['matched_skills'])}")
        print(f"   ✗ Missing:        {len(results['missing_skills'])}\n")
        
        # Matched Skills
        if results['matched_skills']:
            print(f"✅ Skills You Have ({len(results['matched_skills'])}):")
            for skill in sorted(results['matched_skills']):
                print(f"   • {skill}")
            print()
        
        # Missing Skills
        if results['missing_skills']:
            print(f"❌ Skills You Need ({len(results['missing_skills'])}):")
            for skill in sorted(results['missing_skills']):
                print(f"   • {skill}")
            print()
        
        # Recommendations
        print("\n" + "="*60)
        print("  💡 RECOMMENDATIONS")
        print("="*60 + "\n")
        
        if results['missing_skills']:
            print("Focus on learning these skills to improve your match:\n")
            for i, skill in enumerate(sorted(results['missing_skills'])[:5], 1):
                print(f"   {i}. {skill}")
            
            if len(results['missing_skills']) > 5:
                print(f"   ... and {len(results['missing_skills']) - 5} more")
        else:
            print("🎉 Great! You have all required skills!")
        
        print("\n" + "="*60 + "\n")


# Test code
if __name__ == "__main__":
    print("\n=== Testing Gap Analyzer ===\n")
    
    job_desc = """
    Machine Learning Engineer
    
    Requirements:
    - Python programming
    - Machine Learning
    - TensorFlow or PyTorch
    - SQL databases
    """
    
    print("Sample job description loaded.")
    print("To test fully, you need a resume file (PDF or DOCX).")
    print("\nAnalyzer is ready to use!")
    print("\n=== Test Complete ===\n")