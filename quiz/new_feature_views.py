"""Views for AI recommendations, user analytics, and the job marketplace."""

from django.contrib.auth.decorators import login_required
from django.core.exceptions import ObjectDoesNotExist
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.utils import timezone
from django.views.decorators.http import require_GET

from .ai_service import ai_service
from .models import Assessment, Career, Skill


LOGIN_URL = 'quiz:login'
DEFAULT_SKILLS = ['Python', 'Problem Solving', 'Communication']
DEFAULT_CAREERS = ['Data Scientist', 'Software Developer', 'Product Manager']


def error_response(message, status=400):
    return JsonResponse({'status': 'error', 'message': message}, status=status)


def generated_at():
    return timezone.now().isoformat()


def get_user_profile(user):
    try:
        return user.profile
    except ObjectDoesNotExist:
        return None


def get_profile_data(user):
    profile = get_user_profile(user)
    return {
        'experience_level': getattr(profile, 'experience_level', 'student'),
        'current_role': getattr(profile, 'current_role', 'Not specified'),
        'location': getattr(profile, 'location', 'Remote'),
    }


def parse_skill_ids(raw_value):
    if not raw_value:
        return []

    try:
        return [
            int(value.strip())
            for value in raw_value.split(',')
            if value.strip()
        ]
    except ValueError:
        raise ValueError('Invalid skill IDs format. Use comma-separated numbers.')


def parse_count(raw_value, default=5, maximum=20):
    try:
        count = int(raw_value or default)
    except (TypeError, ValueError):
        return default

    return max(1, min(count, maximum))


def get_latest_assessment(user):
    return Assessment.objects.filter(user=user).order_by('-completed_at').first()


def get_user_skill_names(user):
    return list(user.skills.values_list('skill__name', flat=True).distinct())


@login_required(login_url=LOGIN_URL)
@require_GET
def ai_learning_plan(request):
    """Generate a personalized learning plan."""
    target_career_id = request.GET.get('career')

    try:
        skill_ids = parse_skill_ids(request.GET.get('skills', ''))
    except ValueError as exc:
        return error_response(str(exc))

    if not skill_ids or not target_career_id:
        return error_response('skills and career parameters are required')

    target_career = get_object_or_404(Career, id=target_career_id)
    skills_to_learn = list(
        Skill.objects.filter(id__in=skill_ids).values_list('name', flat=True)
    ) or DEFAULT_SKILLS

    learning_plan = ai_service.generate_learning_plan(
        get_profile_data(request.user),
        skills_to_learn,
        target_career.title
    )

    if learning_plan['status'] != 'success':
        return JsonResponse(learning_plan, status=502)

    return render(request, 'ai/learning_plan.html', {
        'learning_plan': learning_plan['data'],
        'target_career': target_career.title,
        'skills': skills_to_learn,
        'generated_at': generated_at(),
    })


@login_required(login_url=LOGIN_URL)
@require_GET
def ai_quiz_generator(request):
    """Generate practice quiz questions for a skill."""
    skill_id = request.GET.get('skill')
    difficulty = request.GET.get('difficulty', 'intermediate')
    num_questions = parse_count(request.GET.get('count'), default=5)

    if not skill_id:
        return error_response('skill parameter is required')

    skill = get_object_or_404(Skill, id=skill_id)
    questions = ai_service.generate_quiz_questions(
        skill.name,
        difficulty,
        num_questions
    )

    if questions['status'] != 'success':
        return JsonResponse(questions, status=502)

    return render(request, 'ai/quiz_practice.html', {
        'skill': skill.name,
        'difficulty': difficulty,
        'questions': questions['data'],
        'generated_at': generated_at(),
    })


@login_required(login_url=LOGIN_URL)
@require_GET
def ai_job_suggestions(request):
    """Return AI-powered job suggestions based on the user's profile."""
    user = request.user
    user_skills = get_user_skill_names(user)
    latest_assessment = get_latest_assessment(user)

    if latest_assessment:
        target_careers = list(
            Career.objects.filter(primary_category=latest_assessment.top_category)
            .values_list('title', flat=True)[:3]
        ) or [latest_assessment.top_category]
    else:
        target_careers = DEFAULT_CAREERS

    suggestions = ai_service.suggest_jobs(
        user_skills or DEFAULT_SKILLS,
        target_careers,
        get_profile_data(user)
    )

    if suggestions['status'] != 'success':
        return JsonResponse(suggestions, status=502)

    return JsonResponse({
        'status': 'success',
        'user_skills': user_skills,
        'target_careers': target_careers,
        'suggestions': suggestions['data'],
        'generated_at': generated_at(),
    })


@login_required(login_url=LOGIN_URL)
@require_GET
def ai_skill_gap_analysis(request):
    """Analyze gaps between the user's skills and a target career."""
    career_id = request.GET.get('career')

    if not career_id:
        return error_response('career parameter is required')

    user = request.user
    target_career = get_object_or_404(Career, id=career_id)

    user_skills = {
        user_skill.skill.name: user_skill.proficiency_level or 'beginner'
        for user_skill in user.skills.select_related('skill')
    }
    career_requirements = {
        skill.name: skill.difficulty_level or 'intermediate'
        for skill in target_career.required_skills.all()
    } or {'Python': 'intermediate', 'Problem Solving': 'advanced'}

    analysis = ai_service.analyze_skill_gaps(
        user_skills or {'General Skills': 'beginner'},
        career_requirements
    )

    if analysis['status'] != 'success':
        return JsonResponse(analysis, status=502)

    return JsonResponse({
        'status': 'success',
        'target_career': target_career.title,
        'user_skills_count': len(user_skills),
        'analysis': analysis['data'],
        'generated_at': generated_at(),
    })


@login_required(login_url=LOGIN_URL)
def ai_recommendations_dashboard(request):
    """Show AI recommendation entry points and user context."""
    latest_assessment = get_latest_assessment(request.user)
    recommended_careers = (
        Career.objects.filter(primary_category=latest_assessment.top_category)[:5]
        if latest_assessment
        else []
    )

    return render(request, 'ai/recommendations_dashboard.html', {
        'latest_assessment': latest_assessment,
        'recommended_careers': recommended_careers,
        'user_skills': request.user.skills.select_related('skill')[:10],
    })


@login_required(login_url=LOGIN_URL)
def analytics_dashboard(request):
    """Show the user's learning and activity metrics."""
    user = request.user
    assessments = Assessment.objects.filter(user=user)
    all_scores = []

    for assessment in assessments:
        if isinstance(assessment.scores, dict):
            all_scores.extend(assessment.scores.values())

    average_score = sum(all_scores) / len(all_scores) if all_scores else 0

    return render(request, 'analytics/dashboard.html', {
        'total_skills': user.skills.count(),
        'assessments_completed': assessments.count(),
        'average_assessment_score': round(average_score, 1),
        'forum_posts': user.forum_posts.count(),
    })


@login_required(login_url=LOGIN_URL)
def job_marketplace(request):
    """Show the job marketplace shell and user skill context."""
    user_skills = get_user_skill_names(request.user)

    return render(request, 'jobs/marketplace.html', {
        'user_skills': user_skills,
        'total_skills': len(user_skills),
    })
