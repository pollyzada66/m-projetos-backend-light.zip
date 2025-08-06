from flask import Blueprint, request, jsonify
from src.models.blog import Blog, db

blog_bp = Blueprint('blog', __name__)

@blog_bp.route('/blogs', methods=['GET'])
def get_blogs():
    """Obter todos os blogs publicados"""
    blogs = Blog.query.filter_by(published=True).order_by(Blog.created_at.desc()).all()
    return jsonify([blog.to_dict() for blog in blogs])

@blog_bp.route('/blogs/<int:blog_id>', methods=['GET'])
def get_blog(blog_id):
    """Obter um blog específico"""
    blog = Blog.query.get_or_404(blog_id)
    return jsonify(blog.to_dict())

@blog_bp.route('/admin/blogs', methods=['GET'])
def get_all_blogs():
    """Obter todos os blogs (incluindo não publicados) - Admin"""
    blogs = Blog.query.order_by(Blog.created_at.desc()).all()
    return jsonify([blog.to_dict() for blog in blogs])

@blog_bp.route('/admin/blogs', methods=['POST'])
def create_blog():
    """Criar um novo blog - Admin"""
    data = request.get_json()
    
    blog = Blog(
        title=data.get('title'),
        content=data.get('content'),
        summary=data.get('summary'),
        image_url=data.get('image_url'),
        author=data.get('author', 'M Projetos'),
        published=data.get('published', False)
    )
    
    db.session.add(blog)
    db.session.commit()
    
    return jsonify(blog.to_dict()), 201

@blog_bp.route('/admin/blogs/<int:blog_id>', methods=['PUT'])
def update_blog(blog_id):
    """Atualizar um blog - Admin"""
    blog = Blog.query.get_or_404(blog_id)
    data = request.get_json()
    
    blog.title = data.get('title', blog.title)
    blog.content = data.get('content', blog.content)
    blog.summary = data.get('summary', blog.summary)
    blog.image_url = data.get('image_url', blog.image_url)
    blog.author = data.get('author', blog.author)
    blog.published = data.get('published', blog.published)
    
    db.session.commit()
    
    return jsonify(blog.to_dict())

@blog_bp.route('/admin/blogs/<int:blog_id>', methods=['DELETE'])
def delete_blog(blog_id):
    """Eliminar um blog - Admin"""
    blog = Blog.query.get_or_404(blog_id)
    db.session.delete(blog)
    db.session.commit()
    
    return jsonify({'message': 'Blog eliminado com sucesso'})

