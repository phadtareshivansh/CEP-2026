"""AI recommendation service with deterministic local fallbacks."""


class GeminiAIService:
    """Service for AI-powered recommendations."""

    def generate_learning_plan(self, user_profile, skills_to_learn, target_career):
        """Generate personalized learning plan"""
        return self._mock_learning_plan(user_profile, skills_to_learn, target_career)

    def _mock_learning_plan(self, user_profile, skills_to_learn, target_career):
        """Mock learning plan generator"""
        weeks_per_skill = 2
        total_weeks = min(8, len(skills_to_learn) * weeks_per_skill)
        hours_per_week = 15 if user_profile.get('experience_level') == 'student' else 10

        weeks = []
        for week in range(1, total_weeks + 1):
            skill_idx = min((week - 1) // weeks_per_skill, len(skills_to_learn) - 1)
            skill = skills_to_learn[skill_idx]

            weeks.append({
                "week": week,
                "focus": skill,
                "topics": [f"Foundation of {skill}", f"Core concepts in {skill}", f"Practical application of {skill}"],
                "resources": [
                    {"type": "course", "name": f"Udemy: {skill} Masterclass", "duration": "40 hours"},
                    {"type": "book", "name": f"{skill} Expert Guide", "pages": 300},
                    {"type": "project", "name": f"Build a {skill} project", "hours": 10}
                ],
                "hours_per_week": hours_per_week,
                "milestones": ["Complete tutorials", "Build small project", "Review and consolidate"]
            })

        return {
            "status": "success",
            "data": {
                "title": f"8-Week Learning Plan: {target_career}",
                "overview": f"A personalized learning journey to develop {', '.join(skills_to_learn)} for a career as {target_career}",
                "total_weeks": total_weeks,
                "total_hours": hours_per_week * total_weeks,
                "skills": skills_to_learn,
                "target_career": target_career,
                "experience_level": user_profile.get('experience_level', 'intermediate'),
                "weeks": weeks,
                "metrics": {
                    "skill_proficiency": "intermediate → advanced",
                    "projects_completed": 3,
                    "real_world_experience": "Yes"
                },
                "tips": [
                    "Dedicate consistent time each week",
                    "Build projects during learning to reinforce concepts",
                    "Join communities of learners in this field",
                    "Practice problem-solving daily",
                    "Review past weeks every 2 weeks"
                ]
            },
            "source": "ai_mock"
        }

    def generate_quiz_questions(self, skill_name, difficulty_level, num_questions=5):
        """Generate custom quiz questions"""
        return self._mock_quiz_questions(skill_name, difficulty_level, num_questions)

    def _mock_quiz_questions(self, skill_name, difficulty_level, num_questions=5):
        """Mock quiz question generator"""
        base_questions = [
            {
                "id": 1,
                "question": f"What is the primary purpose of {skill_name}?",
                "options": {
                    "a": "A foundational concept for building expertise",
                    "b": "An advanced technique rarely used",
                    "c": "A historical reference only",
                    "d": "Not applicable in modern workflows"
                },
                "correct_answer": "a",
                "explanation": "Understanding the purpose is key to learning any skill effectively",
                "skills_tested": [f"{skill_name} - Fundamentals", "Critical thinking"],
                "difficulty": difficulty_level
            },
            {
                "id": 2,
                "question": f"In a real-world scenario, how should you apply {skill_name}?",
                "options": {
                    "a": "Directly without modifications",
                    "b": "With careful modifications based on context",
                    "c": "It cannot be applied practically",
                    "d": "Only in theoretical discussions"
                },
                "correct_answer": "b",
                "explanation": "Real-world applications require adaptation to specific contexts",
                "skills_tested": [f"{skill_name} - Application", "Problem solving"],
                "difficulty": difficulty_level
            },
            {
                "id": 3,
                "question": f"Which best describes best practices for {skill_name}?",
                "options": {
                    "a": "There are no established best practices",
                    "b": "Follow industry standards and adapt as needed",
                    "c": "Always follow the original method",
                    "d": "Practices change every month"
                },
                "correct_answer": "b",
                "explanation": "Best practices evolve but provide good starting points",
                "skills_tested": [f"{skill_name} - Best practices", "Industry knowledge"],
                "difficulty": difficulty_level
            }
        ]

        questions = []
        for index in range(num_questions):
            template = base_questions[index % len(base_questions)].copy()
            template["id"] = index + 1
            if index >= len(base_questions):
                template["question"] = (
                    f"{template['question']} (practice scenario {index + 1})"
                )
            questions.append(template)

        return {
            "status": "success",
            "data": questions,
            "count": len(questions),
            "skill": skill_name,
            "difficulty": difficulty_level,
            "source": "ai_mock"
        }

    def suggest_jobs(self, user_skills, target_careers, user_profile):
        """Get job suggestions"""
        return self._mock_job_suggestions(user_skills, target_careers, user_profile)

    def _mock_job_suggestions(self, user_skills, target_careers, user_profile):
        """Mock job suggestion engine"""
        career_title = target_careers[0] if target_careers else "Technical"

        jobs = [
            {
                "job_title": f"{career_title} Engineer",
                "company_type": "Tech Startup",
                "description": "Lead technical initiatives and mentor junior team members in building scalable products",
                "match_score": 92,
                "required_skills": {skill: "✓ acquired" if skill in user_skills else "○ needed" for skill in ["Problem Solving", "Communication", "Technical Depth"]},
                "salary_range": {"min": 120000, "max": 180000, "currency": "USD"},
                "growth_potential": "High - Clear path to CTO or VP Engineering",
                "learning_curve": "4 weeks",
                "why_good_fit": "Your skill profile aligns excellently with this role. You already have most core requirements."
            },
            {
                "job_title": f"{career_title} Specialist",
                "company_type": "Enterprise",
                "description": "Build and maintain critical systems for large-scale operations with reliability focus",
                "match_score": 85,
                "required_skills": {skill: "✓ acquired" if skill in user_skills else "○ needed" for skill in ["System Design", "Attention to Detail", "Communication"]},
                "salary_range": {"min": 130000, "max": 190000, "currency": "USD"},
                "growth_potential": "Medium - Stable career progression with good compensation",
                "learning_curve": "6 weeks",
                "why_good_fit": "Enterprise experience matches your background and interests"
            },
            {
                "job_title": f"{career_title} Consultant",
                "company_type": "Consulting Firm",
                "description": "Advise clients on technical solutions and help them optimize their operations",
                "match_score": 78,
                "required_skills": {skill: "✓ acquired" if skill in user_skills else "○ needed" for skill in ["Business Acumen", "Communication", "Analytical skills"]},
                "salary_range": {"min": 110000, "max": 170000, "currency": "USD"},
                "growth_potential": "Medium-High - Build client relationships and industry expertise",
                "learning_curve": "8 weeks",
                "why_good_fit": "Your analytical skills position you well for consulting"
            }
        ]

        return {
            "status": "success",
            "data": jobs,
            "count": 3,
            "source": "ai_mock"
        }

    def analyze_skill_gaps(self, user_skills, career_requirements):
        """Analyze skill gaps between user and career"""
        return self._mock_skill_gaps(user_skills, career_requirements)

    def _mock_skill_gaps(self, user_skills, career_requirements):
        """Mock skill gap analysis"""
        user_skill_names = set(user_skills.keys()) if isinstance(user_skills, dict) else set(user_skills or [])
        career_skill_names = set(career_requirements.keys()) if isinstance(career_requirements, dict) else set(career_requirements or [])

        if not career_skill_names:
            career_skill_names = {"Python", "Problem Solving", "System Design", "Communication", "Team Leadership"}

        gaps = list(career_skill_names - user_skill_names)
        quick_wins = [s for s in gaps if s in ["Communication", "Time Management", "Teamwork", "Presentation Skills"]][:2]

        return {
            "status": "success",
            "data": {
                "summary": f"You have {len(user_skill_names)} skills. Your target role requires {len(career_skill_names)} skills. {len(gaps)} gaps to bridge.",
                "gap_score": max(0, 100 - (len(gaps) * 12)),
                "critical_gaps": gaps or ["Leadership", "Strategic thinking"],
                "time_to_competency": f"{max(1, len(gaps) * 3)} weeks",
                "priority_learning": (gaps or ["Priority 1", "Priority 2"])[:5],
                "quick_wins": quick_wins or ["Learn one framework", "Complete a project", "Read industry book"],
                "recommended_resources": {
                    skill: {
                        "courses": ["Udemy", "Coursera", "LinkedIn Learning"],
                        "books": [f"The {skill} Handbook"],
                        "practice": "Build 2-3 real projects using this skill"
                    }
                    for skill in (gaps or ["Leadership"])[:3]
                },
                "motivation": "You're on the right track! With focused effort on these gaps, you can transition successfully. Most people take 2-4 months. You're halfway there!",
                "total_skills_needed": len(career_skill_names),
                "skills_already_have": len(user_skill_names),
                "effort_level": "Medium - 2-3 months of dedicated learning with consistent practice"
            },
            "source": "ai_mock"
        }


# Create singleton instance
ai_service = GeminiAIService()
