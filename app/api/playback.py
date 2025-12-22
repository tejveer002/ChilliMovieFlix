# app/api/playback.py
from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import ContentItem, ContentAsset
from app.storage import generate_presigned_url

bp = Blueprint('playback', __name__)

@bp.route('/content/<content_id>/entitlement', methods=['POST'])
@jwt_required()
def entitlement(content_id):
    user_id = get_jwt_identity()
    # TODO: check subscription, rights, concurrent sessions...
    asset = ContentAsset.query.filter_by(content_id=content_id, asset_type='hls_master').first_or_404()
    url = generate_presigned_url(asset.url, expires_in=300)
    return jsonify({'manifest_url': url})