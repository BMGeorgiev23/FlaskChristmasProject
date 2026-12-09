from secrets import token_hex

from flask import Flask

from controllers.child_controller import children_bp
from controllers.gift_controller import gifts_bp
from controllers.main_controller import main_bp


def create_app():
    app = Flask(__name__)
    app.secret_key = token_hex(32)
    app.register_blueprint(main_bp)
    app.register_blueprint(gifts_bp)
    app.register_blueprint(children_bp)
    return app


if __name__ == "__main__":
    create_app().run()
