import routes

def register_blueprints(app):
    app.register_blueprint(routes.attraction)
    app.register_blueprint(routes.auth)
    app.register_blueprint(routes.cast_member)
    app.register_blueprint(routes.character)
    app.register_blueprint(routes.land)
    app.register_blueprint(routes.park)
    app.register_blueprint(routes.users)