from pydantic import BaseModel, Field
from typing import Any, Dict, List, Optional

class ComponentScores(BaseModel):  # storing the ATS score components
    formatting: float
    keywords: float
    content: float
    skill_validation: float
    ats_compatibility: float

class JDComparison(BaseModel):  #storing Job Description comparison results
    match_percentage = float = Field(ge = 0, le = 100)
    semantic_similarity: float = Field(ge = 0, le = 100)
    matched_keywords: List[str]
    missing_keywords: List[str]
    skills_gap: List[str]

class SkillValidationDetails(BaseModel):  # checking whether resume skills are supported
    validated: List[Dict[str, Any]] = Field(default_factory=list)
    unvalidated: List[str] = Field(default_factory=list) #[]
    total: int = 0
    validated_count: int = 0
    validated_pct: float = 0.0

class IssueDetail(BaseModel):  #storing one resume issue in detail
    issue_title: str
    severity_level: str  #	How serious the issue is
    ats_impact: str      #  How it may affect ATS evaluation
    explanation: str     #  Location of the issue in the resume
    where_it_appears: str
    action_items: List[str] = Field(default_factory=list)  # Specific steps to take
    example_improvement: str

class AnalysisResponse(BaseModel):
    ATS_score: float
    component_scores: ComponentScores
    issues_summary: List[str]
    detailed_feedback: List[IssueDetail]
    jd_match_analysis: Optional[JDComparison] = None
    skill_validation_details: Optional[SkillValidationDetails] = None

    ats_score: float
    keyword_match: float = 0.0
    missing_keywords: List[str] = []
    matched_keywords: List[str] = []
    suggestions: List[str] = []
    strengths: List[str] = []
    critical_issues: List[str] = []
    skills: List[str] = []
    jd_comparison: Optional[JDComparison] = None
    warnings: List[str] = []
    interpretation: str = ""