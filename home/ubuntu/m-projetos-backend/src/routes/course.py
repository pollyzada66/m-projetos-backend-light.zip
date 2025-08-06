from flask import Blueprint, request, jsonify
from src.models.course import Course, db

course_bp = Blueprint('course', __name__)

@course_bp.route('/courses', methods=['GET'])
def get_courses():
    """Obter todos os cursos/e-books publicados"""
    courses = Course.query.filter_by(published=True).order_by(Course.created_at.desc()).all()
    return jsonify([course.to_dict() for course in courses])

@course_bp.route('/courses/<int:course_id>', methods=['GET'])
def get_course(course_id):
    """Obter um curso/e-book específico"""
    course = Course.query.get_or_404(course_id)
    return jsonify(course.to_dict())

@course_bp.route('/courses/featured', methods=['GET'])
def get_featured_courses():
    """Obter cursos/e-books em destaque"""
    courses = Course.query.filter_by(published=True, featured=True).order_by(Course.created_at.desc()).all()
    return jsonify([course.to_dict() for course in courses])

@course_bp.route('/admin/courses', methods=['GET'])
def get_all_courses():
    """Obter todos os cursos/e-books (incluindo não publicados) - Admin"""
    courses = Course.query.order_by(Course.created_at.desc()).all()
    return jsonify([course.to_dict() for course in courses])

@course_bp.route('/admin/courses', methods=['POST'])
def create_course():
    """Criar um novo curso/e-book - Admin"""
    data = request.get_json()
    
    course = Course(
        title=data.get('title'),
        description=data.get('description'),
        price=data.get('price'),
        type=data.get('type'),
        content_url=data.get('content_url'),
        cover_image_url=data.get('cover_image_url'),
        duration=data.get('duration'),
        pages=data.get('pages'),
        category=data.get('category'),
        level=data.get('level'),
        published=data.get('published', False),
        featured=data.get('featured', False)
    )
    
    db.session.add(course)
    db.session.commit()
    
    return jsonify(course.to_dict()), 201

@course_bp.route('/admin/courses/<int:course_id>', methods=['PUT'])
def update_course(course_id):
    """Atualizar um curso/e-book - Admin"""
    course = Course.query.get_or_404(course_id)
    data = request.get_json()
    
    course.title = data.get('title', course.title)
    course.description = data.get('description', course.description)
    course.price = data.get('price', course.price)
    course.type = data.get('type', course.type)
    course.content_url = data.get('content_url', course.content_url)
    course.cover_image_url = data.get('cover_image_url', course.cover_image_url)
    course.duration = data.get('duration', course.duration)
    course.pages = data.get('pages', course.pages)
    course.category = data.get('category', course.category)
    course.level = data.get('level', course.level)
    course.published = data.get('published', course.published)
    course.featured = data.get('featured', course.featured)
    
    db.session.commit()
    
    return jsonify(course.to_dict())

@course_bp.route('/admin/courses/<int:course_id>', methods=['DELETE'])
def delete_course(course_id):
    """Eliminar um curso/e-book - Admin"""
    course = Course.query.get_or_404(course_id)
    db.session.delete(course)
    db.session.commit()
    
    return jsonify({'message': 'Curso/E-book eliminado com sucesso'})

