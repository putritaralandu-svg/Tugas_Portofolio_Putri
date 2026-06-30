from flask import Blueprint, jsonify, request

from model import Database

utama_bp = Blueprint('utama', __name__)


def _safe_rows(db, query, params=()):
    try:
        return db.execute_query(query, params, fetch=True) or []
    except Exception:
        return []


def _normalize_skills(rows):
    return [{
        'nama_skill': row.get('nama_skill') or row.get('name') or row.get('skill_name') or '',
        'icon_class': row.get('icon_class') or row.get('icon') or 'fas fa-code'
    } for row in rows]


def _normalize_experiences(rows):
    return [{
        'posisi': row.get('posisi') or row.get('title') or row.get('nama_posisi') or '',
        'perusahaan': row.get('perusahaan') or row.get('company') or '',
        'durasi': row.get('durasi') or row.get('duration') or '',
        'deskripsi': row.get('deskripsi') or row.get('description') or ''
    } for row in rows]


def _normalize_projects(rows):
    return [{
        'judul': row.get('judul') or row.get('title') or '',
        'deskripsi': row.get('deskripsi') or row.get('description') or '',
        'gambar_url': row.get('gambar_url') or row.get('image_url') or '',
        'link_project': row.get('link_project') or row.get('link') or ''
    } for row in rows]


@utama_bp.route('/main-profile', methods=['GET'])
def main_profile():
    try:
        db = Database()
        profile_rows = _safe_rows(db, "SELECT * FROM profiles ORDER BY id DESC LIMIT 1")
        profile_row = profile_rows[0] if profile_rows else {}

        skills = _normalize_skills(_safe_rows(db, "SELECT * FROM skills ORDER BY id DESC LIMIT 10"))
        experiences = _normalize_experiences(_safe_rows(db, "SELECT * FROM experiences ORDER BY id DESC LIMIT 10"))
        projects = _normalize_projects(_safe_rows(db, "SELECT * FROM projects ORDER BY id DESC LIMIT 10"))

        public_profile = {
            'nama_lengkap': profile_row.get('nama_lengkap') or profile_row.get('name') or profile_row.get('nama') or 'Putri Delasia Taralandu',
            'prodi': profile_row.get('prodi') or 'Sistem Informasi',
            'universitas': profile_row.get('universitas') or 'Universitas Kristen Satya Wacana',
            'fakultas': profile_row.get('fakultas') or 'Teknologi Informasi',
            'semester': profile_row.get('semester') or '7',
            'alamat': profile_row.get('alamat') or 'Salatiga, Indonesia',
            'foto_url': profile_row.get('foto_url') or profile_row.get('image_url') or '',
            'email': profile_row.get('email') or 'putri@example.com',
            'skills': [
                {'nama_skill': 'Python', 'icon_class': 'fab fa-python'},
                {'nama_skill': 'SQL & Database', 'icon_class': 'fas fa-database'},
                {'nama_skill': 'Flask / Backend', 'icon_class': 'fas fa-server'},
                {'nama_skill': 'HTML & CSS', 'icon_class': 'fab fa-html5'},
                {'nama_skill': 'JavaScript', 'icon_class': 'fab fa-js'},
                {'nama_skill': 'Git & GitHub', 'icon_class': 'fab fa-github'}
            ],
            'experiences': [
                {
                    'posisi': 'Mahasiswa Sistem Informasi',
                    'perusahaan': 'Universitas Kristen Satya Wacana',
                    'durasi': '2024 - Sekarang',
                    'deskripsi': 'Mempelajari dasar-dasar ilmu komputer, algoritma, struktur data, basis data, dan rekayasa perangkat lunak. Aktif dalam berbagai proyek akademik berbasis web.'
                }
            ],
            'projects': [
                {
                    'judul': 'Sistem Manajemen Inventaris',
                    'deskripsi': 'Aplikasi web untuk melacak stok barang masuk dan keluar dengan laporan bulanan otomatis.',
                    'gambar_url': '',
                    'link_project': ''
                }
            ],
            'about_title': 'Backend Developer & Python Enthusiast',
            'about_description': 'Saya memiliki ketertarikan yang besar dalam merancang arsitektur backend yang solid, mengelola database, dan membangun API yang handal. Saya percaya bahwa kode yang baik adalah kode yang tidak hanya berfungsi, tetapi juga mudah dibaca dan dipelihara. Selain coding, saya juga terus belajar tentang best practices dalam pengembangan perangkat lunak, clean code, dan sistem desain.'
        }

        return jsonify({'success': True, 'data': public_profile}), 200
    except Exception as exc:
        return jsonify({'success': True, 'data': {
            'nama_lengkap': 'Putri Delasia Taralandu',
            'prodi': 'Sistem Informasi',
            'universitas': 'Universitas Kristen Satya Wacana',
            'fakultas': 'Teknologi Informasi',
            'semester': '7',
            'alamat': 'Salatiga, Indonesia',
            'foto_url': '',
            'email': 'putri@example.com',
            'skills': [],
            'experiences': [],
            'projects': [],
            'about_title': 'Backend Developer & Python Enthusiast',
            'about_description': 'Saya memiliki ketertarikan yang besar dalam merancang arsitektur backend yang solid, mengelola database, dan membangun API yang handal. Saya percaya bahwa kode yang baik adalah kode yang tidak hanya berfungsi, tetapi juga mudah dibaca dan dipelihara. Selain coding, saya juga terus belajar tentang best practices dalam pengembangan perangkat lunak, clean code, dan sistem desain.',
            'error': str(exc)
        }}), 200


@utama_bp.route('/contact', methods=['POST'])
def contact():
    data = request.get_json(silent=True) or {}
    try:
        db = Database()
        db.execute_query(
            "INSERT INTO contacts (name, email, message) VALUES (%s, %s, %s)",
            (data.get('name'), data.get('email'), data.get('message')),
        )
        return jsonify({'success': True, 'message': 'Pesan berhasil dikirim'}), 200
    except Exception as exc:
        return jsonify({'success': False, 'error': str(exc)}), 500


@utama_bp.route('/profiles', methods=['GET'])
def get_profiles():
    try:
        db = Database()
        profiles = db.execute_query("SELECT * FROM profiles", fetch=True)
        return jsonify(profiles), 200
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500


@utama_bp.route('/profiles/<int:id>', methods=['GET'])
def get_profile(id):
    try:
        db = Database()
        result = db.execute_query(
            "SELECT * FROM profiles WHERE id = %s",
            (id,),
            fetch=True,
        )
        if result:
            return jsonify(result[0]), 200
        return jsonify({'message': 'Profile not found'}), 404
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500


@utama_bp.route('/profiles', methods=['POST'])
def add_profile():
    data = request.get_json(silent=True) or {}
    try:
        db = Database()
        db.execute_query(
            "INSERT INTO profiles (name, email, bio, image_url) VALUES (%s, %s, %s, %s)",
            (data.get('name'), data.get('email'), data.get('bio'), data.get('image_url')),
        )
        return jsonify({'message': 'Profile added successfully'}), 201
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500


@utama_bp.route('/profiles/<int:id>', methods=['PUT'])
def update_profile(id):
    data = request.get_json(silent=True) or {}
    try:
        db = Database()
        db.execute_query(
            "UPDATE profiles SET name = %s, email = %s, bio = %s, image_url = %s WHERE id = %s",
            (data.get('name'), data.get('email'), data.get('bio'), data.get('image_url'), id),
        )
        return jsonify({'message': 'Profile updated successfully'}), 200
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500


@utama_bp.route('/profiles/<int:id>', methods=['DELETE'])
def delete_profile(id):
    try:
        db = Database()
        db.execute_query("DELETE FROM profiles WHERE id = %s", (id,))
        return jsonify({'message': 'Profile deleted successfully'}), 200
    except Exception as exc:
        return jsonify({'error': str(exc)}), 500
