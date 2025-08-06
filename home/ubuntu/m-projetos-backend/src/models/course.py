from src.models.user import db
from datetime import datetime

class Course(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    description = db.Column(db.Text, nullable=False)
    price = db.Column(db.Float, nullable=False)
    type = db.Column(db.String(50), nullable=False)  # 'course' ou 'ebook'
    content_url = db.Column(db.String(500), nullable=True)  # URL do arquivo ou conteúdo
    cover_image_url = db.Column(db.String(500), nullable=True)
    duration = db.Column(db.String(50), nullable=True)  # Para cursos
    pages = db.Column(db.Integer, nullable=True)  # Para e-books
    category = db.Column(db.String(100), nullable=True)
    level = db.Column(db.String(50), nullable=True)  # Iniciante, Intermediário, Avançado
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    published = db.Column(db.Boolean, default=False)
    featured = db.Column(db.Boolean, default=False)
    
    def to_dict(self):
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'price': self.price,
            'type': self.type,
            'content_url': self.content_url,
            'cover_image_url': self.cover_image_url,
            'duration': self.duration,
            'pages': self.pages,
            'category': self.category,
            'level': self.level,
            'created_at': self.created_at.isoformat() if self.created_at else None,
            'updated_at': self.updated_at.isoformat() if self.updated_at else None,
            'published': self.published,
            'featured': self.featured
        }

