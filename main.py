"""
AI Resume Skill Gap Analyzer
Main CLI Interface
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, 'src')

from analyzer import GapAnalyzer


def main():
    """Main entry point for the CLI."""
    
    parser = argparse.ArgumentParser(
        description='AI Resume Skill Gap Analyzer',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python main.py --resume resume.pdf --job job.txt
  python main.py -r resume.docx -j job.txt
        """
    )
    
    parser.add_argument('--resume', '-r', required=True, help='Path to resume (PDF/DOCX)')
    parser.add_argument('--job', '-j', required=True, help='Path to job description (TXT)')
    
    args = parser.parse_args()
    
    resume_path = Path(args.resume)
    if not resume_path.exists():
        print(f"❌ Error: Resume not found: {args.resume}")
        sys.exit(1)
    
    job_path = Path(args.job)
    if not job_path.exists():
        print(f"❌ Error: Job file not found: {args.job}")
        sys.exit(1)
    
    try:
        with open(job_path, 'r', encoding='utf-8') as f:
            job_text = f.read()
    except Exception as e:
        print(f"❌ Error reading job file: {str(e)}")
        sys.exit(1)
    
    try:
        analyzer = GapAnalyzer()
        report = analyzer.analyze(str(resume_path), job_text)
        analyzer.print_report(report)
        
        print("✅ Analysis complete!")
        
    except Exception as e:
        print(f"❌ Analysis failed: {str(e)}")
        import traceback
        traceback.print_exc()
        sys.exit(1)


if __name__ == "__main__":
    main()