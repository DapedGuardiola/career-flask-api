from flask import Blueprint, request, jsonify
from app.service.sawService import calculate_cbf

cbf_bp = Blueprint('cbf', __name__, url_prefix='/cbf')


@cbf_bp.route('/careerRecommendation', methods=['POST'])
def rank():
    data = request.get_json() or {}
    careers = data.get('careers', [])
    criteria = data.get('criteria', {})

    ranked = calculate_cbf(careers, criteria)
    ranked_ids = [item['career_id'] for item in ranked]

    return jsonify({
        'ranked_ids': ranked_ids,
        'ranked': ranked,
    })



# @cbf_bp.route('/similar-movies', methods=['GET'])
# def similar_movies():

#     return jsonify({
#         'message': 'similar movies route active'
#     })