from flaskmvc.extensions import app
from flaskmvc.auth import routes

app.register_blueprint(routes.bp)
