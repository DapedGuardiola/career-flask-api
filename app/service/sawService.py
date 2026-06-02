from collections import defaultdict
from math import sqrt


def calculate_cbf(careers, criteria=None):
    if criteria is None:
        criteria = {}

    selected_education = criteria.get('education_id')
    selected_skills = set(criteria.get('skill_ids', []))
    selected_specializations = set(criteria.get('specialization_ids', []))
    selected_certification = criteria.get('certification_id')

    def career_vector(career):
        vector = {}
        for item in career.get('educationWeights', []):
            vector[f'education_{item.get("education_id")!s}'] = float(item.get('weight', 0))
        for item in career.get('skillWeights', []):
            vector[f'skill_{item.get("skill_id")!s}'] = float(item.get('weight', 0))
        for item in career.get('specializationWeights', []):
            vector[f'specialization_{item.get("specialization_id")!s}'] = float(item.get('weight', 0))
        for item in career.get('certificationWeights', []):
            vector[f'certification_{item.get("certification_id")!s}'] = float(item.get('weight', 0))
        return vector

    def user_vector():
        vector = {}
        if selected_education not in (None, '', []):
            vector[f'education_{selected_education!s}'] = 1.0
        for skill_id in selected_skills:
            vector[f'skill_{skill_id!s}'] = 1.0
        for specialization_id in selected_specializations:
            vector[f'specialization_{specialization_id!s}'] = 1.0
        if selected_certification not in (None, '', []):
            vector[f'certification_{selected_certification!s}'] = 1.0
        return vector

    user_vec = user_vector()
    if not user_vec:
        return [
            {
                'career_id': career.get('career_id'),
                'score': 0.0,
            }
            for career in careers
        ]

    def dot(a, b):
        return sum(a.get(key, 0.0) * b.get(key, 0.0) for key in a)

    def norm(a):
        return sqrt(sum(value * value for value in a.values()))

    user_norm = norm(user_vec)
    ranked = []

    for career in careers:
        career_id = career.get('career_id')
        career_vec = career_vector(career)
        raw_score = dot(user_vec, career_vec)
        score = 0.0
        if raw_score > 0 and user_norm > 0:
            career_norm = norm(career_vec)
            score = raw_score / (user_norm * career_norm) if career_norm > 0 else 0.0
        ranked.append({
            'career_id': career_id,
            'score': score,
            'raw_score': raw_score,
        })

    ranked.sort(key=lambda item: item['score'], reverse=True)
    return ranked