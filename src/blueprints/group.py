from flask import Blueprint

bp = Blueprint('group', __name__, url_prefix='/groups')

@bp.route("")
def hello_world():
    return "<p>Hello, World!</p>"