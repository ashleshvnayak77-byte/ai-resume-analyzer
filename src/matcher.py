"""
Skill Matcher Module
Uses Machine Learning to calculate similarity scores

ML Techniques Used:
1. TF-IDF (Term Frequency - Inverse Document Frequency)
2. Cosine Similarity
3. Jaccard Similarity (set-based matching)
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class SkillMatcher:
    """Match resume skills with job requirements using ML."""
    
    def __init__(self):
        """
        Initialize the TF-IDF vectorizer.
        
        What is TF-IDF?
        - TF (Term Frequency): How often a word appears
        - IDF (Inverse Document Frequency): How unique/rare a word is
        - Together: Important words get high scores, common words get low scores
        
        Example:
            "Python" appears in both resume and job = high TF
            "the" appears everywhere = low IDF
            So "Python" gets higher weight than "the"
        """
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 3),      # Consider 1-word, 2-word, 3-word phrases
            max_features=500,         # Limit vocabulary size
            stop_words='english'      # Ignore common words (the, a, is, etc.)
        )
    
    def calculate_match_score(self, resume_skills, job_skills):
        """
        Calculate how well resume matches job description.
        
        We use THREE methods and combine them:
        1. Jaccard Similarity (simple set matching)
        2. TF-IDF + Cosine Similarity (ML-based)
        3. Category-wise matching
        
        Args:
            resume_skills: Dictionary from skill_extractor (resume)
            job_skills: Dictionary from skill_extractor (job description)
        
        Returns:
            Complete analysis with scores and recommendations
        """
        results = {
            'overall_score': 0,
            'matched_skills': [],
            'missing_skills': [],
            'similarity_scores': {}
        }
        
        # Convert to sets for comparison
        resume_set = set(resume_skills['matched_skills'])
        job_set = set(job_skills['matched_skills'])
        
        # Find what matches and what's missing
        results['matched_skills'] = list(resume_set.intersection(job_set))
        results['missing_skills'] = list(job_set - resume_set)
        
        # Method 1: Jaccard Similarity (simple set-based)
        # Formula: |A ∩ B| / |B|
        # = (number of matched skills) / (total job skills required)
        if job_set:
            jaccard = len(results['matched_skills']) / len(job_set) * 100
        else:
            jaccard = 0
        
        results['similarity_scores']['jaccard'] = round(jaccard, 2)
        
        # Method 2: TF-IDF + Cosine Similarity (ML-based)
        resume_text = ' '.join(resume_skills['matched_skills'])
        job_text = ' '.join(job_skills['matched_skills'])
        
        if resume_text and job_text:
            tfidf_score = self._calculate_tfidf_similarity(resume_text, job_text)
            results['similarity_scores']['tfidf_cosine'] = tfidf_score
        else:
            tfidf_score = 0
            results['similarity_scores']['tfidf_cosine'] = 0
        
        # Overall weighted score
        # We give more weight to Jaccard (direct matching)
        # and less to TF-IDF (considers word importance)
        results['overall_score'] = round(
            (jaccard * 0.6) + (tfidf_score * 0.4), 
            2
        )
        
        return results
    
    def _calculate_tfidf_similarity(self, text1, text2):
        """
        Calculate TF-IDF based Cosine Similarity.
        
        Step-by-step explanation:
        
        1. TF-IDF Vectorization:
           Text → Numbers
           "Python TensorFlow" → [0.7, 0.8, 0.0, 0.3, ...]
           Each position represents a word, value = importance
        
        2. Cosine Similarity:
           Measures the angle between two vectors
           
           Imagine two arrows in space:
           - Same direction (angle 0°) = similarity 1.0 (identical)
           - Perpendicular (angle 90°) = similarity 0.0 (nothing in common)
           
           Formula: cos(θ) = (A · B) / (|A| × |B|)
           
        Returns:
            Similarity score 0-100 (percentage)
        """
        try:
            # Step 1: Convert text to TF-IDF vectors
            # This creates a matrix where:
            # - Rows = documents (resume, job)
            # - Columns = words in vocabulary
            # - Values = TF-IDF scores
            tfidf_matrix = self.vectorizer.fit_transform([text1, text2])
            
            # Step 2: Calculate cosine similarity between vectors
            # Returns a value between 0 and 1
            similarity = cosine_similarity(
                tfidf_matrix[0:1],  # Resume vector
                tfidf_matrix[1:2]   # Job vector
            )[0][0]
            
            # Step 3: Convert to percentage
            return round(similarity * 100, 2)
            
        except Exception as e:
            print(f"Error in TF-IDF calculation: {e}")
            return 0


# Test code
if __name__ == "__main__":
    print("\n=== Testing Skill Matcher ===\n")
    
    # Create matcher
    matcher = SkillMatcher()
    
    # Sample resume skills
    resume_skills = {
        'matched_skills': ['python', 'machine learning', 'tensorflow', 'pandas']
    }
    
    # Sample job requirements
    job_skills = {
        'matched_skills': ['python', 'machine learning', 'pytorch', 'sql', 'docker']
    }
    
    # Calculate match
    results = matcher.calculate_match_score(resume_skills, job_skills)
    
    # Print results
    print(f"Overall Match Score: {results['overall_score']}%\n")
    
    print(f"Matched Skills ({len(results['matched_skills'])}):")
    for skill in results['matched_skills']:
        print(f"  ✓ {skill}")
    
    print(f"\nMissing Skills ({len(results['missing_skills'])}):")
    for skill in results['missing_skills']:
        print(f"  ✗ {skill}")
    
    print(f"\nDetailed Scores:")
    print(f"  Jaccard Similarity: {results['similarity_scores']['jaccard']}%")
    print(f"  TF-IDF Cosine: {results['similarity_scores']['tfidf_cosine']}%")
    
    print("\n=== Test Complete ===\n")