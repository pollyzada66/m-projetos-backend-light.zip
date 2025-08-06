from flask import Blueprint, request, jsonify
from src.models.video import Video, db

video_bp = Blueprint('video', __name__)

@video_bp.route('/videos', methods=['GET'])
def get_videos():
    """Obter todos os vídeos publicados"""
    videos = Video.query.filter_by(published=True).order_by(Video.created_at.desc()).all()
    return jsonify([video.to_dict() for video in videos])

@video_bp.route('/videos/<int:video_id>', methods=['GET'])
def get_video(video_id):
    """Obter um vídeo específico"""
    video = Video.query.get_or_404(video_id)
    return jsonify(video.to_dict())

@video_bp.route('/admin/videos', methods=['GET'])
def get_all_videos():
    """Obter todos os vídeos (incluindo não publicados) - Admin"""
    videos = Video.query.order_by(Video.created_at.desc()).all()
    return jsonify([video.to_dict() for video in videos])

@video_bp.route('/admin/videos', methods=['POST'])
def create_video():
    """Criar um novo vídeo - Admin"""
    data = request.get_json()
    
    video = Video(
        title=data.get('title'),
        description=data.get('description'),
        video_url=data.get('video_url'),
        thumbnail_url=data.get('thumbnail_url'),
        duration=data.get('duration'),
        category=data.get('category'),
        published=data.get('published', False)
    )
    
    db.session.add(video)
    db.session.commit()
    
    return jsonify(video.to_dict()), 201

@video_bp.route('/admin/videos/<int:video_id>', methods=['PUT'])
def update_video(video_id):
    """Atualizar um vídeo - Admin"""
    video = Video.query.get_or_404(video_id)
    data = request.get_json()
    
    video.title = data.get('title', video.title)
    video.description = data.get('description', video.description)
    video.video_url = data.get('video_url', video.video_url)
    video.thumbnail_url = data.get('thumbnail_url', video.thumbnail_url)
    video.duration = data.get('duration', video.duration)
    video.category = data.get('category', video.category)
    video.published = data.get('published', video.published)
    
    db.session.commit()
    
    return jsonify(video.to_dict())

@video_bp.route('/admin/videos/<int:video_id>', methods=['DELETE'])
def delete_video(video_id):
    """Eliminar um vídeo - Admin"""
    video = Video.query.get_or_404(video_id)
    db.session.delete(video)
    db.session.commit()
    
    return jsonify({'message': 'Vídeo eliminado com sucesso'})

